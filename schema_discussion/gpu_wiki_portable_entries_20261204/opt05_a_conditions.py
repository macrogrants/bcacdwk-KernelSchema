"""Read exact bounded records through the official read-only interface, then retain hashes and quantitative matches only."""
from opt05_a_scan import *
from concurrent.futures import ThreadPoolExecutor
import json, subprocess
cases={}
for path,ls in src.items():
    for n,s in enumerate(ls,1):
        ids=re.findall(r'\x60get ([a-z]+:[^\x60]+)\x60',s)
        if ids and ('dimensions=[' in s or any(x in s for x in ('f:atomics/M033','298–791','298-791','tma_available'))):
            cases[ids[-1]]=(path,n,s)
r18=tsv_file(D.parent/'gpu_wiki_supervisor_20261203/r18_fix_a_probe_sources.tsv.gz')
sass={r['uid']:r for r in r18 if r['loop_hist'] and r['loop_hist'] not in ('{}','null')}
tool=Path.home()/'athanor/b300kb/tools/query.sh'
def one(k):
    raw=subprocess.check_output(['bash',str(tool),'get',k])
    j=json.loads(raw); assert j['found'] and k==j['id']
    if k in sass:
        c=json.loads(j['claim']);s=c['m8_sass']; r=sass[k]
        assert s['loop_hist']==json.loads(r['loop_hist']) and s['loop_instr_total']==int(r['loop_total'])
        return ['hist',k,r['page'],r['reader_anchor'],sha(raw),json.dumps(s['loop_hist'],separators=(',',':'),sort_keys=True),'','']
    path,n,old=cases[k]; t=' '.join(str(j.get(key,'')) for key in ('claim','source_text','measured_via'))
    nums=re.findall(r'(\d+(?:\.\d+)?)\s*(?:GB|TB|MB|B)\b',old)
    contexts=[]
    for val in dict.fromkeys(nums):
        ms=[re.sub(r'\s+',' ',t[max(m.start()-39,0):m.end()+72]) for m in re.finditer(r'(?<![\d.])'+re.escape(val)+r'(?![\d.])',t)]
        if ms:contexts.append(val+' = '+ms[0])
    return ['conditions',k,path,n,sha(raw),'',' // '.join(contexts),str(j.get('claim',''))[:440] if re.search(r'dimensions=\[[^\]]*(?:\d\s*GB)(?:,|\])|298[–-](?:720|791)|tma_available',old) else '']
with ThreadPoolExecutor(max_workers=5) as pool: rows=list(pool.map(one, list(dict.fromkeys([*cases,*sass]))))
def numeric_cells(text):
    return ' / '.join(dict.fromkeys(m[0] for m in re.finditer(r'(?<![\w.])\d+(?:\.\d+)?\s*(?:GB/s|TB/s|GB|GiB|MB|MiB|KB|KiB|B/cyc|cycles?|cyc|ns|ms|MHz|GHz|%)',text,re.I)))
rows=[r[:6]+[numeric_cells(r[6]+' '+r[7])] for r in rows]
write_tsv('opt05_a_official_windows.tsv',['type','key','old_path','line_or_anch','output_sha','histogram','numeric_tokens_only'],rows)
print(len(sass),len(cases),len(rows))
