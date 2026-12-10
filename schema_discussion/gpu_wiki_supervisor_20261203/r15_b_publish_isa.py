from r15_b_publish_core import *
def run():
 upstream='https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/'
 ds=dict(rows('r03_b_cccl_ptx.tsv.gz'));tests=dict(rows('r03_b_cccl_ptx_tests.tsv.gz'))
 groups=defaultdict(list);ledger=[];base=WRAP
 def category(f):
  if f.startswith('tcgen05'):return 'TMEM 与第五代矩阵指令'
  if f.startswith(('mbarrier','fence','barrier_cluster','setmaxnreg','clusterlaunchcontrol','elect_sync','getctarank')):return '同步范围、执行者与资源'
  if f.startswith(('cp_async','cp_reduce','tensormap','multimem','red_async','st_async','st_bulk')):return '搬运、缓存与归约'
  return '载入、存储和标量操作'
 tips={'TMEM 与第五代矩阵指令':'先分清 D 的 TMEM 地址、A 的 shared descriptor 或 TMEM 地址、B descriptor、idesc 及可选 scale/mask。group::2 和 group::1 不是同一参与合同。读回时核 pack 与寄存器数组长度。单独调整 C++ 参数类型即可改变所需的 PTX 形式。','同步范围、执行者与资源':'先写谁到达、谁等待，是否追踪事务字节，再选 token/parity、order 与 scope。barrier 初始 count、预期 tx 字节与线程是否会合是三个不同问题。','搬运、缓存与归约':'判断 global→shared、shared→global 或 cluster peer；同一个地址类型不能替代操作的空间标签。再选完成机制以及 tensor map 的维数、tile、多播 mask 或归约操作。','载入、存储和标量操作':'核元素位宽和有无符号；缓存提示不建立线程同步，数值运算不能根据助记符相似度任意替换类型。'}
 for f in allrows('r11_a_cccl.tsv'):
  fam=f['family'];sid=fam.replace('_','-');dest=WRAP+'#'+sid;rs=[(i,ds[i])for i in unpack(f['overload_table_rows'])];tr=[(i,tests[i])for i in unpack(f['test_table_rows'])];by=defaultdict(list)
  for i,r in rs:by[r['doc_isa_code'],r['doc_target_tokens']].append(r)
  proof=[];examples=[]
  for (gen,tar),subr in by.items():
   examples.append((gen,tar,subr))
  examples.sort(key=lambda z:(int(z[0]),z[1]));src=rs[0][1]
  scope=[]
  for gen,tar,subr in examples:
   ts=tar.split(',');isa=gen[:-1]+'.'+gen[-1:];target='、'.join(t.replace('SM_','sm_') for t in ts)
   if len(ts)>6:target=' / '.join([t.replace('SM_','sm_')for t in ts])
   if len(examples)==1:scope.append('ISA '+isa+'；'+target);continue
   # Example per genuinely different ISA/architecture gate, never infer support for all forms from the union.
   z=subr[0];scope.append(isa+'：'+code(z['ptx_spelling'])+' 对应 '+target)
  branch='；'.join(scope)
  compact= f['contract']
  if fam=='tcgen05_ld':compact+=' 例如示例族 16x32bx2 的 x4.pack::16b 采用四项 B32 输出数组，还要传 TMEM 地址和立即数 half-split 偏移。'
  if fam=='tcgen05_mma':compact+=' A 类型为 64 位 descriptor 的 SS 和以 32 位 TMEM 地址供 A 的 TS 不能互换；以实际 kind、idesc、是否 blockscale 和 enable-input-D 选签名。'
  if fam=='tcgen05_mma_ws':compact+=' 同一 collector 的 fill/use/lastuse 含义不同。修改 CTA group 或添加 .ashift 前应先重查该族的语法及构建负控。'
  if fam=='cp_async_bulk':compact+=' global→shared 先登记 transaction bytes 再由 mbarrier 确认数据就绪；shared→global 的 bulk_group 由发起线程提交/等待。'
  if fam=='cp_async_bulk_multicast':compact+=' 跨 CTA 等待前确保目标 shared 块已经存在；mask 是 CTA rank 集合，不是 warp lane 掩码。'
  group=category(fam);cell=(region(base,sid)+code(fam),compact,branch,'[定义]('+upstream+src['header_path']+'#L'+src['wrapper_definition_lines'].split(',')[0]+')')
  groups[group].append(cell)
  ledger+= [('overload',i,fam,dest,'相同原签名选取器的具体 guard 与精确操作数仍保存在冻结定义，正文按家族/不同 gate 解释') for i,r in rs]+[('compile-test',i,fam,dest,'在实际 guard 下仅取函数指针，证明入口存在的测试组；不等于板测')for i,r in tr]
 o=[]
 for key,group in groups.items():o+=['## '+key,tips[key],table(['CCCL 包装族','签名选择/完成条件','这版实际记录的 ISA 与目标 gate','原定义'],group)]
 put(base,'# CCCL PTX 包装 · 如何按方向、操作数和目标选重载\n\n在固定 CCCL `876867684f7fac130e0f5911236e0a92a970d4fd`，同名重载可能用 sem、scope、space、模板立即数、寄存器数组长度或 descriptor 类型选择不同指令。下面每个有多个 gate 的条目给出各 gate 内的一个确切变体。含多个目标的集合只说明声明的 gate；实际接受性对精确 PTX 和 ptxas 另验。\n\n**快速对照。** 若 B 的形态是 shared descriptor，但 A 从 TMEM 发起，用拟合到当前 kind 的 TS 签名；若输出马上被普通线程读取，再查同一 TMEM read 的 wait。对于 TMA，先确定完成记到 barrier 还是 bulk group，再决定要传哪个参数。这两个问题不能由源指针名回答。\n\n'+'\n\n'.join(o)+'\n\n'+link(base,PTXC+'#synchronization','按语义选 barrier 或 fence')+' · '+link(base,ISA+'#build-target','从 C++ 门禁回到实际汇编目标')+' · '+link(base,'README.md#by-problem','返回目录'))
 dump('r15_b_release_cccl.tsv.gz','source_kind physical family primary match_scope',ledger)
 # 480 artifact outcomes -> technical input × version. Identical target outcome vectors are summarized only for the same exact probe.
 raw=allrows('r12_a_builds.tsv');agg=defaultdict(lambda:defaultdict(list));out=[];catgroups=defaultdict(list);p=ISA.replace('b300-blockscaled-mma','sm103-assembler-compatibility');vers=['12.9.0','12.9.1','13.1.1','13.2.0']
 for i,r in enumerate(raw,2):agg[r['form'],r['operand_example']][r['toolkit'].split()[0]].append((i,r))
 for (form,operand),versions in sorted(agg.items()):
  sid='probe-'+slug(form)+'-'+sh(operand)[:5];modes={};categories= 'MMA、TMEM 与寄存器读回' if re.search(r'mma|tmem|alloc-protocol|shift|tcgen',form)else '搬运、同步及原子' if re.search(r'cp\.|barrier|atom|cluster|fence|ld|st|red|discard',form)else '表示、变换与标量运算'
  for v,records in versions.items():
   yes=tuple(x['target'].replace('sm_','')for _,x in sorted(records,key=lambda t:('sm_103','sm_103f','sm_103a').index(t[1]['target']))if x['cubin_sha256'])
   modes[v]=' / '.join(yes) if yes else '全拒'
   for i,x in records:out.append((i,x['toolkit'],form,x['target'],x['ptx_sha256'],x['cubin_sha256'],p+'#'+sid))
  # Remove synthetic preamble moves when the concrete tested instruction is enough, preserve payload + full PTX identity in the evidence ledger.
  ins=operand.strip();chunk=' → '.join(t.strip()for t in ins.split(';')if t.strip() and not t.strip().startswith(('mov.','selp.')))
  if not chunk:chunk=ins
  if len(chunk)>150:
   chunk='；'.join(dict.fromkeys(t.strip().split()[0]for t in ins.split(';') if t.strip()))
  data=[modes.get(v,'未测') for v in vers]
  catgroups[categories].append([region(p,sid)+code(form),code(chunk),*data])
 oo=[]
 for cat,li in catgroups.items():oo.extend(['## '+cat,table(['测试命题','精确变体或协议中参与的指令',*vers],li)])
 page(p,'SM103 · 哪些精确输入在 generic、family、specific 三种目标上可汇编','列中 103、103f、103a 表示这份输入生成对应 cubin；全拒表示本版对三个目标都返回拒绝，未测保存为空证据。相同助记符内的 descriptor、A 来自 TMEM/SMEM、16-bit pack 和 .ashift 会改变结论。每个版本目标独立生成输入 PTX。480 个构建共 314 个静态对象、166 个拒绝。若修改原测试的操作数，其结果不能从这一格继承。\n\n例如 max.f32x2 的四版均拒；相同宽度的 add/fma 可生成对象。例 89 的两个完整可链接 kernel 说明另一层结果，针对实际输出仍需 host reference 或目标卡验证。','\n\n'.join(oo),ISA+'#build-target')
 sub(ISA+'#build-target',link(ISA,p,'按运算、操作数与 ptxas 版本查实际通过/拒绝')+'。');dump('r15_b_release_builds.tsv','R12_line toolkit form target ptx_sha256 cubin_sha256 primary',out)
 # Versioned vendor definitions are actual distinct contracts; one row per distinct original meaning and source chapter.
 man=defaultdict(list)
 for i,r in rows('r11_a_manual.tsv'):man[PTXC+'#operands' if r['authority'].startswith('PTX')else SASS+'#opcode-model'].append((i,r))
 mo=[]
 for dst,entries in man.items():
  p1=dst.split('#')[0];facts=[]
  for i,r in entries:
   sid='manual-'+slug(r['anchor_or_opcode']);mo.append((i,p1+'#'+sid));facts.append([region(p1,sid)+' ['+esc(r['anchor_or_opcode'].replace('data-movement-and-conversion-instructions-','').replace('parallel-synchronization-and-communication-instructions-',''))+']('+r['fixed_source']+')',r['reading']])
  sub(dst,table(['版本化原条目','操作、适用条件和证明范围'],facts))
 dump('r15_b_release_manual.tsv','R11_line primary',mo)
if __name__=='__main__':run()
