"""427 份末端项目文档：以实际文中 API、具体版本与原行形成用途。"""
from collections import defaultdict,Counter
from pathlib import Path
import re
from r09_b_common import D,rows,dump
from r03_b_source import POOL,Objects
from r11_a_libraries import M
T={}
def group(keys,msg):
 for z in keys.split():T[z]=msg
group('dsl_code_generation dsl_control_flow','Python 元编程追踪构造 device IR；依赖动态值的控制流与编译期展开分别核，不能把 host 条件当设备分支。')
group('dsl_jit_arg_generation dsl_jit_caching dsl_jit_compilation_options dsl_ahead_of_time_compilation','按参数的静态/动态信息生成 JIT 签名；显式 compile、缓存选项或 AOT 导出各有 ABI，运行时传参要与导出函数匹配。')
group('dsl_dynamic_layout framework_integration','DLPack 转换后的 tensor 带 layout 与对齐证明；动态形状/stride 约束决定同一编译体能否覆盖下一次调用。')
group('dsl_struct_types types','结构参数的成员需能 lowering 为支持的 DSL 类型；受约束整数可携带 divisibility，普通 Python 对象有不同的 tracing 规则。')
group('autotuning_gemm autotuning guidance','候选配置先按可编译性、显存/共享内存和问题形状筛选，再独立校验与实测；保存 shape 与环境以复用调优结果。')
group('compile_with_tvm_ffi','该段是将已编译的 CuTe DSL kernel 经 TVM FFI ABI 导出和调用；独立的 TVM 计算语言不并入五栈。')
group('tcgen05_programming wgmma_programming','文中 SM100 的 tcgen05 与 SM90a 的 128-thread WGMMA 使用不同的 D 存储、协作组和完成协议；沿该篇的架构与 atom 查。')
group('quick_start limitations overview dsl_introduction faqs functionality','发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。')
group('naming_conventions notebooks resources deprecation contribute CONTRIBUTING CONTRIBUTIONS PUBLICATIONS','命名约定、兼容政策、课程或导航；已链接实现或版本说明才提供具体调用合同。')
group('debugging DEBUG_2CTA CLC_TRACE_DEBUG','在相同 target 上缩小触发 shape，按 CLC work id 或 pair/barrier 的各发起组记录进度；编译及 static trace 与实际 hang 分开。')
group('RACECHECK_TMA_HAZARD','作者记录 compute-sanitizer 对 raw-address TMA 跨 warp 交接报告 shared race；核真实 full/empty barrier 链与控制组后才判断此报告。')
group('SM90_BLOCK_SIZE_TUNING VARLEN_PREPROCESS_TILE_BUG','Hopper FA 后向的 preprocessing 与 main kernel 要共享实际 tile_m；旧默认 128 与部分 causal 配置 64 的差异会改变 varlen 块边界。' )
group('chunk_delta_h_pipeline fwd_o_pipeline lightning_attn_pipeline GEMM','原 cuLA/CuTe 文档按阶段拆状态更新与输出。追查 carry 经寄存器还是 GMEM、分隔 TMA 与 MMA 的屏障和最后回写的 dtype。')
group('compute_epilogue_tile_shape_analysis','该 helper 从已安装 CUTLASS DSL 取 epilogue tile shape；应保留包版本、具体输出 layout 与 tile 参数。')
group('20250422-new-kernel-deep-dive 20250929-hopper-fp8-sparse-deep-dive','FlashMLA 对 Hopper 的解码分块比较在原 KV 布局与 token/head 规模下成立，sparse FP8 的取数/反量化需与 dense 版本分开。')
group('block_scope device_scope thread_level warp_level','CUB 各级算法的协作域由接口决定；warp、block 与全设备算法的参与线程、临时空间和调用位置不同。')
group('memcpy_async memcpy_async_tx barrier_arrive_tx barrier_expect_tx barrier_native_handle pipeline_producer_commit','异步搬运与 barrier 的 arrival 和 transaction 分开记账；tx 型接口按搬运字节完成，consumer 在 phase 完成后读 shared。')
group('make_pipeline producer_acquire producer_commit consumer_wait consumer_wait_prior quit destructor role shared_state thread_groups','为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。')
group('exceptions','libcu++ 在 device 的异常路径映到 terminate；不要依靠 host 式栈展开处理 kernel 内错误。')
group('atomic_thread_fence fetch_max fetch_min memory_model execution_model','原子操作和 fence 分别带 memory order 与 thread_scope；host/device 互见性还依内存可访问性与执行顺序。')
group('maximum_minimum bit_reverse bitfield_extract bitfield_insert bitmask ceil_div fast_mod_div ilog ipow isqrt mul_hi neg pow2 round_down round_up sincos uabs','该数学/位接口的输入类型和返回值按下面实际 API 读取。位域操作受 start/width 限制，整数除法/舍入须保留该函数的取整方向。')
group('add_overflow div_overflow narrow overflow_result sub_overflow','返回算术值和可表示/溢出状态的 API 需要调用方显式处理状态；带符号与无符号参数须与目标结果类型配对。')
group('align_down align_up aligned_size is_aligned ranges_overlap ptr_in_range','用接口显式检验或构造指针对齐/范围；提供 aligned_size 承诺前应检查实际地址及长度。')
group('is_address_from get_device_address is_pointer_accessible ptr_rebind discard_memory','指针的数值、所属内存空间、是否可由某处理器访问和可重新绑定的类型分别核；只在该函数声明的范围使用。')
group('host_device_accessor shared_memory_accessor restrict_accessor mdspan_to_dlpack dlpack_to_mdspan','view 或 DLPack 跨接口转换需保存 extents、stride、element type 与内存归属；restrict 和 shared 是各自的 accessor 合同。')
group('access_property annotated_ptr apply_access_property associate_access_property','给指针或内存区附上访存属性；它是特定访问策略，读写同步和地址有效性仍由调用端保证。')
group('lane_mask warp_match_all warp_shuffle shfl_sync','warp collective 的结果依赖参与 lane mask；对参与者以外的源 lane 不可推断合法值。')
group('make_tma_descriptor device_tensormap_initialization mapa st.async','tensor map、cluster shared 地址和异步 store 是不同操作；按 descriptor 的 dtype、rank、地址空间与 completion 选择。')
group('enable_smem_spilling','libcu++ 对启用 shared memory spilling 的编译 pragma 有定版封装；是否 spill、资源用量和速度需查最终 ptxas 与设备运行。')
group('memory_pools legacy_resources resource resource_utilities buffer event launch stream cudart_interactions hierarchy device wrappers algorithm properties','CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。')
group('work_stealing persistent','以运行时领取后续工作减少静态末波；领取者、分工粒度、返回值和安全终止按原接口。')
group('SM90_BLOCK_SIZE_TUNING','原 SM90 配置搜索按 tile/布局与 MMA 资源列出可行组，再实测筛选。')
group('BackendGuide nixl nixl_doxygen','NIXL 按 backend 注册内存与连接、提交传输并查询完成；与 Tensor Core 单卡 GEMM 的 launch 边界分开。')
group('REPO_LAYOUT RECOMMENDED_CODING_STYLE CONTRIBUTE PR-30308','项目导航、协作约定或第三方 PR 条目，周边行为依原版本接口与实际代码核。')
more={'ceil_div':'整数/枚举作向上整除。','isqrt':'求整数平方根并向下取整。','mul_hi':'给出非负整数乘积的高半部分。','uabs':'绝对值用无符号结果表示。','bit_reverse':'倒转位序。','bitfield_extract':'把给定 bitfield 移到低位返回。','bitfield_insert':'用 source 的低 width 位替换 destination 选定区域。','bitmask':'从 start 生成 width 位的掩码。','round_down':'向下取最近的给定倍数。','round_up':'向上取最近的给定倍数。','sincos':'同时计算输入的 sine/cosine。','ilog':'整数的 base 2/10 对数。','ipow':'计算整数乘方。','pow2':'判定/求输入附近的 2 的幂。','neg':'接受 signed 或 unsigned 整数并按声明的表示求相反数。'}
def main():
 out=[];objects={};ids=re.compile(r'(?:cuda|cub|cute|cutlass|thrust|nccl|nixl)(?:::[\w:]+|\.[a-zA-Z][\w.]*|[A-Z][a-zA-Z0-9]+)|\b(?:SM[0-9]{2,3}[af]?|sm_\d\d\d?[af]?|[A-Z][\w]{2,}(?:Op|Gemm|Attention|Pipeline))\b');vpat=re.compile(r'(?:[Cc][Uu][Dd][Aa](?: Toolkit)?|Python|CUTLASS|CuTe DSL)\s*(?:>=|≥|v)?\s*\d+\.\d+(?:\.\d+)?')
 for i,r in rows('r11_a_last_sources.tsv.gz'):
  if not r['treatment'].startswith('项目文档'):continue
  repo,p,oid=r['repo'],r['path'],r['blob'];c=repo.split('/')[-1];name=Path(p).stem
  if repo not in objects:objects[repo]=Objects(POOL/repo)
  txt=objects[repo].read(oid);ls=txt.splitlines();items=defaultdict(list);vers=defaultdict(list)
  for n,l in enumerate(ls,1):
   for m in ids.findall(l):items[m].append(n)
   for m in vpat.findall(l):vers[m].append(n)
  use=T.get(name) or M.get(name)
  if name in more:use=more[name]
  if not use:
   if c=='cccl' and ('/standard_api/' in p or 'standard_api' in p or 'standard/' in p):use='cuda::std 的标准库覆盖、版本差异或 header 入口，在原条目的版本限定内查；本表不将标准 API 自身作为 GPU 设备实测。'
   elif c=='nccl':
    use=('原 NCCL Communicator 示例中进程、线程、device 和 rank 逐一绑定。' if 'communicator' in p else 'NCCL 成对 send/recv 的 peer 和 buffer 必须在各 rank 匹配。' if 'point_to_point' in p else '按各 rank 同序提交集体通信并在设备 stream 确认完成。' if 'collective' in p else 'device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。')
   elif c in ('cutlass','cutlass_fpA_intB_gemm'):use='固定版 CUTLASS 的示例/接口表将具体 variant 放在项目目录 '+str(Path(p).parent)+'。按实际章节与列出的类型、构建目标、配置限定；性能文字保留原基线。'
   elif c=='cccl':use='该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。'
   elif c=='DeepGEMM':use='原版 SM90/SM100 分别要求 FP32 和 packed UE8M0 scale，左侧布局需相应转置与 TMA 对齐。'
   elif c=='FlashMLA':use='原版本将 dense decode、sparse decode、dense/sparse prefill 按 SM 与 MQA/MHA、KV dtype 分发；同一族名不共享全部 shape 支持。'
   elif c=='nixl':use='NIXL 的后端/测试按内存注册、请求与完成建立传输边界；原库命令和连接目的设备不能作为 B300 GEMM 的 kernel 时长。'
   else:use=f'{c} 的 {str(Path(p).parent)} 示例或项目接口。以原文具名 API、版本和脚本区分宿主调用、实例定义和作者报告。'
  ops=' | '.join(k+'@'+str(ns[0]) for k,ns in sorted(items.items(),key=lambda x:x[1][0])[:12])
  vers=' | '.join(k+'@'+str(ns[0]) for k,ns in vers.items())
  h=next((n for n,l in enumerate(ls,1)if re.match(r'^#\s|^={3,}$|^\*{3,}$',l)),1)
  out.append([i,repo,p,oid,h,use,ops,vers,'API 与版本在原文件；源段属作者示例、接口、工具或第三方文档，各自保有权限。'])
 for x in objects.values():x.close()
 dump('r11_a_project_docs.tsv','last_source_row repo path blob section_line technical_reading source_api_with_lines version_with_lines condition',out)
if __name__=='__main__':main()
