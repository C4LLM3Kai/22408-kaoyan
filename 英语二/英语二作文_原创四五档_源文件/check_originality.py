"""Check candidate-word coverage by exact English n-grams in supplied sources.

Denominator is each new piece, never the reference-corpus size. The union of
all references is used. Mandatory letter/notice format is excluded; body is
not stripped of function words. The primary requirement is <= 5% coverage
by matching 5-word sequences, for every template and every model body.
"""
from pathlib import Path
import json, re, unicodedata, csv
from content_big import BIG
from content_small import SMALL

ROOT = Path(__file__).resolve().parent
WORK = ROOT.parents[1] / '.work/20261128-english-original'

def words(text):
    text = unicodedata.normalize('NFKC', text).lower().replace('’', "'")
    text = re.sub(r'===== PAGE \d+ =====', ' ', text, flags=re.I)
    text = re.sub(r'\{\{c\d+::(.*?)(?:::[^}]*)?\}\}', r'\1', text)
    # Preserve placeholder boundaries to prevent matches through absent slots.
    text = re.sub(r'【[^】]*】', ' PLACEHOLDERBOUNDARY ', text)
    return re.findall(r'[a-z]+', text)

def template(item):
    ps = item['body'].copy()
    for value, label in sorted(item['slots'], key=lambda kv: -len(kv[0])):
        ps = [p.replace(value,label) for p in ps]
    return ps

def grams(text, n):
    w=words(text)
    return {tuple(w[i:i+n]) for i in range(len(w)-n+1) if 'placeholderboundary' not in w[i:i+n]}

def coverage(ps, corpus, n):
    total=0;matched=0;hits=[]
    for p in ps:
        w=words(p);covered=set()
        total += sum(x!='placeholderboundary' for x in w)
        for i in range(len(w)-n+1):
            span=tuple(w[i:i+n])
            if 'placeholderboundary' not in span and span in corpus:
                covered.update(range(i,i+n)); hits.append(' '.join(span))
        matched += len(covered)
    return round(100*matched/total,3) if total else 0, total, sorted(set(hits))

def wc(ps):
    # Abbreviations, compound words, numeric values and email addresses each
    # count as one token. This is an explicit training convention, not a
    # claim that every examination marker counts these edge cases identically.
    return len(re.findall(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|(?:[A-Za-z]\.){2,}|[A-Za-z0-9]+(?:['’\-][A-Za-z0-9]+)*(?:[,.][0-9]+)*%?",' '.join(ps)))

def main():
    sources=json.loads((WORK/'sources.json').read_text())
    all_text='\n'.join((WORK/'corpus'/f"{s['id']}.txt").read_text() for s in sources)
    # A union of source sets also avoids creating phrases across file boundaries.
    unions={n:set().union(*(grams((WORK/'corpus'/f"{s['id']}.txt").read_text(),n) for s in sources)) for n in (4,5,8)}
    rows=[]
    for item in BIG+SMALL:
        for form,ps in [('template',template(item)),('model',item['body'])]:
            row=dict(id=item['id'],title=item['title'],form=form,body_word_count=wc(item['body']))
            for n in (4,5,8):
                cov,count,hits=coverage(ps,unions[n],n)
                row[f'coverage{n}']=cov;row[f'hits{n}']=hits;row['compared_english_tokens']=count
            row['pass']=row['coverage5']<=5 and row['coverage8']==0
            rows.append(row)
    result=dict(method='NFKC, lowercase; English words a-z including function words. Anki cloze markup stripped. For each candidate paragraph, union positions covered by exact matching n-word sequences in any supplied source, divided by all candidate English tokens. Slots are boundaries and excluded; mandatory format excluded. All 32 source sets are unioned. Main target: <=5% 5-word coverage and 0% 8-word coverage, separately for every template and model.',sources=len(sources),pdf_pages=sum(s.get('pages',0) for s in sources),anki_notes=30,max5=max(r['coverage5'] for r in rows),max8=max(r['coverage8'] for r in rows),all_pass=all(r['pass'] for r in rows),rows=rows)
    (ROOT/'原创性核对.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    (ROOT/'来源索引.json').write_text(json.dumps(sources,ensure_ascii=False,indent=2))
    with (ROOT/'逐篇核对.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f);writer.writerow(['编号','类型','完整例文正文词数','5词覆盖率%','8词覆盖率%','通过'])
        for r in rows:writer.writerow([r['id'],r['form'],r['body_word_count'],r['coverage5'],r['coverage8'],r['pass']])
    for r in rows:
        if not r['pass']:print(r['id'],r['form'],'words',r['body_word_count'],'C5',r['coverage5'],'HITS',r['hits5'])
    print('ALL PASS',result['all_pass'],'MAX5',result['max5'],'MAX8',result['max8'])
    print('COUNTS',[(x['id'],wc(x['body'])) for x in BIG+SMALL])

if __name__=='__main__':main()
