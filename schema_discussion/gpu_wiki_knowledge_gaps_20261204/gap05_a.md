# R05A　CUDA 五栈的准入、操作数和实编结果

R03 的 R05A 九个工单均落在原 E 号。另接 R04B 的 FP4 指令次序；原三方分片复读补入旧 grouped 访客的 workspace 和不同 CUTLASS 版本的 DLPack 流参数。37 个 Wiki 文件中 20 个是原 E 正文，新增实物为两行流水预算 TSV、一个 Python 坐标算例、两个独立 PTX 模块。没有分配新 E 号。[九单、交接与分片追加的落点](gap05_a_orders.tsv) · [文件的前后 SHA-256](gap05_a_files.tsv)

## 读者现在可以从哪里检验结论

| 原问题 | 离线入口与可检验的答案 |
| --- | --- |
| 两个 SM103 例 89 tile 的资源 | 从 [AB / SF 预算](../../gpu_wiki/programming/cute-cpp/E60008-pipeline-storage-and-wait.md#stages) 可用一级大小、epilogue carveout 和每 CTA 存储复算 4/7、6/7。2SM 的第一次余数 7,780 B，第二次余 3,156 B；barrier 期望 65,536 / 9,216 B。换 VS32 后每 K768 消费两份 SF。手工取 StageCount<4> 在该 builder 的 get<1>(int) 编译失败。 |
| grouped 的用例名、输入和门禁 | [三组实际形状和 host 参数](../../gpu_wiki/programming/cute-cpp/E60016-gemm-test-shapes-and-fixtures.md#grouped-inputs) 给全四种构造窗的 12 个 MNK。保留首组，只将第二组 K 从 448 改为 449，原主循环 true→false，省去 host 形状又为 true。1SM VS32 的两个动态 FP4 类型先被 atom 拒绝。例 90 的直接 CLI 33×64×225 和 benchmark 行读成不同形状。 |
| 一个冒号能否被拒绝 | [逐层索引与 setter](../../gpu_wiki/programming/cute-dsl/E70007-jit-targets-and-ffi-inputs.md#slice-canonicalization) 和本地 Python 例核完整 slice、显式 ::1、层内两个省略号与填零个 mode。4.4.0 搭配固定补丁用宿主接收器实调，记录两对坐标和值。 |
| FFI 的单位、位和 stream | [packed x2 与裸指针](../../gpu_wiki/programming/cute-dsl/E70007-jit-targets-and-ffi-inputs.md#packed-ffi-and-alignment) 给出 16,384 B 对应 32,768 个 nibble、DLPack padded 标志位 2、FP16 字节偏移 14，及 FP32 指针位移后的 4/8/16 B。三个固定前端的普通 producer 传参见同一节。 |
| 多卡地址和目标 | [multimem 的指令对照与 VA](../../gpu_wiki/programming/ptx/E80004-barriers-fences-and-memory-orders.md#multimem-code-and-address) 给出四个 b32，SM80 两种格式的两句均拒绝。sm_90 / sm_103 的每个函数均能在 0x20/0x50 找到对应 LDGMC、STG。NCCL 另做加设备、绑定、映射和授权。 |
| green context 的 grid | [例 95 的分区与驻留](../../gpu_wiki/programming/cuda-cpp/E50012-occupancy-and-launch-geometry.md#green-partition) 区分请求、实际 resource 的 SM 数、device 0 全卡 SM 数和带 stream 的 max_active_clusters。CUDA ≥13 且假设粒度 8 时 1→8、19→16。已和 R05B 的 E40006 互接具体锚。 |
| RowMajor 尾部空槽及打印线程 | [容量 10 与 frag[0]、frag[8]](../../gpu_wiki/programming/cute-cpp/E60002-tensor-layout-span-and-stride.md#legacy-capacity-and-print) 解释最后有效偏移 7、每 CTA 仅特定线程出字、FP16 每 128 B 显示行 64 项。 |
| 排序输出与部分位 | [CUB 的 DoubleBuffer](../../gpu_wiki/programming/cuda-cpp/E50030-cub-temporary-storage-and-collectives.md#radix-double-buffer) 查 keys/values 各自 Current()、符号变换后位区间及稳定零值标签 b,a,c,d。原签名已用 CCCL 87686768 编译。 |
| 稠密 Hopper seesaw 谁发 TMA | [FlashMLA dense](../../gpu_wiki/programming/cute-cpp/E60018-blackwell-fmha-forward-and-backward.md#flashmla-dense-consumers) 写明初始 K 块为 CTA 线程 0 发九次，稳态 WG0/1 的首线程分别领 [0,4)/[4,9)，输出各 64×256。3 WG 教学表和稀疏 FP8 路径都保留各自边界。 |
| FP4x2 的“第一项” | [PTX 签名和有序机器源](../../gpu_wiki/programming/ptx/E80003-async-bulk-copy-and-address-spaces.md#conversion) 给出逻辑 [1,−3]→0xD2，直接 PTX dst,1,−3→0x2D；同一 sm_103a 函数的 LDG first→R0、second→R7，F2FP 取 R7、R0，STG.E.U8 写 R7。E20014 的 R4 修正已回接。 |

## 构建、重放与许可

原物按固定父/子版本、路径、精确行、blob 身份登记。全部 Wiki 新程序为自写的小输入，静态转换结果用文字和短指令转述。CUTLASS C++ 与 CCCL 的具名头按源内许可留在采集区；本轮未将这些头或摘取的原单测、专有 CuTe DSL runtime、第三方测试、SDK 头和 cubin 原样加入 Wiki。讨论区的探针指纹用于作者复验，普通读者只需 Wiki 正文、同目录的表与 examples。20 个探针条目按输入、工具、实际返回与未执行步骤分列。[47 个源坐标](gap05_a_sources.tsv) · [实编与宿主检查](gap05_a_builds.tsv)

在单独复制的 Wiki 上运行 `python3 gap05_a_verify.py /path/to/copied/gpu_wiki --assemble`。9 个目标锚和 28 条工单或交接跨链通过检查，37 个交付文件与截面指纹相符，涉及页面的 430 个本地链接和目标锚有效。校验实际运行自写 slice 程序、重新计算两次除法和 12 个 grouped 形状；在临时目录从随书原件重新组装三种目标的 multimem，并从 FP4 cubin 重新提取两个 LDG、F2FP、U8 store。该复检的 `--assemble` 使用 CUDA 13.1.115 核约定的相对 PC。[可重跑检查](gap05_a_verify.py) · [输出](gap05_a_checks.json) · [跨链逐条表](gap05_a_crosslinks.tsv)

额外的 `StageCount<4>`、type-erased VS32 均在模板实例化拒绝，正常自动配置与 legacy grouped visitor 在主机实返。SM100 例 95 用 CUDA stub 链接成功。4.4.0 + QuACK 的坐标及 setter 转发成功，真实 MLIR 的混版尝试在 R02 的独立进程异常退出，正式 QuACK 锁是 4.6.0.dev0。没有用本轮设备运行或真实复合的 NVLS 程序来解释历史数据。

## R06B 可继续复核

- 对 R3 的“版本同名或背景”分片，已实际从三个原构造函数体捕获 kwargs。对此前未签的 cute-gemm 原生内嵌子树，核得预计算表 5 tiles / 2 CTAs 为 48 B，device-only 为 0 B；同树 RowMajor 的容量公式与例 03 重合，不增加独立问题。[每项先前处置、实物和边界](gap05_a_shard_review.tsv)
- 本轮未逐实例覆盖其余 CUTLASS pin 的 stage builder、混合 runtime/static 元素组合、2CTA 及其他 epilogue/scheduler。不能把同名文件或相同代码段的已有哈希等同于所有版本编译通过。可换 2CTA、N 与输出类型，再把失败定位到 atom、collective 或 kernel，保留当前测试中的区别。
- 待站上验包括实际 CC 10.3 三组 GEMM、混合设备编号、SM100 分区返回值及带宽/驻留、多卡 NVLS 可写/可归约映射、CUB 标签读回及锁定依赖下的 CuTe MLIR/设备访问。H800 的两种“up to”工况缺原单次输入/trace。当前程序、SASS 与 CPU 成功例均有可查边界。
