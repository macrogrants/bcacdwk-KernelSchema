"""Partition the H4 selectors by actual source, rights and question, without republishing source payloads."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path, PurePosixPath
import re
from r13_b_catalog import *
from r11_a_source import NON,GEN,NONGIT

file_index={}
locks={r['relation_shard']:r['repo'] for _,r in rows('r09_b_h1_locks.tsv')}
ban=re.compile(r'(?:^|[/_.-])(?:tilelang|triton|gluon|flydsl|rocm|composable.kernel|cutile|sailify|ppu\d*|gfx\d+|actlize)(?:$|[/_.-])',re.I)
unknown={'','unresolved','BSD family (verify clauses)'}
def excluded(repo,path):
 return any(p in NON or p.startswith('actlize_') for p in repo.split('/')) or bool(ban.search(repo+'/'+path) or NONGIT.search(path))
def source(row,table):
 fallback={'cccl_ptx':'flashinfer/3rdparty/cccl','cccl_ptx_tests':'flashinfer/3rdparty/cccl','sm103_tests':'cutlass','correctness_cache':'cutlass','manual_cells':'cutlass','ncu_rules':'.','flashinfer_dispatch':'flashinfer','flashinfer_b200_join':'flashinfer','flashinfer_b200_runs':'flashinfer','cula_author_rows':'cuLA','leetcuda':'LeetCUDA'}
 stem=table.rsplit('/',1)[-1].removeprefix('r03_b_').split('.tsv')[0]
 repo=next((row[k] for k in ('repo','fixed_repo','canonical_repo') if row.get(k)),locks.get(table,''))
 if not repo and stem in fallback:repo=fallback[stem];repo=repo if repo=='.' else 'reference-projects/'+repo
 path=next((row[k] for k in ('canonical_path','path','generated_source_path','source_path','source_doc','source_test','source','document','readme') if row.get(k)),'')
 lic=row.get('license',row.get('actual_file_license',row.get('rights',None)))
 meta=file_index.get((repo,path))
 if meta:lic,kind=meta
 else:kind=''
 return repo,path,lic,kind
def blocked(repo,path,lic,kind):
 if excluded(repo,path) or kind in ('non-target-check','非指定前端、平台或其编译器/测试工程'):return '排除来源或集成路径；独立原厂对象另验，禁用本行'
 if any(p in GEN for p in repo.split('/')):return '通用宿主依赖；此路径自身无 GPU 编程合同'
 if lic in unknown or kind in ('rights-location','locator-only'):return '原文权利未定或仅准定位；保留原路径，正文另取权源'
 if kind=='eula-location' or (lic and 'Proprietary' in lic):return '受限发行源码仅定位；独立自写实验或正式规范另取'
 if kind in ('asset','other-format','license','recursive-lock'):return '仅工程载体、许可或依赖位置；无单独编程段'
 return ''

@lru_cache(maxsize=50000)
def sem(family,stack):
 if family in ('scale','datatype','align','layout','copy','tiling','synch','compute','resource','schedule','reference','target'):
  if stack=='dsl':
   return a(DSLOPS,'dispatch' if family=='target' else 'layout' if family in ('scale','datatype','align','layout','reference') else 'stages')
  if stack=='ptx':return a(PTXC,{'synch':'synchronization','copy':'memory','layout':'memory','align':'memory','resource':'memory','target':'target'}.get(family,'operands'))
  if stack=='cute':return a(CUTEOPS,'stages' if family in ('synch','resource') else 'atom' if family in ('compute','schedule','tiling','target') else 'layout')
  if family=='reference':return a(CUDA,'validation')
  if family=='target':return a(KERN,'target-evidence')
  return a(CUDA,{'scale':'types','datatype':'types','layout':'copy','align':'copy','tiling':'geometry','synch':'synchronization','copy':'copy','compute':'dispatch','resource':'resources','schedule':'geometry'}[family])
 return a(KERN,'libraries')

def stack_of(repo,p,r):
 explicit=r.get('stack') or r.get('primary_branch') or r.get('target','')
 if explicit in ('cuda','cute','test','dsl','ptx'):return explicit
 for s,k in [('cute-dsl','dsl'),('cute-cpp','cute'),('ptx','ptx')]:
  if explicit=='programming/'+s:return k
 if p.endswith('.ptx'):return 'ptx'
 if p.endswith('.py') and any(k in p.lower() for k in ('cutedsl','cute_dsl','/cute/','quack/')):return 'dsl'
 if p.startswith(('include/cute/','media/docs/cpp/cute/')):return 'cute'
 return 'cuda'
def row_fact(r):
 repo,p,lic,kind=source(r,'')
 miss=blocked(repo,p,lic,kind)
 if miss:return '',miss
 s=stack_of(repo,p,r)
 k=r.get('kind','');subject=' '.join(r.get(i,'') for i in ('technical_subject','subject','operand','usable_statement','source_api_with_lines')).lower()
 if k=='测试定义' or s=='test':return a(CUDA,'validation'),'定版定义或比较；原测试是否执行另列'
 if k=='编译门禁' or 'source_role' in r:return a(KERN,'target-evidence'),'核原 guard、注释或运行分发的角色'
 if s=='ptx':return a(PTXC,'operands'),'逐精确实参和目标核定'
 if 'document' in r:return a(CPP,'versioned-sources'),'生成片段按自身版本和行锚'
 if 'reader_answer' in r:return a(CPP,'versioned-sources'),'固定手册按原 blob/章节及原表列使用'
 if 'technical_reading' in r and ('导航' in r['technical_reading'] and not r.get('source_api_with_lines')):return '','导航／第三方条目没有可独立复核的 API 观察'
 if any(w in subject for w in ('scale','dtype','half','float','element')):f='datatype'
 elif any(w in subject for w in ('wait','sync','barrier','commit','pipeline','fence','atomic')):f='synch'
 elif any(w in subject for w in ('copy','memcpy','stride','align','tensor','layout','store','load','partition')):f='copy'
 elif any(w in subject for w in ('launch','grid','thread','warp','cluster','tile','shape')):f='tiling'
 elif any(w in subject for w in ('alloc','workspace','resource','register','shared','occupancy')):f='resource'
 elif any(w in subject for w in ('arch','schedule','dispatch','backend','target')):f='target'
 elif any(w in subject for w in ('mma','gemm','reduce','epilogue')):f='compute'
 elif any(w in subject for w in ('check','assert','verify','equal','test')):f='reference'
 else:f='source'
 if f=='source' and ('文档/构建'==r.get('actor') or repo=='.' and not r.get('technical_subject')):return '','原工程配置/摘要缺独立 GPU 接口；源段保留核对'
 return sem(f,s),'按源中函数、模板、具体参数与版本落段；局部记号不充作运行'
def group_route(n,r,group,his):
 fam,op=group['semantic_family'],group['operation_or_relation']
 if fam=='history':
  return his.get(r.get('record'),('','派生迁移字段，须退回原记录')) 
 repo,p,lic,kind=source(r,n); miss=blocked(repo,p,lic,kind)
 if miss:return '',miss
 if fam in ('non-target','general-dependency'):return '',group['meaning_in_scope']
 s=stack_of(repo,p,r)
 if fam.startswith('cccl'):
  name=r.get('wrapper_symbol',r.get('wrapper',''))
  options=[f for f in wrapper_fams if name==f or name.startswith(f+'_')]
  # A handful of wrappers group by documentation chapter, not by function name.
  if not options or r.get('source_doc') or r.get('source_test'):
   coord=r.get('source_doc') or r.get('source_test') or ''
   options=[f for f in wrapper_fams if PurePosixPath(coord).name.startswith(f+'.') or PurePosixPath(coord).name.startswith(f+'_')]
  f=max(options,key=len) if options else ''
  return a(WRAP,f.replace('_','-') if f else 'overload-selection'),'实例化 guard 或重载定义，分别取同一签名的说明'
 if fam=='reference-cache':return a(CUDA,'validation'),'缓存输入和参考哈希；检查执行状态另据'
 if fam=='sm103-tests':return a(CPP,'atom-selection'),'实际参数、schedule 与 runner；测试定义'
 if fam=='manual-cell':return a(CPP,'versioned-sources'),'定版表的行列、单位与枚举条件'
 if fam=='flashinfer-backend':return a(KERN,'flashinfer-dispatch'),'支持表按 CC、routine 区分文档与生效 tactic'
 if fam in ('b200-bench','b200-run','leet','cula'):return a(KERN,'libraries'),'原实现/作者运行或对照窗口；仅原卡，榜单排名排除'
 if fam=='profile':
  return (a(BF,'classifier') if n.startswith('r03_b_ncu_rules') else a(BF,'replay-controls')),'源码计时、指标键或启发式；其证据限原工具行为'
 if fam=='author-table':return a(KERN,'libraries'),'作者的原表头、项目、版次和设备决定用法；表中仅排名或无独立合同的格不入文'
 if fam=='target-action':return a(KERN,'target-evidence'),'逐行区分实参、分发、构建、注释与仅目标声明'
 if fam=='glue':
  if r.get('kind') in ('CuTe partition/copy','CuTe DSL operation','CUDA operation','PTX spelling'):return sem('copy' if s=='cute' else 'compute',s),'源级具名调用；返回实际调用处核作用域'
  if s=='ptx':return a(PTXC,'operands'),'局部源拼写，语法结论另核规范'
  return a(KERN,'libraries'),'源内具名调用或工程连接，只在能说明 GPU 合同的上下文合并；工程装配不另计'
 return sem(fam,s),'同一作用域、操作数、门禁、版本与受众下取一主段'
wrapper_fams={r['family'] for _,r in rows('r11_a_cccl.tsv')}
def history():
 br={r['id']:r for _,r in rows('r11_b_history_records.tsv.gz')}
 h={};out=[]
 for i,r in rows('r11_a_history.tsv'):
  b=br[r['record']]; disp=r['disposition']; p='';why=disp
  if disp=='历史知识按原目标自述':
   if excluded('',r['original_path']):why='原路径属排除前端；此处的编程观察仅回原文'
   else:p=histkey(r);why='作者旧稿，保留原卡、版本和边界；技术解释须核到本记录原章'
  elif disp=='跨卡片/Profiling 解释':
   if b['main_question']!='history':p=PROFILE_TAG[b['main_question']];why='独立工具观察，仅原卡/方法旁注'
   else:why='旧稿跨卡规格/工具说明，链接 R10 原卡或本页同来源实际原段，不能生成单独编程合同'
  hp='' if b['main_question']=='history' or r['kind']=='symptom-card' else PROFILE_TAG[b['main_question']]
  if hp and not p and disp.startswith('非指定'):why+='；工具旁注须有独立原件，不转引其编程用法'
  h[r['record']]=(p,why)
  out.append((r['history_id'],r['record'],r['original_target'],p,why,hp,r['old_revision'],r['original_path'],r['original_lines'],r['record_blob'],f'r11_a_history.tsv:{i}',b['direct_matching_section_ledger_rows']))
 dump('r13_b_history.tsv.gz','id record original_scope primary disposition independent_tool_note original_rev original_path line_interval migrated_blob interpretation original_tool_section_rows',out)
 return h

def relations(his):
 groups={r['group']:r for _,r in rows('r11_a_relation_groups.tsv.gz')}
 members=defaultdict(dict)
 for i,r in rows('r11_a_relation_members.tsv.gz'):
  n,v=r['physical_source_table_and_start'].rsplit(':',1)
  assert int(v) not in members[n]
  members[n][int(v)]=(i,r['group'])
 routes=defaultdict(list)
 for n,src in members.items():
  for physical,r in rows(n):
   if physical not in src:continue
   idx,g=src.pop(physical)
   dest,why=group_route(n,r,groups[g],his)
   routes[(g,dest,why)].append(idx)
  assert not src,n
 sums=Counter();out=[]
 for (g,d,why),ix in sorted(routes.items(),key=lambda kv:(int(kv[0][0]),kv[0][1:])):
  sums[g]+=len(ix);r=groups[g]
  for start in range(0,len(ix),1000):
   window=ix[start:start+1000]
   out.append([g,r['semantic_family'],r['operation_or_relation'],d,why,len(window),spans(window)])
 assert len(sums)==10319 and sum(sums.values())==805644 and all(sums[k]==int(r['input_records']) for k,r in groups.items())
 dump('r13_b_relations.tsv.gz','group family original_operation primary disposition members physical_r11_relation_members',out)
 print('relation partitions',len(out),Counter({'physical_members':sum(sums.values()),'groups':len(sums)}),flush=True)

if __name__=='__main__':
 for _,r in rows('r11_a_source_files.tsv.gz'):
  file_index[r['repo'],r['path']]=(r['license'],r['R11_disposition'])
 relations(history())
