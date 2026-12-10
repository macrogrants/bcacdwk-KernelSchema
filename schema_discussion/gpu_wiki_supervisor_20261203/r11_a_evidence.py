"""以 R6 原子和正式目录的实际行联接 R10 事实，按原层级归并外部构建与规范。"""
from collections import Counter,defaultdict
from pathlib import Path
import re,hashlib
from r09_b_common import D,rows,dump
from r11_a_source import spans
from r03_b_source import Objects,POOL
CC={
'barrier_cluster':'cluster barrier 将到达与等待拆开；带 relaxed、release 或 acquire 形式按具体签名核存储顺序。',
'bfind':'为整数输入查找最高有效的非符号位；shiftamt 选项改变输出所表达的位置。',
'bmsk':'由起始位与宽度构造位掩码；wrap/clamp 边界按 PTX 变体。',
'clusterlaunchcontrol':'try_cancel 请求取消未发起的 cluster，并用 mbarrier 跟踪完成；取得返回记录后 query 成功状态与三维 CTA id。',
'cp_async_bulk':'bulk 异步复制由源/目空间决定 completion 机制；global 入 shared 指定 shared barrier，反向按 bulk group 追踪。',
'cp_async_bulk_commit_group':'提交当前线程此前未提交的 bulk-group 操作。','cp_async_bulk_wait_group':'等待在飞 bulk-group 数降至立即数上限，read 版只要求相应读取完成。',
'cp_async_bulk_multicast':'按 cluster CTA mask 复制至各目标 CTA 同一 shared 偏移。','cp_async_bulk_tensor':'用 tensor map 与具名维数的坐标访问 tensor tile；方向决定 mbarrier/组完成。',
'cp_async_bulk_tensor_gather_scatter':'gather4/scatter4 以特定模式的坐标向量和 2D tensor map 取/写多个条带，按方向和目标选择包装。','cp_async_bulk_tensor_multicast':'TMA tensor multicast 同时需要 descriptor、逻辑坐标和目的 CTA 掩码。',
'cp_async_mbarrier_arrive':'把此前 cp.async 的完成与 barrier 到达关联；noinc 形式预设到达记账。','cp_async_mbarrier_arrive_noinc':'noinc 关联此前 cp.async 与已预留的 barrier arrival；初始化计数须匹配。',
'cp_reduce_async_bulk':'对异步 bulk 数据做指定归约；类型与操作以及完成机制由 overload 决定。','cp_reduce_async_bulk_bf16':'BF16/bf16x2 bulk 归约必须按实际指令的归约运算与元素表示匹配。','cp_reduce_async_bulk_f16':'F16/f16x2 bulk 归约须核 packed 布局、归约 op 与类型。','cp_reduce_async_bulk_tensor':'按 tensor map 指定的 tile 做异步 reduction store，类型、归约 op 与 completion 各有变体。',
'elect_sync':'参与的 active warp lanes 选出一名 leader；参与 mask 与 predicate 决定哪一 lane 发单线程指令。','exit':'终止调用线程；集体操作所需参与者应在退出前完成协议。',
'fence':'按指定 memory ordering 与 scope 排序 memory operations。','fence_mbarrier_init':'使 cluster 范围的 mbarrier 初始化具备相应可见性，和 phase wait 分开。','fence_proxy_alias':'给 alias proxy 间访问建立顺序。','fence_proxy_async':'给 generic 与 async proxy 的访问建立次序，按 state space 取变体。','fence_proxy_async_generic_sync_restrict':'限制到指定 shared 作用域与 generic/async 两代理方向。','fence_proxy_tensormap_generic':'在 tensormap 与 generic proxy 间建立较新 descriptor 的可见性，依 acquire/release 形式。','fence_sync_restrict':'将 fence 的同步作用限制到指定空间/作用域。','get_sreg':'读取具名 PTX special register；返回类型和是否另有 target 声明依该 register 的 wrapper。','getctarank':'从所属 cluster 的 shared 地址求对应 CTA rank。',
'ld':'显式 load 的地址空间、缓存与内存序选项随 overload；类型尺寸不同须取对应指针与返回值。','st':'显式 store 按地址空间、策略、大小写入；cache hint 不提供额外正确性同步。','mbarrier_arrive':'向当前 phase 到达，并依具体语法返回 state 或通知。','mbarrier_arrive_expect_tx':'同一次到达登记预计完成的 transaction bytes；以后由 complete_tx 与到达计数共同推进 phase。','mbarrier_arrive_no_complete':'到达但不得使该 phase 完成；调用者须保证计数条件。','mbarrier_expect_tx':'给 barrier 的当前 phase 增加预计的 transaction 计数。','mbarrier_init':'在 shared 位置以 expected arrivals 初始化 barrier。','mbarrier_inval':'使 barrier 对象失效以便再利用这块存储；先完成在飞使用。','mbarrier_test_wait':'用 state token 测试对应 phase 是否完成。','mbarrier_test_wait_parity':'以 parity 代替 state token 测试 phase；保存本轮目标奇偶。','mbarrier_try_wait':'用 state token 尝试等待，返回谓词；调用者按返回值判断是否完成。','mbarrier_try_wait_parity':'按 phase parity 尝试等待；某些重载可带 suspend hint。',
'multimem_ld_reduce':'从 multimem 地址对应的多处存储加载并按 op 归约为一个值。','multimem_red':'对 multimem 地址所关联的各位置执行指定 reduction，不返回旧值。','multimem_st':'将相同数据写入该 multimem 地址关联的各存储位置。','prmt':'按 selector 从两个输入选择字节并排列，特殊 mode 对 selector 有不同解释。','red_async':'异步 reduction 更新远端 shared 地址，按所选类型、算子、barrier 完成。','setmaxnreg':'warpgroup 集体调整寄存器额度；inc/dec 影响其余 warpgroup 可分配量。','shl':'按位宽和 shift amount 向左移位。','shr':'右移时按元素有/无符号选择算术或逻辑填充。','st_async':'异步 cluster-shared store 与具名 shared mbarrier 完成机制配对。','st_bulk':'以立即/指令约束的值批量写指定范围，核地址空间、字节数及对齐。',
'tcgen05_alloc':'对整个参与 warp 分配或归还 TMEM 列；group::2 的两侧参与要求见 PTX issue-granularity。','tcgen05_commit':'让 barrier 跟踪同发起线程、同 CTA group 的先前支持的 tcgen 异步操作。','tcgen05_cp':'把 shared 描述符指定的数据按特定 shape/投影方式异步复制到 TMEM。','tcgen05_fence':'before/after_thread_sync 配合实际线程同步，建立 tcgen 与线程间的顺序。','tcgen05_ld':'从 TMEM 指定 datapath/列映射读寄存器，shape、重复数及 pack 改变结果寄存器数量。','tcgen05_mma':'CTA group、kind、A 的 shared/TMEM 表示、scale 与 collector 共同选择 MMA overload；D 在 TMEM。','tcgen05_mma_ws':'warp-specialized MMA 的 B collector 选择 b0…b3 并跟踪其生命周期，采用本指令族的 group/kind 限制。','tcgen05_shift':'独立移动 TMEM 数据行，按方向和 group 操作；不同于嵌入 MMA 的 .ashift。','tcgen05_st':'从寄存器写入 TMEM，按 shape 和 unpack/重复数分配输入寄存器。','tcgen05_wait':'wait::ld 或 wait::st 等特定 TMEM 读/写的完成，再使用寄存器或重用位置。','tensormap_cp_fenceproxy':'拷贝 tensor-map descriptor 并执行 tensor-map proxy fence；核 src/目的地址空间和 scope。','tensormap_replace':'按字段替换 tensor map 的地址、尺寸、stride 等，无关字段不改；新描述符的可见性另需协议。','trap':'执行设备 trap，在相应 launch 的错误状态中诊断。'}
def cccl():
 c=defaultdict(list);t=defaultdict(list);obj=Objects(POOL/'reference-projects/flashinfer/3rdparty/cccl');bl={}
 for table,tar in [('r03_b_cccl_ptx.tsv.gz',c),('r03_b_cccl_ptx_tests.tsv.gz',t)]:
  for i,r in rows(table):
   k=Path(r.get('source_doc') or r['source_test']).stem
   path=r.get('source_doc',r.get('source_test'));oid=r.get('doc_blob',r.get('blob'));ln=int(r.get('declaration_line',r.get('source_line')))
   if oid not in bl:bl[oid]=obj.read(oid).splitlines()
   assert 1<=ln<=len(bl[oid])
   if table.startswith('r03_b_cccl_ptx.tsv'):
    hdr=r['header_blob'];bl.setdefault(hdr,None)
    if bl[hdr] is None:bl[hdr]=obj.read(hdr).splitlines()
    assert any(r['wrapper_symbol'] in bl[hdr][int(x)-1] for x in r['wrapper_definition_lines'].split(',') if x)
   tar[k].append((i,r))
 obj.close();ded=[]
 for k,items in c.items():
  tests=t[k];targets=sorted(set(v['doc_target_tokens'] or '未单列' for _,v in items));isa=sorted(set(v['doc_isa_code'] for _,v in items))
  ded.append([k,CC[k],len(items),len(tests),spans(i for i,_ in items),spans(i for i,_ in tests),','.join(isa),' | '.join(targets),sum('SM_103' in v['doc_target_tokens']for _,v in items),sum('SM_103' in v['target_guard']for _,v in tests),items[0][1]['source_doc'],items[0][1]['header_path'],'固定 CCCL 87686768，PTX spelling + typed_arguments 逐重载查 R3；测试只实例化，未给实卡结果。'])
 assert set(c)==set(t)==set(CC)
 dump('r11_a_cccl.tsv','family contract overloads compile_tests overload_table_rows test_table_rows ptx_isa_codes literal_target_sets explicit_103_overloads explicit_103_tests manual source limit',ded)

