"""Generate a legacy-compatible, two-field Basic Anki package and plain CSV."""
from pathlib import Path
import sys,re,html,json,csv,hashlib,collections
import genanki

ROOT=Path(__file__).resolve().parent
OUT=ROOT.parent
SOURCE=OUT.parent/'英语二作文_原创四五档_源文件'
sys.path.insert(0,str(SOURCE))
from content_big import BIG
from content_small import SMALL
from check_originality import template,wc
from card_content import ROUTES,NOTE_QUESTIONS,EXPRESSIONS,RULES,MIXED,MINUTES

DECK='英语二作文·原创四五档'
STEM='英语二作文_原创四五档_270张'
KINDS={'select':'01_题型选用','paragraph':'02_分段回忆','expression':'03_句式填空',
       'pitfall':'04_易错自测','essay':'05_整篇输出_后练','rule':'06_通用规则',
       'mixed':'07_复合任务','minutes':'08_会议纪要'}

CSS='''
.card {font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", Arial, sans-serif; font-size:19px; line-height:1.7; text-align:left; color:#203c49; background:#fbfcfc; padding:18px; overflow-wrap:break-word;}
.card p {margin:.65em 0;} .card h3 {font-size:21px; margin:0 0 16px; color:#087f8c;}
.card strong {color:#a6532d;} .card hr {border:0; border-top:1px solid #d5e0e3; margin:18px 0;}
.nightMode.card {background:#18232a; color:#e5edef;} .nightMode .card h3 {color:#70c8ce;}
'''

def e(s):return html.escape(str(s),quote=False)
def p(s):return '<p>'+e(s).replace('\n','<br>')+'</p>'
def h(s):return '<h3>'+e(s)+'</h3>'
def list_html(xs):return ''.join(p(f'{i+1}. {s}') for i,s in enumerate(xs))
def ps_html(xs):return ''.join(p(s) for s in xs)
def plain(fragment):
    text=re.sub(r'<br\s*/?>','\n',fragment,flags=re.I)
    text=re.sub(r'</(?:p|h[1-6]|div|li)>','\n\n',text,flags=re.I)
    return html.unescape(re.sub('<[^>]+>','',text)).strip()
def source_label(x):
    big=x['id'].startswith('B');pos=(BIG if big else SMALL).index(x)
    page=5+2*pos if big else 4+2*pos
    return f"来源：{'大' if big else '小'}作文PDF {x['id']}，框架第{page}页／例文第{page+1}页。"
def format_note(x):
    if x['id'].startswith('B'):return '大作文：正文分段呈现；不加书信称呼与落款。'
    if x.get('format')=='notice':return '通知：标题Notice＋正文＋题干指定发布者；不加Dear或书信结束语。示例日期及落款按题干替换。'
    return '信件／邮件：称呼＋正文＋结束语＋题干指定署名。正式对象用Yours sincerely等；朋友可用Best wishes。'
def essay_html(x):
    b=''
    if x['id'].startswith('S'):
        if x.get('format')=='notice':b+=p(x['heading'])+p(x['date'])
        else:b+=p(x['salutation'])
    b+=ps_html(x['body'])
    if x['id'].startswith('S'):
        if x.get('format')!='notice':b+=p(x['closing'])
        b+=p(x['signature'])
    return b
def sentence_containing(x,phrase):
    for paragraph in x['body']:
        for sentence in re.split(r'(?<=[.!?])\s+(?=[A-Z])',paragraph):
            if phrase in sentence:return sentence
    raise ValueError((x['id'],phrase))

