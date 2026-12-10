"""R11 A 离线验收，以实际行/主键/权限/出处与成功产物作检查。"""
from collections import defaultdict,Counter
import hashlib,re,itertools,csv
from r09_b_common import D,rows,dump
from r11_a_examples import unpack,dot
def check():
 ct={};metrics=[]
 def emit(k,n,unit,proof):metrics.append((k,n,unit,proof))
 def total(t):return sum(1 for _ in rows(t))
 def table(t):return [r for _,r in rows(t)]
 files='r11_a_source_files.tsv.gz';source='r11_a_source_facts.tsv.gz'
 eligible={'已有结构化源码/合同或手册表，文意仍待复核','尚无结构化答复的技术候选','CUDA 标准库通用 API；GPU 专项事实待核'}
 r9=rows('r09_b_h1_paths.tsv.gz');nf=0;ec=Counter()
 for (i,r),(j,s) in itertools.zip_longest(rows(files),r9):
  assert i==j==int(r['r9_row']) and (r['repo'],r['rev'],r['path'],r['blob'])==(s['repo'],s['rev'],s['path'],s['oid'])
  if s['R3_stage'] in eligible:ec[r['R11_disposition']]+=1
  nf+=1
 assert nf==187732 and sum(ec.values())==48142
 emit('固定树',nf,'路径含 71 gitlink / 187661 blob',files)
 emit('R9 明列待研三组',sum(ec.values()),'源路径；含相同 blob 不同父锁',files)
 rp=table('r11_a_repositories.tsv');assert len(rp)==72 and len({r['rev'] for r in rp})==65
 emit('父锁/不同 commit',f'{len(rp)}/{len({r["rev"] for r in rp})}','仓位置/修订','r11_a_repositories.tsv')
 member=Counter();grp=Counter();h=defaultdict(list)
 for _,r in rows('r11_a_relation_members.tsv.gz'):
  p,num=r['upstream'].split(':');member[p]+=1;grp[int(r['group'])]+=1
  assert r['physical_source_table_and_start'].rsplit(':',1)[1].isdigit()
 groups=table('r11_a_relation_groups.tsv.gz')
 assert member=={'R3':687753,'S3':117891} and len(grp)==len(groups) and all(grp[int(r['group'])]==int(r['input_records'])for r in groups)
 emit('来源关系原数',f'{member["R3"]}+{member["S3"]}','原记录位置','r11_a_relation_members.tsv.gz')
 emit('来源关系语义组',len(groups),'归纳组，不是 benchmark 数','r11_a_relation_groups.tsv.gz')
 for n,expected,unit in [('source_facts',95464,'源码同 blob/局部谓词或 API'),('remaining_sources',11804,'首层未给具体调用的不同文件'),('remaining_facts',54075,'额外源码局部条件/关系'),('last_sources',1737,'再读文档/单元'),('last_facts',3149,'末端原行技术条件'),('generated_facts',242,'历史生成头内受支持的独立源级关系'),('history_sections',23198,'旧稿原段'),('generated_headers',2562,'完整历史头路径'),('targets',10967,'目标提及'),('ath_lookup',4842,'实名主键'),('ath_cross',4425,'跨类主键')]:
  t='r11_a_'+n+'.tsv.gz';nread=total(t);assert nread==expected,(t,nread);emit(n,nread,unit,t)
 for n,expected,unit in [('history',851,'迁移记录'),('operators',48,'44+4 个合同'),('operator_paths',48,'44+4 份实际 forward 与绑定'),('operator_builds',825,'具名 target、选项、源内指令实际位置'),('cccl',63,'wrapper 文档族'),('project_docs',427,'库项目文档'),('cutlass_manual',469,'多修订手册位置'),('ath',417,'R6 编程主键'),('h3',200,'R9 原始有界事实'),('h3_sources',65,'R9 原件/端点'),('real_kernels',34,'公开原机报告'),('cross_r10',675,'R10 交叉项'),('r10_resolution',675,'R10 交叉项去向'),('build_matrix',160,'具体形式×版本'),('example_builds',3,'本轮自写例成功对象'),('manual',65,'41 PTX 章 + 24 SASS 表项'),('pending',12,'可用性/许可/未解问题'),('batches',255,'R9 审核任务中的原表')]:
  t='r11_a_'+n+'.tsv';k=total(t);assert k==expected,(t,k);emit(n,k,unit,t)
 histories=table('r11_a_history.tsv');assert len({r['record'] for r in histories})==851 and all(r['original_path'] and r['selfwritten_reading']for r in histories)
 assert len([r for r in histories if r['disposition']=='合成症状导航'])==13
 cc=table('r11_a_cccl.tsv')
 for k,v in [('overloads',1694),('compile_tests',4841),('explicit_103_overloads',833),('explicit_103_tests',1440)]:assert sum(int(r[k]) for r in cc)==v;emit('CCCL '+k,v,'相应签名或 guard 定义','r11_a_cccl.tsv')
 b=table('r11_a_build_matrix.tsv')
 co=sum(len(r['targets_with_cubin'].split(', '))for r in b if r['targets_with_cubin']);rej=sum(len(r['rejected_targets'].split(', '))for r in b if r['rejected_targets'])
 assert (co,rej)==(314,166);emit('存量 PTX 离线构建',f'{co}+{rej}','同次成功 cubin + 拒绝；共 480','r11_a_build_matrix.tsv')
 ac=Counter(r['acceptance']for r in table('r11_a_operators.tsv'));assert ac=={'certified':20,'passed_sampled':22,'accepted_by_user_with_performance_waiver':2,'原包 validation':4}
 for k,n in ac.items():emit('原算子 '+k,n,'原验收性质','r11_a_operators.tsv')
 c=table('r11_a_example_builds.tsv');assert all(r['source_sha256']==hashlib.sha256((D/'r11_a_packed.cu').read_bytes()).hexdigest() and r['opcode']=='FADD2' and int(r['relative_PC_hex'],16)==80 for r in c)
 z=table('r11_a_real_kernels.tsv');assert len({r['report_sha256'] for r in z})==34 and sum(bool(r['same_entry_PTX'])for r in z)==25 and sum('已配对' in r['join_level']for r in z)==15
 emit('公开 B300 证据', '34/25/15','报告/已取同函数 PTX/匹配作者 .cu 的目标 SASS','r11_a_real_kernels.tsv')
 assert dot(unpack(bytes([0xa2]*16+[0x43]),[1.,2.],34),unpack(bytes([0x22]*17),[1.,1.],34))==7.
 h2={r['atom'] for r in table('r11_a_ath.tsv')};cross={r['atom']for r in table('r11_a_ath_cross.tsv.gz')};assert len(h2|cross)==4842 and not h2&cross
 assert {r['native_atom'] for r in table('r11_a_ath_lookup.tsv.gz')}==h2|cross
 digest=hashlib.sha256
 for r in table('r11_a_batches.tsv'):
  path=D/r['original_table'];assert digest(path.read_bytes()).hexdigest()==r['sha256']
 for m in ('r11_a.md','r11_a_五栈读稿.md'):
  if not (D/m).exists():continue
  for target in re.findall(r'\]\(([^)\n ]+)\)',(D/m).read_text()):
   if target.startswith(('http:','https:','#')):continue
   assert (D/target.split('#')[0]).exists(),(m,target)
 stages=Counter(r['source_role']for _,r in rows('r11_a_targets.tsv.gz'))
 for k,n in stages.items():emit('目标原行 '+k,n,'原行/修订位置','r11_a_targets.tsv.gz')
 dump('r11_a_counts.tsv','coverage count unit restorable_from',metrics);print('R11 A verified',len(metrics),'counts')
if __name__=='__main__':check()
