"""Verify actual Anki import, source completeness, CSV and duplicate handling."""
from pathlib import Path
import json,csv,zipfile,sqlite3,tempfile,hashlib,sys,collections,re
from anki.collection import Collection
from anki.import_export_pb2 import ImportAnkiPackageRequest

ROOT=Path(__file__).resolve().parent
OUT=ROOT.parent
WORK=OUT.parents[1]/'.work/20261129-english-anki'
SOURCE=OUT.parent/'英语二作文_原创四五档_源文件'
sys.path.insert(0,str(SOURCE))
from content_big import BIG
from content_small import SMALL
from build_cards import STEM,plain

def main():
    cards=json.loads((ROOT/'cards.json').read_text())
    apkg=OUT/(STEM+'.apkg')
    keys={c['key']:c for c in cards}
    assert len(cards)==len(keys)==270
    assert len({c['front_text'] for c in cards})==270
    for x in BIG+SMALL:
        assert all(par in keys[x['id']+'-W']['back_text'] for par in x['body'])
        for i,par in enumerate(x['body'],1):assert par in keys[x['id']+f'-P{i}']['back_text']
    for c in cards:
        assert not re.search(r'<script|<iframe|\{\{c\d+::|\[sound:',c['front']+c['back'],re.I)
        assert c['front_text']==plain(c['front']) and c['back_text']==plain(c['back'])
    with (OUT/(STEM+'_备用.csv')).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.reader(f))
    assert rows[0]==['正面','背面'] and len(rows)==271
    assert rows[1:]==[[c['front_text'],c['back_text']] for c in cards]
    WORK.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(prefix='anki-verify-',dir=WORK) as temp:
        temp=Path(temp)
        with zipfile.ZipFile(apkg) as z:
            assert z.testzip() is None
            assert set(z.namelist())=={'collection.anki2','media'}
            z.extractall(temp/'package')
        db=sqlite3.connect(temp/'package/collection.anki2')
        assert db.execute('pragma integrity_check').fetchone()[0]=='ok'
        assert db.execute('select count(*) from notes').fetchone()[0]==270
        assert db.execute('select count(*) from cards').fetchone()[0]==270
        models=json.loads(db.execute('select models from col').fetchone()[0]);db.close()
        assert len(models)==1
        m=next(iter(models.values()));assert [f['name'] for f in m['flds']]==['Front','Back']
        assert m['type']==0 and len(m['tmpls'])==1
        collection=Collection(str(temp/'imported.anki2'))
        try:
            req=ImportAnkiPackageRequest(package_path=str(apkg));req.options.with_scheduling=False
            collection.import_anki_package(req)
            assert collection.note_count()==collection.card_count()==270
            imported={}
            for cid in collection.find_cards(''):
                card=collection.get_card(cid);note=card.note()
                key=plain(note.fields[0]).split('｜')[0]
                assert key in keys
                assert note.fields==[keys[key]['front'],keys[key]['back']]
                assert '{{Front}}' not in card.question() and '{{Back}}' not in card.answer()
                assert '<h3>' in card.question() and card.answer().strip()
                imported[key]=cid
            assert len(imported)==270
            collection.import_anki_package(req)
            assert collection.note_count()==collection.card_count()==270
            names=[x.name for x in collection.decks.all_names_and_ids()]
        finally:collection.close()
    result=dict(verified_date='2026-11-29',notes=270,cards=270,all_24_essays_complete=True,
        all_72_paragraphs_complete=True,csv_rows_excluding_header=270,basic_model_fields=['Front','Back'],
        one_note_one_card=True,sqlite_integrity='ok',legacy_package=True,
        actual_anki_import=True,reimport_does_not_duplicate=True,
        rendered_all_270_cards=True,decks=names,
        files={p.name:dict(bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in [apkg,OUT/(STEM+'_备用.csv')]},
        markji='Official web UI accepts .apkg. No logged-in Markji import was performed. Imported style may be adapted by Markji; content does not depend on custom CSS or JavaScript.')
    (ROOT/'导入核验.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
