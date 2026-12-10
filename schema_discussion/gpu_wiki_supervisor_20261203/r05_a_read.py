"""Read the approved response in memory. Persist only independently written facts or locators."""
import csv
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from r04_a_catalog import ask, claim, digest, D, ATH
from r04_a_supplement import readtab

def tab(name):
    with (D / ('r05_a_'+name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def write(name,rows):
    rows=list(rows)
    cols=list(dict.fromkeys(k for r in rows for k in r))
    with (D/('r05_a_'+name+'.tsv')).open('w') as f:
        w=csv.DictWriter(f,cols,delimiter='\t',lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k:json.dumps(v,ensure_ascii=False,separators=(',',':')) if isinstance(v,(dict,list,tuple)) else v for k,v in r.items()})
    return len(rows)

def exact(key):
    r=ask('get',key)
    assert r['found'] and r['id']==key
    return r

def pool(fn,items):
    with ThreadPoolExecutor(max_workers=5) as p:
        return list(p.map(fn,items))
