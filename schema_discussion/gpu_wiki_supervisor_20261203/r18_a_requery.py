"""Independently resolve every already disclosed UID via the authorized get verb."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv, gzip, hashlib, json, os, subprocess
D = Path(__file__).resolve().parent
ATH = Path.home() / 'athanor'
def resolve(row):
    uid = row['uid']
    try:
        raw = subprocess.check_output(['bash','b300kb/tools/query.sh','get',uid],cwd=ATH,
                                      env=dict(os.environ, PYTHONPATH='/tmp/ks-b01-k7-pyyaml'), timeout=50)
        obj = json.loads(raw)
        return (uid,obj.get('found'),obj.get('id'),obj.get('confidence','unknown'),
                obj.get('kind'),obj.get('claim_chars'),bool(obj.get('claim_file')),
                obj.get('citation','') == row['original_citation'],hashlib.sha256(raw).hexdigest())
    except Exception as err:
        return (uid,False,repr(err),'','','','','','')
with gzip.open(D/'r16_a_ath_final.tsv.gz','rt') as src:
    rows=list(csv.DictReader(src,delimiter='\t'))
assert len(rows)==len(set(r['uid'] for r in rows))==4902
with (D/'r18_a_ath_get.tsv').open('w') as of, ThreadPoolExecutor(max_workers=9) as pool:
    writer=csv.writer(of,delimiter='\t',lineterminator='\n')
    writer.writerow(['uid','found','returned_id','confidence','kind','claim_chars','has_claim_file','same_citation','response_sha256'])
    for i,row in enumerate(pool.map(resolve,rows)):
        writer.writerow(row)
        if i%100==0: of.flush()
