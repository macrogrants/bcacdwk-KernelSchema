"""按任务表物理行挑选审核项。输出定位，不转存 ATH 响应或作者原表。"""
import argparse
import csv
import itertools
import sys
from r09_b_common import rows
def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('batch',choices=['h1','h2','evidence'])
    cli.add_argument('task_line',type=int,help='r09_b_h1_work / h2_work / read_batches 数据所在 TSV 物理行（首行为表头）')
    cli.add_argument('--offset',type=int,default=0);cli.add_argument('--limit',type=int,default=25)
    args=cli.parse_args()
    if args.task_line<2 or args.offset<0 or args.limit<1:cli.error('范围必须落在数据行内')
    manifest={'h1':'r09_b_h1_work.tsv','h2':'r09_b_h2_work.tsv','evidence':'r09_b_read_batches.tsv.gz'}[args.batch]
    task=next((r for i,r in rows(manifest) if i==args.task_line),None)
    if task is None:cli.error('任务行不存在')
    if args.batch=='h1':
        rows_=(r for _,r in rows(task['selection_table']) if all(r[k]==task[k] for k in ('repo','rev','R3_stage')))
        fields=['repo','rev','path','oid','file_rights_row','license_at','A_file_row','B_source_row','A_knowledge_index','later_review_locators']
    elif args.batch=='h2':
        pairs=[('native_topic','native_topic'),('kind','kind'),('target_page_anchor','proposed_anchor'),('state','R6_state')]
        rows_=(r for _,r in rows(task['source_table']) if all(r[k]==task[t] for k,t in pairs))
        fields=['atom','native_topic','kind','citation','confidence','main_atom','own_evidence','main_evidence','target_page_anchor','state']
    else:
        lo=int(task['first_data_record']);hi=int(task['last_data_record'])
        rows_=({'original':task['table']+':'+str(l),'ordinal':str(i),'owner':task['proposed_owner']} for i,(l,r) in enumerate(rows(task['table']),1) if lo<=i<=hi)
        fields=['original','ordinal','owner']
    out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n');out.writerow(fields)
    for r in itertools.islice(rows_,args.offset,args.offset+args.limit):out.writerow(r[k] for k in fields)
if __name__=='__main__':main()
