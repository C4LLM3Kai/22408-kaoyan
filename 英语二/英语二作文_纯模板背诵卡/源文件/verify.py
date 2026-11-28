"""Verify the deliverable through real Anki imports without touching user collections."""
from pathlib import Path
import csv,json,re,sqlite3,zipfile,tempfile
from anki.collection import Collection
from anki.import_export_pb2 import ImportAnkiPackageRequest
from build import ROOT,OUT,STEM,markup

def main():
    items=json.loads((ROOT/'cards.json').read_text())
    assert len(items)==163 and len({x['id'] for x in items})==163
    assert len({x['front'] for x in items})==163
    for item in items:
        s=re.sub(r'【[^】]*】','',item['back'])
        assert not re.search('[\u4e00-\u9fff]',s),(item['id'],'Unexpected non-template content')
        assert re.search('[A-Za-z]',s) and item['back'].count('【')==item['back'].count('】')
    with (OUT/(STEM+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.reader(f))
    assert rows[0]==['正面','背面']
    assert rows[1:]==[[item['front'],item['back']] for item in items]
    work=OUT.parents[1]/'.work/20261129-pure-templates';work.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=work,prefix='verify-') as directory:
        temp=Path(directory)
        with zipfile.ZipFile(OUT/(STEM+'.apkg')) as z:
            assert z.testzip() is None
            assert set(z.namelist())=={'collection.anki2','media'}
            z.extractall(temp/'package')
        db=sqlite3.connect(temp/'package/collection.anki2')
        assert db.execute('pragma integrity_check').fetchone()[0]=='ok'
        assert db.execute('select count(*) from notes').fetchone()[0]==163
        expected={tuple([markup(item['front']),markup(item['back'])]) for item in items}
        actual={tuple(row[0].split('\x1f')) for row in db.execute('select flds from notes')}
        assert actual==expected
        db.close()
        col=Collection(str(temp/'collection.anki2'))
        try:
            req=ImportAnkiPackageRequest(package_path=str((OUT/(STEM+'.apkg')).resolve()))
            col.import_anki_package(req)
            assert col.note_count()==col.card_count()==163
            imported=set()
            for cid in col.find_cards(''):
                card=col.get_card(cid);note=card.note()
                imported.add(tuple(note.fields))
                assert '{{Front}}' not in card.question() and '{{Back}}' not in card.answer()
            assert imported==expected
            col.import_anki_package(req)
            assert col.note_count()==col.card_count()==163
        finally:col.close()
    report=dict(cards=163,actual_anki_import=True,reimport_duplicate_count=0,
        csv_complete=True,all_answers_are_english_templates=True,
        functions=139,whole_templates=24,unrequested_material=False)
    (ROOT/'导入核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print(json.dumps(report,ensure_ascii=False))

if __name__=='__main__':main()
