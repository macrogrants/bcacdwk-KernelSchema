from concurrent.futures import ThreadPoolExecutor
from r08_b_reports import ROOT,audit
from r15_b_common import dump
def verify(path):
 a,cs,ps=audit(path);return a[0],a[1],len(cs),sum(x[2]=='present' for x in ps)
with ThreadPoolExecutor(max_workers=3) as pool: results=list(pool.map(verify,sorted(ROOT.rglob('*.ncu-rep'))))
assert len(results)==34 and sum(x[2] for x in results)==9601
dump('r15_b_ncu_reimport.tsv','report sha256 matching_raw_columns available_focus_keys',results)
