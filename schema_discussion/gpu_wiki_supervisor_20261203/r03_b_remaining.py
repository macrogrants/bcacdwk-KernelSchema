"""Account across source, extra contract, handbook and record lanes and retain the actual review queue."""
import collections,csv,gzip,re
from pathlib import Path
import r03_b_source as S
def read(f):
 opener=gzip.open if str(f).endswith('.gz') else open
 with opener(f,'rt') as fp:yield from csv.DictReader(fp,delimiter='\t')
cov={(r['repo'],r['path']):int(r['derived_rows']) for r in read(S.BASE/'r03_b_contract_coverage.tsv.gz')}
man={(r['repo'],r['path']) for r in read(S.BASE/'r03_b_manual_versions.tsv')}
target=collections.defaultdict(list)
for r in read(S.BASE/'r03_b_target_mentions.tsv.gz'):target[(r['repo'],r['path'])].append(int(r['line']))
scope=collections.defaultdict(list)
for r in read(S.BASE/'r03_b_mixed_frontends.tsv'):scope[(r['repo'],r['path'])].append(r['function_lines'])
counts=collections.Counter()
manuals=collections.Counter()
seen={}
with gzip.open(S.BASE/'r03_b_remaining.tsv.gz','wt',compresslevel=3) as f:
 wr=S.tsv(f,'repo|rev|path|blob|regular_scan_state|normalized_source_relations|additional_contract_relations|target_hit_count|first_target_line|combined_disposition|first_equal_blob_path|next_step')
 for lock in read(S.BASE/'r03_a_locks.tsv'):
  rel=lock['path'];rev=lock['sha'];key='aka' if rel=='.' else S.safe_key(rel)
  for r in read(S.OUT/(key+'.'+rev[:12]+'.files.tsv.gz')):
   p=r['path'];q=p.lower();oid=r['blob'];d=r['disposition'];n=int(r['fact_count']);e=cov.get((rel,p),0)
   tar=target.get((rel,p),[])
   # Fully derived data and restricted origins remain distinctly typed.
   if d in ('partial-derived','pending-technical'):
    if n or e or (rel,p) in man:
     state='已有结构化源码/合同或手册表，文意仍待复核';nxt='按原行及 r03_b_routes 主行核对条件/许可；表格回 header/section'; 
    elif re.search(r'(?:^|/)(?:\.github/(?:issue_template|pull_request_template)|\.devcontainer|docker/dockerfiles)/',q) or q.endswith(('contributing.md','code_of_conduct.md','codeowners')):
     state='工程协作/开发容器';nxt='仅项目维护/安装环境，无已证独立卡、算子或测量结论'
    elif re.search(r'/cuda/std/(?:__?type_traits|type_traits|__?concepts|__?tuple|__?utility|__?functional|__?iterator|__?ranges|__?algorithm|__?chrono|__?memory|__?numeric|__?cmath)/',q):
     state='CUDA 标准库通用 API；GPU 专项事实待核';nxt='若项目调用用到该类型或有 device 专用语义回此实现，不从名称推 GPU 行为'
    else:
     state='尚无结构化答复的技术候选';nxt=('优先审读目标字样所在分支及相邻 dispatch/实测来源' if tar else '按所属实现、技术文档段或 test fixture 进一步核定是否有独立 GPU 知识')
   else:
    state=d;nxt=r['next_or_reason']
   if scope.get((rel,p)):nxt+='；非目标前端函数段见 mixed_frontends'
   group=(oid,r['license'],state)
   first=seen.setdefault(group,rel+' / '+p)
   counts[state]+=1
   if state in ('尚无结构化答复的技术候选','CUDA 标准库通用 API；GPU 专项事实待核'):manuals[(state,'occurrences')]+=1;manuals[(state,first)]+=1
   wr([rel,rev,p,oid,d,n,e,len(tar),min(tar) if tar else '',state,first,nxt])
with open(S.BASE/'r03_b_dispositions.tsv','w') as f:
 w=S.tsv(f,'final_inventory_state|path_occurrences|distinct_blob_license_state')
 for s,v in sorted(counts.items()):w([s,v,sum(k[2]==s for k in seen)])
