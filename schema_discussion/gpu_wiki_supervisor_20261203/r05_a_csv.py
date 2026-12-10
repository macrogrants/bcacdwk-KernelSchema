import csv
import re
import sys
from collections import defaultdict
from r05_a_read import *

def get_rows():
    variants=readtab('variants')
    rb=readtab('csv_row_keys')
    records=pool(exact,[i['atom_id'] for i in variants])
    ops=sorted([x['ptx_or_probe_label'] for x in variants],key=len,reverse=True)
    pat=re.compile(r'(?<!\S)([a-zA-Z][\w-]*),('+'|'.join(re.escape(i) for i in ops)+r'),')
    raw={}
    by={r['id']:r for r in records}
    for row in rb:
        r=by[row['get_primary']]
        s=r['source_text']
        text=s['text']; mm=list(pat.finditer(text))
        i=int(row['source_line'])-int(s['lines'].split('-')[0])
        rawline=text[mm[i].start():mm[i+1].start() if i+1<len(mm) else len(text)].strip()
        cells=next(csv.reader([rawline]))
        fn=s['page'].split('/')[-1]
        j={'instruction_measured.csv':3,'tensorcore.csv':4,'sync_async.csv':2,'memory_bandwidth.csv':2}[fn]
        assert digest(cells[j+1])==row['value_sha256']
        raw[row['formal_key']]=(row,cells[j:j+4],','.join(cells[j+4:]))
    return variants,by,raw
