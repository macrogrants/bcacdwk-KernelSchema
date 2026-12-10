"""Engineering contracts for source occurrences that differ only in operand names.
Each match is for the invoked operation, never for a name merely mentioned in an error message.
"""
from dataclasses import dataclass
import re
@dataclass(frozen=True)
class Contract:
    slug:str
    names:str
    heading:str
    answer:str
    example:str
    page:str='cuda-cpp/launch-and-data-movement'

def c(slug,names,heading,answer,example,page='cuda-cpp/launch-and-data-movement'):
    return Contract(slug,names,heading,answer,example,page)
contracts=[
c('current-device',r'cudaGetDevice|torch\.cuda\.current_device','当前线程选了哪块 GPU','cudaGetDevice(&ordinal) 把当前 host 线程所选设备的 ordinal 写入整型输出，函数本身返回 cudaError_t。PyTorch 的 current_device() 直接返回 ordinal。用它索引设备属性，切换设备前保存原 ordinal，结束时恢复。','在可见设备至少两块的进程，先保存 ordinal，再 cudaSetDevice(1)，第二次查询应得 1。CUDA_VISIBLE_DEVICES 会重编号。NCCL 这一版的 commDeregister 在 reg 为空时直接退出；非空则保存设备并切到 comm->cudaDev。若找不到 handle，或递减后仍有 localRefs/graphRefs，都会先于恢复原设备的 L191 返回。blocking group 则在 groupLaunch 成功后才恢复，失败转 fail。移植时用这些提前返回逐条验证线程设备是否按调用方预期恢复。[注销引用与恢复](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L171-L193) · [blocking group](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L845-L852)'),
c('select-device',r'cudaSetDevice|torch\.cuda\.set_device','怎样切换并恢复设备','传目标设备的可见 ordinal。检查返回状态后，再创建 stream、分配设备内存或启动 kernel。多线程调用者需各自设定。','作用域入口读原 ordinal、切到目标，成功退出与提前返回都恢复原 ordinal。'),
c('device-attributes',r'cudaDeviceGetAttribute|cuDeviceGetAttribute|cudaGetDeviceProperties|torch\.cuda\.get_device_(?:properties|capability)|cudaGetDeviceCount|torch\.cuda\.device_count|torch\.cuda\.is_available','设备可见性、能力与函数预算','设备计数与属性查询回答不同问题。CUDA runtime 的单属性接口接收结果指针、属性键和设备号。PyTorch 的 get_device_capability 返回 (major, minor)。要判断某个函数能否驻留还需同实例的 block、寄存器与动态 shared 请求。','选定 ordinal 后分别读默认每块与 opt-in 每块 shared 上限。把上限和该函数的请求比，不能拿 GPU 的 shared/SM 直接批准单 CTA 请求。'),
c('cuda-error',r'cuda(?:PeekAtLastError|GetLastError|GetErrorString|GetErrorName)|cuGetError(?:Name|String)|C10_CUDA_KERNEL_LAUNCH_CHECK','启动提交和异步失败怎样分开','cudaGetLastError 取出并清除当前 host 线程的 runtime 错误，cudaPeekAtLastError 保留该状态。cudaGetErrorString 只把已有错误码译为文本。显式同步调用的返回值才能捕获该等待范围内的延迟错误。','保留 launch 后的检查结果，再保留 cudaStreamSynchronize(stream) 的结果；调用错误与执行期间越界可能在不同位置出现。'),
c('device-alloc',r'cuda(?:Malloc|MallocAsync|MallocManaged|Free|FreeAsync)|torch\.cuda\.empty_cache','内存分配的单位与寿命','cudaMalloc/Async 的大小是字节，成功时写出设备指针。异步申请和释放受指定 stream 排序。Managed 分配还涉及访问者和迁移。empty_cache 释放分配器缓存中可回收的块，仍被张量持有的存储继续存活。','64 个 float 的裸空间为 256 B。另一 stream 第一次使用之前建立依赖，最后使用之后才排入释放。'),
c('cuda-memcpy',r'cudaMemcpy(?:Async|Peer|PeerAsync|2D|2DAsync)?|cuMemcpy(?:DtoD|DtoH|HtoD)(?:Async)?','怎样确定复制的方向、字节与等待方','runtime 一维复制的前三个操作数依次是目的、源和字节数。kind 确定地址空间，Async 的 stream 决定队内顺序。Peer 接口还单列两端的设备号，二维复制的 width 按字节且与行距 pitch 分开。','拷 64 个 float 用 256 B；D2H 异步后要让 host 等待完成才能读取。跨流消费者可等待 producer 记录的 event。'),
c('cuda-fill',r'cudaMemset(?:Async|2D|2DAsync)?','填充值按什么单位重复','一维 cudaMemset 在指定字节数内重复低八位。异步版本还接收 stream，二维版本分别指定 pitch、width 与行数。','向一个 float 的四个字节填 1，位型为 0x01010101；写 1.0f 应使用类型化写入。'),
c('function-opt-in',r'cudaFuncSetAttribute|cuFuncSetAttribute|cudaFuncGetAttributes','动态 shared 的 opt-in 绑定到谁','cudaFuncAttributeMaxDynamicSharedMemorySize 作用于传入的具体 kernel 实例，值按字节。切换特化后要对新的函数检查属性、设备 opt-in 上限和实际 launch 请求。','设 98,304 B 上限再以较小动态 shared 启动，只分配 launch 请求的字节数。改变函数实例或超出设备 opt-in 上限时重新检查返回码。'),
c('launch-configuration',r'cudaLaunch(?:CooperativeKernel|KernelExC?|Kernel)|cuLaunch(?:Kernel|KernelEx)','grid、block、动态 shared 与 stream 如何进入启动','普通启动传函数、grid、block、实参区、动态 shared 字节和 stream。扩展启动将相应配置与可选 cluster 属性放进 config；协作启动还受协作能力和同时驻留约束。','固定 block 和工作集，改变 grid 前先算每个 CTA 的 tile 和尾块覆盖；调整 cluster 后要再核 grid 的整组切分。'),
c('occupancy',r'cudaOccupancyMaxActiveBlocksPerMultiprocessor(?:WithFlags)?|cuOccupancyMaxActiveBlocksPerMultiprocessor','每个 SM 能驻留几个 CTA','输入必须是具体函数、每块线程数和动态 shared 字节数，输出为该配置每个 SM 理论可同时驻留的 block 数。','要换算活跃 warp 比例，用 blocks/SM 乘每 CTA 的 warp 数再除以设备的最大 warps/SM；此上界不能代替一次 kernel 的实测利用率。'),
c('stream-order',r'cuda(?:DeviceSynchronize|StreamSynchronize|StreamWaitEvent|EventRecord|EventSynchronize|EventElapsedTime|EventQuery)|torch\.cuda\.synchronize','哪一个等待能保护消费者','EventRecord 在给定 stream 建立完成点，StreamWaitEvent 为另一个 stream 添加依赖，EventSynchronize 或 StreamSynchronize 让 host 等待。EventElapsedTime 取已完成事件对的时间差，单位 ms。','A 在流 s0 写缓冲、record(e,s0)，B 在流 s1 wait(e) 后读。只让 host 调用 EventRecord 不会让 s1 等待。','cuda-cpp/stream-event-and-validation'),
c('shuffle',r'__shfl(?:_sync|_(?:down|up|xor)_sync)','怎样指定参与 shuffle 的 lane','掩码列出应参与这一条 intrinsic 的 lane；width 按二次幂划分子组。直接取 lane、按距离向上/下移与按位异或选择不同来源。读取未参与或无有效来源的 lane 不可作有效数据。','width=16 将 warp 分成两组。以 xor 1 交换每组中相邻 lane 时，两端均须参与同一条指令。'),
c('warp-mask',r'__activemask|__ballot_sync|__syncwarp|__syncthreads','活跃掩码与参与者在哪里确定','ballot_sync 收集给定掩码中谓词为真的 lane，activemask 返回当前发散位置的活跃掩码。syncwarp 的会合范围是其掩码，syncthreads 要求 CTA 的参与线程按同一控制协议到达。','条件分支前对参与谓词 ballot，然后用同一组的掩码作 warp 操作；跨 CTA 通信另需匹配范围的协议。'),
c('collective-errors',r'NCCLCHECK(?:GOTO)?|CUDACHECK(?:GOTO)?|C10_CUDA_CHECK','调用失败后从哪里退出','检查宏消费内部调用的返回状态。NCCLCHECK 失败时返回错误，NCCLCHECKGOTO 将错误写回传入变量并跳到清理标签。应分别检查原操作状态、已取得资源和清理路径。','已分配通信缓冲后再注册失败，走 fail 清理路径。CUDA runtime 的错误类型与 ncclResult_t 分开保留。','cuda-cpp/communication-build-and-error-paths'),
c('nccl-calloc',r'ncclCalloc|ncclTypeSize','元素数、类型宽度和总字节怎样换算','ncclCalloc 的计数以输出指针的元素类型为单位；ncclTypeSize 给出相应通信数据类型的字节宽度。换算前分别确定指针类型或 NCCL 枚举。','若每 rank 需要两个条目，nRanks=8 请求 16 个条目；所需字节另乘 sizeof(*ptr)。','cuda-cpp/communication-source-inputs'),
c('nccl-env',r'ncclGetEnv|NCCL_PARAM','环境键怎样进入默认值与覆盖','NCCL_PARAM 的参数给出访问器名、环境键的尾部和缺省值；ncclGetEnv 读具体键。区分缺键、自定义值以及后续消费者的范围检查。','调试通信路径时记录环境键、是否设置以及该固定版本实际读取的缺省值。一个键被查询不能证明某个传输后端已经选用。','cuda-cpp/communication-source-inputs'),
c('printf',r'(?:cute\.|device_)?printf|cute::print','怎样有选择地打印一个线程的状态','打印位于 kernel 内时，控制条件决定哪些 lane 和 CTA 执行。对于同一标量，先把打印收窄到一个已知 lane，再核值及其所在迭代。','在 lane 0 且 block 0 打印一次，再解除 block 条件查看每个 CTA 的结果。输出行的显示次序不能用作跨 CTA 同步。','cute-dsl/client-debug-output'),
]
dsl='cute-dsl/client-layout-transforms'
def d(slug,names,title,answer,example,page=dsl):
    contracts.append(c(slug,names,title,answer,example,page))
