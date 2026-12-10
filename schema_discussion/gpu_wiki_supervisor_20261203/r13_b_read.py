"""Read a bounded section, H4 question or semantic group with its precise original coordinates."""
import argparse
from collections import defaultdict
from itertools import islice
from r13_b_catalog import *
def joined(tab,physical):
 return ((i,r) for i,r in rows(tab) if i in physical)
def yield_records(args):
 if args.kind=='question':
  groups=defaultdict(set)
  for _,r in rows('r13_b_questions.tsv.gz'):
   if r['physical_r11_selector']==args.value and (not args.section or args.section==r['primary']):
    groups[r['underlying_table'],r['primary'],r['disposition']].update(unpack(r['physical_underlying_starts']))
  for (tab,d,why),ix in groups.items():
   for i,r in joined(tab,ix):
    k=next((r[f] for f in ('id','atom','record','operator','family','form','path','source','anchor_or_opcode','original_report','key') if r.get(f)),'')
    yield tab+':'+str(i),k,d,why
 elif args.kind=='group':
  selected={}
  for _,r in rows('r13_b_relations.tsv.gz'):
   if r['group']==args.value and (not args.section or args.section==r['primary']):
    for j in unpack(r['physical_r11_relation_members']):selected[j]=(r['primary'],r['disposition'])
  for i,r in joined('r11_a_relation_members.tsv.gz',selected):
   yield r['physical_source_table_and_start'],r['upstream'],*selected[i],r['decision']
 else:
  for name,key in [('jobs.tsv','question'),('questions.tsv.gz','physical_r11_selector'),('relations.tsv.gz','group'),('history.tsv.gz','id'),('ath.tsv.gz','uid'),('profile.tsv.gz','input_table'),('sources.tsv','source'),('final_rulings.tsv','id'),('overrides.tsv.gz','decision')]:
   for i,r in rows('r13_b_'+name):
    target=r.get('primary',r.get('section',''))
    if args.value==target:
     yield 'r13_b_'+name+':'+str(i),r[key],r.get('disposition',r.get('required_condition',r.get('audience',''))),r.get('underlying_table',r.get('original_table','')),r.get('physical_underlying_starts',r.get('physical_line',''))
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('kind',choices=['question','group','section']);parser.add_argument('value');parser.add_argument('--section')
 parser.add_argument('--skip',type=int,default=0);parser.add_argument('--limit',type=int,default=10);args=parser.parse_args()
 assert args.limit>0 and args.skip>=0
 for item in islice(yield_records(args),args.skip,args.skip+args.limit):print('\t'.join(item))
