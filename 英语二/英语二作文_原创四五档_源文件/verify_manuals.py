"""Read final PDFs back; verify all model paragraphs, pages and internal links.

Produces full-page PNGs and contact sheets for human visual inspection.
"""
from pathlib import Path
import json,re,hashlib,unicodedata
import fitz
from PIL import Image,ImageDraw
from content_big import BIG
from content_small import SMALL
from check_originality import wc,words,grams,coverage

ROOT=Path(__file__).resolve().parent
WORK=ROOT.parents[1]/'.work/20261128-english-original'

def normalize(s):
    s=unicodedata.normalize('NFKC',s)
    s=re.sub(r'([A-Za-z])-\s*\n\s*([A-Za-z])',r'\1\2',s)
    return re.sub(r'[^a-z0-9]+','',s.lower())

def render(doc,kind,out):
    paths=[]
    for i,p in enumerate(doc):
        f=out/f'{kind}-{i+1:02d}.png'
        p.get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(str(f));paths.append(f)
    for start in range(0,len(paths),8):
        sheet=Image.new('RGB',(1480,1050),'white')
        for j,f in enumerate(paths[start:start+8]):
            im=Image.open(f).convert('RGB');im.thumbnail((350,495))
            tile=Image.new('RGB',(370,525),'#e6ecee');tile.paste(im,((370-im.width)//2,12))
            ImageDraw.Draw(tile).text((12,508),f'{kind} page {start+j+1}',fill='black')
            sheet.paste(tile,((j%4)*370,(j//4)*525))
        sheet.save(out/f'{kind}-contact-{start//8+1:02d}.jpg',quality=92)

def main():
    out=ROOT/'preview';out.mkdir(exist_ok=True);results=[]
    manifest=json.loads((ROOT/'build_manifest.json').read_text())
    for name,expected in manifest:
        pdf=ROOT/(name+'.pdf');doc=fitz.open(pdf)
        big='大作文' in name;items=BIG if big else SMALL
        assert len(doc)==expected,(name,len(doc),expected)
        assert len(doc.get_toc())==expected
        assert all(abs(p.rect.width-595.276)<1 and abs(p.rect.height-841.89)<1 for p in doc)
        paragraphs=[]
        for x in items:
            hits=[]
            for i,p in enumerate(doc):
                normalized=normalize(p.get_text())
                if all(normalize(t) in normalized for t in x['body']):hits.append(i+1)
            assert len(hits)==1,(x['id'],hits)
            assert not re.search('【[^】]+】',doc[hits[0]-1].get_text()),x['id']
            paragraphs.append(dict(id=x['id'],page=hits[0],body_words=wc(x['body']),all_paragraphs_present=True))
        for p in doc:
            assert '\ufffd' not in p.get_text()
            for link in p.get_links():
                if link['kind']==fitz.LINK_GOTO:assert 0<=link['page']<len(doc)
        log=(ROOT/(name+'.log')).read_text()
        assert not re.search(r'Overfull|Missing character',log),name
        assert pdf.read_bytes()==(ROOT.parent/(name+'.pdf')).read_bytes()
        render(doc,'big' if big else 'small',out)
        results.append(dict(file=str((ROOT.parent/(name+'.pdf')).resolve()),pages=len(doc),bookmarks=len(doc.get_toc()),sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),models=paragraphs,layout_warnings=[]))

    # Check all supplementary English prose blocks, not just the core models.
    sources=json.loads((WORK/'sources.json').read_text())
    unions={n:set().union(*(grams((WORK/'corpus'/f"{s['id']}.txt").read_text(),n) for s in sources)) for n in (5,8)}
    extra=[]
    for name,_ in manifest:
        doc=fitz.open(ROOT/(name+'.pdf'))
        for i,page in enumerate(doc):
            title=page.get_text()
            # Main units are already checked in check_originality.py.
            if re.search(r'[BS]\d{2}\s*[｜|]',title):continue
            for block in page.get_text('blocks'):
                block_text=block[4]
                if re.search(r'[\u4e00-\u9fff]',block_text):continue
                if len(words(block_text))<20:continue
                c5,_,hits=coverage([block_text],unions[5],5);c8,_,_=coverage([block_text],unions[8],8)
                assert c5<=5 and c8==0,(i+1,block_text,c5,hits)
                extra.append(dict(file=name,page=i+1,words=len(words(block_text)),coverage5=c5,coverage8=c8))
        if '小作文' in name:
            minutes_page=next((i for i,p in enumerate(doc) if '会议纪要：记录决定与分工' in p.get_text()),None)
            assert minutes_page is not None
            t=doc[minutes_page].get_text()
            sections=[('minutes_model',t[t.index('The meeting reviewed'):t.index('Recorded by:')]),
              ('minutes_template',t[t.index('The meeting reviewed 【'):t.index('• 纪要')])]
            for label,section in sections:
                c5,_,hits=coverage([section],unions[5],5);c8,_,_=coverage([section],unions[8],8)
                assert c5<=5 and c8==0,(label,c5,hits)
                extra.append(dict(file=name,page=minutes_page+1,unit=label,words=len(words(section)),coverage5=c5,coverage8=c8))
    results.append(dict(supplementary_english_blocks=extra))
    (ROOT/'成品核验.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
    images=[Image.open(out/'big-01.png').convert('RGB'),Image.open(out/'small-01.png').convert('RGB')]
    spread=Image.new('RGB',(1260,900),'#e6ecee')
    for i,im in enumerate(images):
        im.thumbnail((600,850));spread.paste(im,(15+i*630,20))
    spread.save(out/'两册预览.png')
    print('VERIFIED',[(r.get('file'),r.get('pages')) for r in results[:2]],'extra blocks',len(extra))

if __name__=='__main__':main()