def make_cards():
    cards=[]
    def add(key,kind,front,back,x=None):
        tags=['原创四五档',KINDS[kind].split('_',1)[1]]
        if x:tags += [x['id'],'大作文' if x['id'].startswith('B') else '小作文']
        front=h(key+'｜'+(x['title'] if x else KINDS[kind].split('_',1)[1]))+front
        if x:back+='<hr>'+p(source_label(x))
        cards.append(dict(key=key,kind=kind,deck=DECK+'::'+KINDS[kind],tags=tags,
                          front=front,back=back,front_text=plain(front),back_text=plain(back),
                          source_id=x['id'] if x else '通用'))
    # Basic note/card type only: plain visible blanks instead of Anki cloze syntax.
    for x in SMALL+BIG:
        add(x['id']+'-T','select',p(x['prompt'])+p('先回忆：这题的三段分别完成什么任务？使用什么格式？'),
            h('写作路线')+list_html(ROUTES[x['id']])+p(format_note(x))+p('要点、数据、身份和具体理由随题替换；此题为自拟训练。'),x)
        for i,(body,frame,cn) in enumerate(zip(x['body'],template(x),x['cn']),1):
            add(x['id']+f'-P{i}','paragraph',p(f'第{i}段任务：'+ROUTES[x['id']][i-1])+p('中文提示：'+cn)+p('请先回忆英文框架，再尝试写出此段。准确、自然的同义表达也可以。'),
                h('可替换框架')+p(frame)+h('例文这一段')+p(body)+h('中文对照')+p(cn)+p('只换关键词不够：原因、措施、时态、单复数与指代也要相符。'),x)
        for i,(phrase,cue,note) in enumerate(EXPRESSIONS[x['id']],1):
            sentence=sentence_containing(x,phrase)
            assert sentence.count(phrase)==1
            blanked=sentence.replace(phrase,'________',1)
            add(x['id']+f'-E{i}','expression',p('根据中文提示补出英文空缺：'+cue)+p(blanked),
                h('参考表达')+'<p><strong>'+e(phrase)+'</strong></p>'+p('用法：'+note)+h('放回原句')+p(sentence),x)
        assert len(NOTE_QUESTIONS[x['id']])==len(x['notes'])==3
        for i,(question,answer) in enumerate(zip(NOTE_QUESTIONS[x['id']],x['notes']),1):
            add(x['id']+f'-N{i}','pitfall',p(question),p(answer),x)
        add(x['id']+'-W','essay',p(x['prompt'])+p('先列三段提纲，再限时写完整作文。重点是任务和语言准确，无需逐字复刻。'),
            h('完整示例')+essay_html(x)+p(f"正文{wc(x['body'])}词；格式元素另计。全部情境为自拟训练，数据及安排随题替换。")
            +h('中文对照')+ps_html(x['cn'])+h('自检')+list_html(x['notes']),x)
    for kind,items,prefix in [('rule',RULES,'G'),('mixed',MIXED,'C'),('minutes',MINUTES,'M')]:
        for i,(question,answer) in enumerate(items,1):
            add(f'{prefix}{i:02d}',kind,p(question),p(answer)+p('依据：两册模板的用法说明及指定批改指令；会议纪要只在题目要求时使用。'))
    assert len(cards)==270,len(cards)
    assert len({c['key'] for c in cards})==len(cards)
    assert all(c['front_text'] and c['back_text'] for c in cards)
    return cards

def write_preview(cards):
    keys=['S01-T','S04-P2','S13-E1','B03-N1','S15-W','M04']
    sample=[next(c for c in cards if c['key']==key) for key in keys]
    doc='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>英语二作文卡片预览</title>'
    doc+='<style>'+CSS+'''body{margin:0;background:#e7edef;font-family:Arial,sans-serif}main{max-width:1180px;margin:30px auto;padding:15px}.sample{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:20px 0 40px}.card{border-radius:12px;box-shadow:0 2px 6px #17394518}h1{color:#183d4d}.label{font-size:14px;color:#61757b}@media(max-width:720px){.sample{grid-template-columns:1fr}.card{font-size:17px}}</style>'''
    doc+='<main><h1>英语二作文 · 270张记忆卡</h1><p>左为问题，右为答案。实际学习中先回忆，再翻面。</p>'
    for c in sample:
        doc+='<div class="sample"><article class="card"><p class="label">正面</p>'+c['front']+'</article><article class="card"><p class="label">背面</p>'+c['back']+'</article></div>'
    doc+='</main></html>'
    (OUT/'卡片预览.html').write_text(doc)

def main():
    OUT.mkdir(exist_ok=True);cards=make_cards()
    model=genanki.Model(2106112901,'英语二作文·基础正反面',fields=[{'name':'Front'},{'name':'Back'}],
        templates=[{'name':'回忆卡','qfmt':'{{Front}}','afmt':'{{Back}}'}],css=CSS)
    decks={}
    for kind in KINDS:
        idx=list(KINDS).index(kind)
        decks[kind]=genanki.Deck(2106113000+idx,DECK+'::'+KINDS[kind],description='来自两册原创四五档英语二作文模板。2026-11-29；基础正反面卡，支持Anki apkg导入。')
    for card in cards:
        note=genanki.Note(model=model,fields=[card['front'],card['back']],tags=card['tags'],
            guid=genanki.guid_for('english2-original-20261128',card['key']))
        decks[card['kind']].add_note(note)
    genanki.Package(list(decks.values())).write_to_file(str(OUT/(STEM+'.apkg')))
    with (OUT/(STEM+'_备用.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f);writer.writerow(['正面','背面']);writer.writerows((c['front_text'],c['back_text']) for c in cards)
    (ROOT/'cards.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2))
    manifest=dict(created='2026-11-29',notes=len(cards),cards=len(cards),model='Basic / Front + Back / one forward card only',
        package='collection.anki2 legacy format',decks={v:sum(c['kind']==k for c in cards) for k,v in KINDS.items()},
        source_templates=[dict(id=x['id'],paragraphs=len(x['body'])) for x in SMALL+BIG],
        sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in SOURCE.glob('content_*.py')},
        markji_import_help='https://memodocs.maimemo.com/docs/markji-help-260923/',
        validation_note='Package will be imported into an isolated Anki collection for verification; no upload into a user account is performed.')
    (ROOT/'卡组清单.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
    write_preview(cards)
    print(json.dumps(manifest,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
