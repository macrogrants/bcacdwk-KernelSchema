"""Print a claim or page slice via the documented get transport for human interpretation."""
import argparse
import json
from pathlib import Path
import re
from r05_b_cells import ask

def page(k):
    target=Path.home()/'athanor/.b300kb'/(re.sub('[^a-zA-Z0-9_.-]','_',k)+'.txt')
    exists=target.exists()
    d=ask('get',k)
    if 'claim' in d:return d,d['claim']
    actual=Path(d['claim_file'])
    assert actual==target
    try:
        c=actual.read_text();assert len(c)==d['claim_chars'];return d,c
    finally:
        if not exists:actual.unlink()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('page');p.add_argument('start',type=int,nargs='?',default=1);p.add_argument('end',type=int,nargs='?',default=2000);p.add_argument('--markers',action='store_true');p.add_argument('--width',type=int,default=280);args=p.parse_args()
    key=args.page if args.page.startswith('p:') else 'p:data/idioms/'+args.page+'.md'
    _,c=page(key)
    for i,l in enumerate(c.splitlines(),1):
        m=re.match(r'^- \[(M\d+)\]\s*(.*)',l)
        if args.markers:
            if m: print(m[1],m[2].split('| method=')[0][:args.width])
        elif args.start<=i<=args.end: print(i,l[:args.width])
