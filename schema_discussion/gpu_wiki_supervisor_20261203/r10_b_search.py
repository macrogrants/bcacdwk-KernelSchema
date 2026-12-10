"""Read discussion records by original key, normalized mnemonic, method, or proposed page."""
import argparse
import csv
import gzip
import sys
from pathlib import Path
from r10_b_common import D,FIELDS,slug,rows

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--key',help='exact KB ID, source key, or row ID')
    p.add_argument('--find',action='append',default=[],help='case/punctuation-insensitive term, repeat for AND')
    p.add_argument('--view',action='append',default=[],help='e.g. projection, measurement, case, published_model_coordinate')
    p.add_argument('--anchor');p.add_argument('--family');p.add_argument('--limit',type=int,default=12);p.add_argument('--offset',type=int,default=0)
    p.add_argument('--columns',default='key,operation,metric,value,unit,evidence,clock_window,geometry,working_set,access,anchor,input_record')
    p.add_argument('--count',action='store_true');ns=p.parse_args()
    cols=ns.columns.split(',')
    if any(k not in FIELDS for k in cols) or ns.limit<0 or ns.offset<0:p.error('invalid column, limit, or offset')
    shards={r['shard'] for r in rows('r10_b_inventory') if not ns.view or r['view'] in ns.view}
    terms=[slug(x) or x.casefold() for x in ns.find];hits=0
    out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    if not ns.count:out.writerow(cols)
    for sh in sorted(shards):
        for r in rows(sh):
            if ns.view and r['view'] not in ns.view:continue
            if ns.key and ns.key not in {r['key'],r['id']}:continue
            if ns.family and ns.family!=r['family']:continue
            if ns.anchor and ns.anchor!=r['anchor']:continue
            if terms:
                raw=' '.join(r.values()).casefold();norm=slug(raw)
                if not all(t in norm or t in raw for t in terms):continue
            if not ns.count and ns.offset<=hits<ns.offset+ns.limit:out.writerow([r[k] for k in cols])
            hits+=1
            if not ns.count and hits>=ns.offset+ns.limit:return
    if ns.count:print(hits)

if __name__=='__main__':main()