d('shape-stride',r'cute\.make_(?:ordered_)?layout|cute::make_layout','同一组逻辑坐标怎样得到不同地址','make_layout 指定 shape 和 stride；make_ordered_layout 以 mode 的 major 顺序构造紧凑 stride。分别检查逻辑元素数与最大地址跨度。','shape=(2,3)，stride=(1,2) 或 (1,4)，坐标 (1,2) 的偏移分别是 5 或 9；两者均有 6 个逻辑元素。')
d('view',r'cute\.(?:make_tensor|recast_tensor)|cute::make_tensor','构造视图会不会复制数据','指针或 iterator 提供存储，layout 负责地址变换。切换 view 时仍引用同一底层存储；改变元素类型须同时核位宽和单位。','用两种 stride 的视图写同一底层 buffer，对照 (1,2) 的偏移和实际改动的地址。')
d('tile-view',r'cute\.(?:local_tile|zipped_divide|tiled_divide|logical_divide|flat_divide|local_partition)','如何把工作 tile 映到原张量','先将源 layout 与 tiler 分解为 tile 内坐标和外部 tile 坐标，local_tile 再选中工作 tile。不同 divide 变体给出的 mode 分组不同，后续 selector 必须与对应 rank 配套。','一维长度 130 按 64 分块，最后一块只含两个有效坐标；thread 分区和视图构造都不会替最终 load/store 屏蔽另外 62 项。')
d('size-span',r'cute\.(?:size|cosize|size_in_bytes)|cute::(?:size|cosize|size_in_bytes)','分配按元素数、地址跨度还是字节','size 取逻辑 mode 的元素数，cosize 取 layout 像空间所需跨度。计算存储字节时还要带入元素位宽和格式的打包单位。','shape=(2,3)、stride=(1,4) 时 size=6、cosize=10；按 BF16 裸元素覆盖完整跨度需 20 B。')
d('tensor-rmem',r'cute\.(?:make_rmem_tensor(?:_like)?|make_fragment(?:_like)?)','什么时候创建线程私有的 fragment','按线程分区后的 shape、dtype 和访问布局建立 register fragment。它有自己的值，需显式 load/copy 才获得源张量数据。','用 half 输入生成 FP32 累加 fragment 时保持每线程坐标对应关系，初始化再做 MMA。')
d('domain',r'cute\.(?:domain_offset|crd2idx|idx2crd|make_identity_tensor)','怎样核对 tile 坐标对应的原位置','identity tensor 用坐标表示元素，domain_offset 移动视图原点；crd2idx 按给定 layout 求线性位置。用于尾块判定时，数据张量与坐标张量要经过对应的分块。','stride=(1,4) 的 (1,2) 对应线性偏移 9。核边界时使用分块前的逻辑域，不能用该偏移代替行号。')
d('layout-modes',r'cute\.(?:slice_|core\.slice_|select|dice|group_modes|flatten|append|prepend|filter_zeros|get|take|rank|depth|shape|stride|coalesce|composition|blocked_product|raked_product|tile_to_shape)','如何区分变换后的 mode 与坐标','选择或切片保留指定 mode，group_modes 合并其嵌套结构；coalesce 仅按可合并 stride 压缩，composition 把前一映射的结果交给后一映射。用同一组坐标核变换前后 offset 与 rank。','(2,3):(1,2) 可以合并成长度 6 的连续 mode；把第二个 stride 改为 4 后，同样的逻辑大小存在空洞。')
d('tile-rounding',r'cute\.(?:ceil_div|round_up|round_down|evenly_divides)','尾 tile 的数量和合法访问如何区分','正整数长度 n 以宽 T 切分时，ceil_div 给出覆盖所需的块数，整除谓词另检 n%T 是否为零。尾谓词约束最后一块的有效坐标。','129 项按 128 切分有两块，最后一块只有 1 项有效。')
d('warp-identity',r'cute\.arch\.(?:thread_idx|block_idx|block_dim|grid_dim|warp_idx|lane_idx|cluster_idx|cluster_dim|block_idx_in_cluster|make_warp_uniform|elect_one)','lane、warp、CTA 与 cluster 坐标各指谁','在相应作用域取坐标。warp 内选 leader 发 TMA 或记 barrier 时，其他 warp 仍可作为消费者。cluster 中的 CTA rank 与整个 grid 的 CTA 编号属于不同坐标系。','一个 CTA 有 128 线程，即 4 个 warp。每个 warp 选一个 leader 会产生四个发起者；要限为一个 CTA 发起者，另加 warp 选择。','cute-dsl/client-warp-participation')
d('mma-call',r'cute\.gemm|cute::gemm','A/B fragment 怎样与累加器配对','从 tiled MMA 取得线程 slice，分别按 A、B、C 的布局分区，在相同的 K tile 上执行乘加。累加初值、操作数所在空间和最终转换由选定 atom 与调用者决定。','换 K 分块时用两块输入分别产生 2 和 3 的点积，检查第二块接续已有结果得到 5；核对清零只发生在预期边界。','cute-dsl/client-mma-data-paths')
d('async-copy',r'cute\.(?:copy|autovec_copy)|cute::(?:copy|cooperative_copy)|cpasync\.CopyBulk(?:G2S|S2G)Op','搬运完成用哪一种协议','先按源与目的地址空间选方向，再匹配 atom、lane 分区和完成协议。TMA global→shared 与事务 barrier 的 expected bytes 配对，shared→global bulk group 用其 commit/wait 协议。普通线程 copy 与 TMA 另判。','传一个 16×16 BF16 tile，原始 payload 是 512 B；若一条 barrier 追踪多个传输，把它们实际完成的事务字节合计。','cute-dsl/client-copy-protocols')
d('tma-desc-fence',r'cpasync\.fence_tma_desc_(?:acquire|release)|cute\.arch\.fence_proxy','描述符何时可供异步代理使用','核对修改描述符的执行者、地址空间和使用它的异步代理。按实际指令区分普通数据的可见性、tensor-map 更新的 release/acquire，以及 TMA 传输的完成通知。','修改 tail 描述符后再发起依赖这份描述符的传输。消费者等待 tile 的 mbarrier 只能处理相应传输的完成。','cute-dsl/client-barrier-and-registers')
d('warpgroup-commit',r'warpgroup_(?:arrive|commit_batch|wait)|cute\.arch\.warpgroup_(?:arrive|commit_batch|wait)|tma_store_(?:arrive|wait)','提交和等待同一组异步操作','GMMA 的 warpgroup arrive、commit、wait 分隔寄存器依赖和已提交组。TMA store 有自己的 bulk group 与 wait；复用源 shared tile 前等待相应 store 已完成读取。','wait<0> 等待选定协议的所有已提交组。不能把 GMMA group 的等待用于保证先前 TMA store 的源空间已经可改写。','cute-cpp/async-ownership-and-waits')
lookup=re.compile('|'.join(f'(?P<c{i}>{rule.names})' for i,rule in enumerate(contracts)))
def contract_for(name):
    m=lookup.fullmatch(name.strip().lstrip(':'))
    return contracts[int(m.lastgroup[1:])] if m else None
