"""Reconcile H1 physical locations against reader statements. An archived fragment is never accepted as a reader statement."""
from r15_b_publish_core import *
from r15_b_assert import source
from r03_b_source import valid_license
from r15_b_release_manual_coverage import manual
from r15_b_release_editorial import Review
from collections import defaultdict,Counter
def build():
 official={};positions={};sp={};reasons={};extra=[]
 def source_table(name,col,t,what):
  for _,r in rows(name):sp[t,r[col]]=(r['primary'],what)
 source_table('r15_b_release_manual_cells.tsv.gz','R3_source_line','r03_b_manual_cells.tsv.gz','原表 caption、dtype、稠密性、布局、tile/对齐单元已按完全相同的支持组合重组')
 source_table('r15_b_release_flashinfer.tsv','R3_line','r03_b_flashinfer_dispatch.tsv','同 routine × CC 的后端集合逐格相同才合并（只作作者文档候选）')
 source_table('r15_b_release_sm103_tests.tsv','R3_line','r03_b_sm103_tests.tsv','39 份测试按真实 tile/cluster、SM、scale 和 runner 比对')
 source_table('r15_b_release_cache.tsv.gz','R3_line','r03_b_correctness_cache.tsv.gz','固定原测试 key 及三个输入摘要/一个参考 D 的证据规则已核；保留参数目录，不声称实跑')
 source_table('r15_b_release_cula_tail.tsv','R3_line','r03_b_cula_author_rows.tsv','H200 fused、参考、固定/变长实际输入与原窗逐行回读')
 source_table('r15_b_release_cula.tsv','R3_line','r03_b_cula_author_rows.tsv','作者工况在同一个受控问题的 kernel/wrapper、布局对照或原生时间曲线中可读')
 source_table('r15_b_release_rules.tsv','r11_line','r03_b_ncu_rules.tsv','本版原分类谓词、阈值与下一项观测逐分支核对')
 for _,r in rows('r15_b_release_cccl.tsv.gz'):
  src='r03_b_cccl_ptx.tsv.gz' if r['source_kind']=='overload' else 'r03_b_cccl_ptx_tests.tsv.gz';sp[src,r['physical']]=(r['primary'],r['match_scope'])
 for _,r in rows('r14_b_group8.tsv'):
  positions[r['r3_and_r11_member_row']]=(r['r14_primary'],r['decision'])
 for _,r in rows('r15_b_group8_final.tsv.gz'):positions[r['member']]=(r['primary'],r['disposition'])
 for name,why in [('r15_b_release_gmma_members.tsv.gz','同一 warpgroup 原界面，SS/RS、稀疏 E、累加类型与 N 逐项满足正文通式'),('r15_b_release_partition_members.tsv.gz','逐原谓词核实际模板、mode 注释、地址空间或 B16/B32/B64/B128 宽度'),('r15_b_release_trait_members.tsv.gz','已从每个原特化单独校验：SM90 A/B/C/E 的布局关系或 TMEM 地址与数据字数，只有完全匹配才归并'),('r15_b_release_ptx_members.tsv.gz','已核完整原拼写及对应的参与者、数据、内存序/完成或形状解码；无实际运行/本机兼容性主张'),('r15_b_release_additional_gates.tsv.gz','原架构、具体 predicate 与同一作用的诊断保持一致'),('r15_b_release_sparse_members.tsv.gz','以对应稀疏架构/操作数地址、recast 字数、packed stride 或原特化下限逐源判定'),('r15_b_release_shape_members.tsv.gz','原完整特化的 M/N 谓词与正文形状域相同，不把 tile K 或输入类型混入几何结论')]:
  for _,r in rows(name):positions[r['member']]=(r['primary'],why)
 for key,blob,path,ln,header,role,parents,source_id,d,why in manual():
  # The external copy may have a substantive reader destination even where the original H1 slot cannot be admitted.
  dest='' if role=='原父槽排除' else d
  reason='原父槽排除；独立官方对照另账 '+source_id if role=='原父槽排除' else why
  sp['r03_b_manual_cells.tsv.gz',str(key)]=(dest,reason)
 for _,r in rows('r15_b_release_view_members.tsv.gz'):
  positions.setdefault(r['member'],(r['primary'],'归并语法／经原 AST 或完整 C++ 调用检查：'+r['source_role']))
 for _,r in rows('r15_b_release_reader_source_members.tsv.gz'):
  positions[r['member']]=(r['reader_primary'],r['basis'])
 for _,r in rows('r15_b_release_fixture_members.tsv.gz'):
  positions.setdefault(r['member'],(r['reader_method'],'归并语法／测试配置枚举：相同 suite、oracle 及全部非几何测试体字节（含类型、调度和检查）；只替换已登记的 tile/cluster 三元。实际每组仍不当作已执行或硬件上限'))
 for _,r in rows('r15_b_release_runtime_calls.tsv.gz'):
  positions.setdefault(r['member'],(r['primary'],'归并语法／调用位置：'+r['source_role']+'；保留实际参数与原位，不推断局部程序已经执行或取得同一结果'))
 for _,r in rows('r15_b_release_arch_members.tsv.gz'):
  positions[r['member']]=(r['primary'],'在同修订 device pass 的功能宏已由真实 PTX 常量逐目标核验')
 hist={r['record']:r for r in allrows('r15_b_release_history.tsv')}
 for i,r in rows('r03_b_migration_origins.tsv.gz'):
  h=hist[r['record']];sp['r03_b_migration_origins.tsv.gz',str(i)]=(h['primary'],'迁移字段回原记录及固定旧章：'+h['semantic_basis'])
 cm={};cc_by_src={}
 for _,r in rows('r15_b_release_copy_case_witness.tsv'):
  cm[r['repo'],r['blob'],r['line']]=(r['primary'],'核实际 atom/空间与对应 producer、consumer 或边缘谓词；局部变量名不作另一主行')
   # Stored separately so a reader can recover exactly which source call was reviewed.
 for _,r in rows('r15_b_release_operators.tsv'):pass
 rights={(r['repo'],r['path']):(r['license'],r['rev'])for _,r in rows('r11_a_source_files.tsv.gz')};old={r['member']:(r['state'],r['concrete_primary'],r['reason']) for _,r in rows('r15_b_reconciliation.tsv.gz')}
 editorial=Review(rights)
 hard=Counter();grp=defaultdict(Counter);prior=defaultdict(Counter);stacks=defaultdict(Counter);h1rows=defaultdict(Counter);represent=defaultdict(list)
 pure_call={'__syncthreads':CUDA+'#synchronization','__syncwarp':CUDA+'#synchronization','cudaGetDeviceProperties':CUDA+'#resources','cudaGetErrorString':CUDA+'#validation','cudaEventCreate': 'programming/cuda-cpp/stream-event-and-validation.md#events','cudaEventSynchronize':'programming/cuda-cpp/stream-event-and-validation.md#events','torch.cuda.synchronize':'programming/cuda-cpp/stream-event-and-validation.md#events','partition_S':'programming/cute-cpp/partition-and-stage-checks.md#matching-mnk','partition_D':'programming/cute-dsl/copy-and-completion.md#partition','partition_A':'programming/cute-cpp/partition-and-stage-checks.md#matching-mnk','partition_B':'programming/cute-cpp/partition-and-stage-checks.md#matching-mnk','partition_C':'programming/cute-cpp/partition-and-stage-checks.md#matching-mnk'}
 observed=[]
 def kinds(reg,why):
  if not reg:return '排除/限定位'
  if any(t in why for t in ('仅取函数指针','迁移字段','缓存行本身','原测试 key','归并语法')):return '来源角色已判、无独立运行结论'
  return '有正文或有据并入'
 with gzip.open(D/'r15_b_release_members.tsv.gz','wt',compresslevel=4)as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('member group underlying_table physical previous_anchor repo path blob code_line state real_primary reason prior_evidence editorial_state source_feature exception_or_action'.split())
  for _,r in rows('r15_b_members.tsv.gz'):
   i=r['member'];pr=r['primary'];repo=r['repo'];path=r['path'];bl=r['blob'];line=r['line'];kind=r['kind'];val=r['normalized'];coord=r['input'],r['physical'];oldstate,oldp,oldwhy=old[i];dst='';why='';state='待独立义项判读';ev=('r15_b_evidence_pages/gpu_wiki/'+oldp) if oldp else ''
   if not pr:state='排除/限定位';why=r['prior_disposition']
   elif i in positions:dst,why=positions[i];state=kinds(dst,why)
   elif coord in sp:dst,why=sp[coord];state=kinds(dst,why)
   elif (repo,bl,line) in cm and kind=='CuTe DSL operation' and val.split('；')[0]=='cute.copy':dst,why=cm[repo,bl,line];state='有正文或有据并入'
   elif oldstate=='有据排除/语法归并' and re.search(r'排除|归并语法|空格|工程|仅定位|宿主|许可|未提供|受限|导航|无独立|没有独立|纯',oldwhy):state='排除/限定位';why=oldwhy
   elif path.endswith('/include/cutlass/half.h') or path=='include/cutlass/half.h':
    if line.isdigit() and bl and valid_license(rights.get((repo,path),('',''))[0]):
     l=source(repo,bl);n=int(line);section=' '.join(l[max(0,n-6):n+2]);actual=l[n-1]
     if '__CUDA_ARCH__'in actual and re.search(r'__CUDA_ARCH__\s*>=\s*530',actual) and re.search(r'\bconvert\s*\(',section):
      dst='programming/cuda-cpp/half-conversion.md#conversion-path';why='从同父 blob 恢复 convert 的参数和原生 true 分支；float/int/unsigned 与反向转换分列';state='有正文或有据并入'
   if path=='docs/session-capture-performance.md' and kind=='authored table' and repo=='.':
    state='排除/限定位';dst='';why='表格记录转录 MiB、Responses、supervisor CPU/RSS 与 wall time；属于主机工具性能，不是 GPU 内核或采集器时窗'
   if state=='待独立义项判读':
    if kind=='test declaration' and val.startswith('测试实例 ') and line.isdigit() and re.search(r'(?:^|/)(?:test|tests|testing)/',path):
     # The R3 atom is a registration, not a pass result. Full explicit assertion/instantiated operator atoms have separate rows/status.
     dst='programming/cute-cpp/selecting-a-collective.md#test-name';state='来源角色已判、无独立运行结论';why='本原子只登记测试名。名称编码的 tile 不当作真实特化或已跑证明；测试体、显式实参与断言各按其单独原项结算'
    elif kind=='编译期类型绑定' and ' → ' in val and line.isdigit():
     left,_,rv=val.partition(' → ')
     if re.fullmatch(r'(?:typename\s+)?[\w:]+::'+re.escape(left),rv) or rv in (left+'_',left):
      state='来源角色已判、无独立运行结论';why='具体原式仅从模板参数/关联类型同名转发，未在此处新增类型、布局、位宽或架构门槛';dst='programming/cute-cpp/selecting-a-collective.md#stages'
     elif re.fullmatch(r'(?:cutlass::)?gemm::kernel::GemmUniversal<\s*(?:cute::)?Shape<int,\s*int,\s*int,\s*int>,\s*CollectiveMainloop,\s*CollectiveEpilogue(?:,\s*void)?>',rv):
      dst='programming/cute-cpp/selecting-a-collective.md#stages';state='有正文或有据并入';why='原别名只将四维动态问题、已选 mainloop 与 epilogue 组合；两个 collective 自己的具体选择另按原项核'
    elif kind in ('CUDA timing','CUDA operation','CuTe partition/copy'):
     nm=val.split('；')[0].replace('验证/计时入口 ','').removeprefix('调用 ')
     rest=val.partition('；')[2].replace('参数原行 ','').replace('对象/形状参数 ','').replace('显式关键字 ','').strip()
     if nm in pure_call and (re.fullmatch(r'[&\w.\[\]: ]{0,75}',rest) or rest=='（跨行见原调用）') and not re.search(r'\b(?:if|else|elif|case|for)\b',r['scope']):
      # Keep whole timing/producer-consumer scopes open if the source might supply a unique window.
      if nm in ('cudaGetDeviceProperties','__syncwarp','__syncthreads','cudaEventSynchronize','torch.cuda.synchronize') and ('<literal>'in rest or rest=='（跨行见原调用）'):pass
      else:dst=pure_call[nm];state='来源角色已判、无独立运行结论';why='原索引只给具名 API 与单个局部对象，没有结果、数值、目标特化或可独立证实的计时窗。正文给共同接口作用；调用位置保留作证据'
    elif r['input']=='r03_b_leetcuda.tsv' and r['op']=='作者显示的整核时间行':
     # Exposure of the method/values must not be silently generalized to all source files.
     why='整核作者数据需要区分真正可用的单因素对照与只提供排行；不能以一个 dot-product 示例替所有工况'
   benchmark=editorial.bench.get(coord)
   if benchmark and state!='排除/限定位':
    from r15_b_release_triage import READ,ROLE
    if benchmark['editorial_state']==READ:state='有正文或有据并入';dst=benchmark['reader_primary'];why=benchmark['proposition']
    elif benchmark['editorial_state']==ROLE:state='来源角色已判、无独立运行结论';dst='';why=benchmark['proposition']
   if not why:why='旧分片已保留，尚未证明其具体输入/作用域/条件与精炼正文等价；不计作已写'
   if state=='待独立义项判读' and len(represent[r['group']])<5:represent[r['group']].append(r['input']+':'+r['physical'])
   hard[state]+=1;grp[r['group']][state]+=1;prior[pr][state]+=1;h1rows[repo][state]+=1
   decision=editorial.decide(r,state,why,dst);editorial.observe(r,decision)
   w.writerow([i,r['group'],*coord,pr,repo,path,bl,line,state,dst,why,ev,*decision])
   if dst and (i in positions or (repo,bl,line)in cm or '同父 blob 恢复 convert' in why):observed.append((i,repo,path,bl,line,dst,why))
 order=['有正文或有据并入','来源角色已判、无独立运行结论','排除/限定位','待独立义项判读']
 for name,c in [('groups',grp),('anchors',prior),('owners',h1rows)]:
  dump('r15_b_release_'+name+'.tsv','key readable source_role scoped pending total pending_examples',([g,*[n[k]for k in order],sum(n.values()),'; '.join(represent[g])if name=='groups'else'']for g,n in c.items()))
 dump('r15_b_release_direct.tsv.gz','member repo path blob line primary check',observed)
 editorial.finish()
 assert sum(hard.values())==805644 and len(grp)==10319;print(dict(hard),'legacy libraries',prior[KERN+'#libraries'],'group8',grp['8'])
if __name__=='__main__':build()
