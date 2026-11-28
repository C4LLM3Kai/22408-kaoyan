"""Create Basic front/back cards containing templates and functional sentences only."""
from pathlib import Path
import csv,html,json,re,hashlib
import genanki
from content import SMALL,BIG

ROOT=Path(__file__).resolve().parent
OUT=ROOT.parent
STEM='英语二作文_纯模板与功能句_163张'
BASE='英语二作文·纯模板背诵'
CSS='''
.card{font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;font-size:21px;line-height:1.8;text-align:left;color:#203c49;background:#fff;padding:20px;overflow-wrap:break-word}
p{margin:.8em 0}.slot{color:#087f8c;font-weight:600}.nightMode.card{background:#1b262d;color:#edf2f3}.nightMode .slot{color:#75d0d5}
'''

def markup(text):
    result=[]
    for block in text.split('\n\n'):
        s=html.escape(block,quote=False).replace('\n','<br>')
        s=re.sub(r'【[^】]+】',lambda m:'<span class="slot">'+m[0]+'</span>',s)
        result.append('<p>'+s+'</p>')
    return ''.join(result)

def cards():
    result=[]
    for part,items in [('小作文',SMALL),('大作文',BIG)]:
        for key,title,units,sizes,_ in items:
            assert len(units)==sum(sizes)
            for i,(cue,sentence) in enumerate(units,1):
                result.append(dict(id=f'{key}-F{i:02d}',group=part+'功能句',
                    front=part+'｜'+title+'｜'+cue,back=sentence))
            pos=0;paras=[]
            for size in sizes:
                paras.append(' '.join(sentence for _,sentence in units[pos:pos+size]));pos+=size
            if part=='小作文':
                if key in ['S15','S16']:
                    paras=['Notice','【发布日期】']+paras+['【发布机构】']
                else:
                    closing='Best wishes,' if key in ['S03','S04','S05','S07','S13','S14'] else 'Yours sincerely,'
                    paras=['Dear 【称呼】,']+paras+[closing+'\n【题干指定署名】']
            result.append(dict(id=key+'-T',group=part+'整篇模板',
                front=part+'｜'+title+'｜整篇模板',back='\n\n'.join(paras)))
    assert len(result)==163
    return result

def main():
    items=cards()
    model=genanki.Model(2106112941,'纯模板背诵·正反面',
        fields=[{'name':'Front'},{'name':'Back'}],
        templates=[{'name':'模板','qfmt':'{{Front}}','afmt':'{{Back}}'}],css=CSS)
    names=['小作文功能句','大作文功能句','小作文整篇模板','大作文整篇模板']
    decks={name:genanki.Deck(2106113940+i,BASE+'::'+name) for i,name in enumerate(names)}
    for item in items:
        note=genanki.Note(model=model,fields=[markup(item['front']),markup(item['back'])],
            guid=genanki.guid_for('english2-pure-template-20261129',item['id']),
            tags=[item['group'],item['id'].split('-')[0]])
        decks[item['group']].add_note(note)
    genanki.Package(list(decks.values())).write_to_file(str(OUT/(STEM+'.apkg')))
    with (OUT/(STEM+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f);writer.writerow(['正面','背面'])
        writer.writerows([item['front'],item['back']] for item in items)
    (ROOT/'cards.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
    report=dict(cards=len(items),groups={name:sum(item['group']==name for item in items) for name in names},
        contents='Chinese function on front; English template only on back; no examples, explanations, scores, rules or exercises.',
        files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.glob(STEM+'.*')})
    (ROOT/'卡组清单.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    samples=['S01-F01','S06-F03','B03-F01','B01-T']
    preview='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>纯模板背诵卡</title><style>'+CSS+'body{margin:20px;background:#edf2f3}.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:25px 0}.card{border-radius:12px}@media(max-width:650px){.pair{grid-template-columns:1fr}}</style>'
    for key in samples:
        item=next(item for item in items if item['id']==key)
        preview+='<div class="pair"><div class="card">'+markup(item['front'])+'</div><div class="card">'+markup(item['back'])+'</div></div>'
    (ROOT/'预览.html').write_text(preview+'</html>')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