def h2():
 allr={};r10={r['atom']:r for _,r in rows('r10_b_h2_coverage.tsv.gz')};f10={r['key']:r for _,r in rows('r10_b_finding.tsv.gz')}
 for i,r in rows('r06_a_routes.tsv'):
  main=r['main_evidence'].split(':')[0]
  if r['target_page_anchor'].startswith('programming/') and main not in allr:allr[main]=dict(rows(main))
 primary=[];cross=[]
 for i,r in rows('r06_a_routes.tsv'):
  k=r['atom'];b=r10[k];target=r['target_page_anchor'];kind=r['kind']
  if target.startswith('programming/'):
   tab,num=r['main_evidence'].rsplit(':',1);e=allr[tab][int(num)]
   claim=e.get('selfwritten') or e.get('H4 唯一主结论') or e.get('interpretation') or e.get('section_locator') or e.get('document_scope') or e.get('source_label') or e.get('atom') or k
   value=e.get('value_or_structured_relation') or e.get('factual_value') or e.get('value_or_semantics') or ''
   cond=e.get('条件、限制与待办') or e.get('probe_conditions') or e.get('scope_signals') or e.get('evidence_purpose') or e.get('source_conditions','')
   primary.append([k,kind,r['confidence'],claim,value,e.get('unit',e.get('original_unit','')),cond,r['citation'],r['main_evidence'],target,r['state'],'任务范围内自述/定位；映射/布尔配置/观察按源类型使用'])
  elif k in f10:
   leaf=f10[k];claim=leaf['value'] or leaf['interpretation'];cross.append([k,leaf['family'],claim,leaf['clock_window'],leaf['conditions'],leaf['evidence'],leaf['physical_source'],leaf['anchor'],leaf['primary'],'原 microbench 手段、条件或编译观察供代码判断；不替代 PTX 保证'])
  else:cross.append([k,kind,'相应硬件/测量量或资料主行',b['R6_evidence'],b['views'],r['confidence'],r['citation'],b['R10_anchors'] or target,b['canonical'],'保留与代码选择的原条件；执行/窗口信息回主段'])
 dump('r11_a_ath.tsv','atom kind confidence reader_statement value_or_mapping original_unit condition original_key evidence main_anchor correction boundary',primary)
 dump('r11_a_ath_cross.tsv.gz','atom family_or_kind factual_or_disposition method_or_evidence conditions_or_view evidence_type original_key other_main_anchor primary boundary',cross)
if __name__=='__main__':cccl();h2()
