# R1B　编程、性能报告与 B300 微测交叉核对

冻结初答、分目录冷查、实际源码运行分开，见同目录 audit1b_initial*、audit1b_directory.md 与下列支持文件。原始正式 Wiki 未修改。没有网络检索或设备采集。以下优先级按错误结论和定位成本排序；# 后的新锚名是供实施者的建议。

## P0　报告资源表的合并键会拼出不存在的 B300 launch

落点为 E40006#identities，并统一 #resources、#limits、#dimensions、#clock、#distribution 和后面所有同名 Cn-00/01。Moral gb300-microbench b6d72b970142dbed778212e25b1e73cb0abf3a38，原件为 runs/study-20261021T202311Z/campaign-{1,2,3}/ncu/*.ncu-rep；共 24 份，全部一个 range、一个 action。SDK 是离线读端 2025.4.1；C1 UMMA Session 的生产端 2025.4.0.0 build 36690805，CUDA Version 13.3，B300 SXM6 AC CC10.3、148 SM。BSD-3-Clause，Antonio Moral 2026；重述读数即可，读者无需作者原报告。

| C1 同名短号的实际文件 stem | (registers 实例 ID, 值) / 分配 regs | grid.x / block.x / cluster.x 原字段 | allocated shared B / 理论 warp % | GPU ns | DRAM read/write B | SM 平均 GHz |
| --- | --- | --- | --- | --- | --- | --- |
| 00_ldgsts_s2_bif16 | (0,32) / 32 | 148 / 128 / 0 | 117888 / 6.25 | 5534048 | 17226318080 / 5102848 | 未采 |
| 00_umma_1sm_n256_d256 | (0,56) / 56 | 1 / 128 / 0 | 13440 / 56.25 | 17288384 | 两项未采 | 2.019172692 |
| 01_tma_s2_bif16 | (0,16) / 16 | 148 / 128 / 0 | 117888 / 6.25 | 5695040 | 17226060032 / 5372672 | 未采 |
| 01_umma_2sm_n256_d256 | (0,54) / 56 | 2 / 128 / 2 | 9344 / 56.25 | 17430080 | 两项未采 | 2.018996890 |

三个 campaign 都有同型六个冲突键。前两位是文件名前缀，两个 0 又是各 report 内的 range/action 与寄存器实例 ID；这些数字均不适于跨文件 join。完整 report 文件名含被测族；再取 range/action 和 kernel、几何。按表复算 C1 LDGSTS 的 3113.710 GB/s，仅将它自己的读写除 duration。把 UMMA 平均时钟接到这次 copy 属于错配，clock sum 298.837558 GHz 也只属于该 UMMA。保留 typed NA。现版“点击短名可回 launch”实际为纯文本；放一张 24 项本地 TSV、或在所有表直接区分 C1-copy00 / C1-umma00；10 份 G 组另保留原身份。验收对 24 份校 unique(campaign,stem) 与 6 个重复前缀、所有表中短号可逆至单份文件；无需采新卡。支持 audit1b_reports.py、audit1b_reports.tsv（含 SHA/核名/完整字段）。命令：PYTHONPATH=<NCU SDK>/extras/python python3 audit1b_reports.py <study目录>。

## P0　把 FlashInfer 的中间态断言当调用者 guard，会拒掉两条合法输出路径

落点 E50032#host-guards 新增 #nvfp4-output 与 E50003（现有 predicates 表 124–127 行）。纠正 E50032-flashinfer-guards.tsv 的 17、18、75、76 行；其他所有同类行应按是否在源码中给变量重新赋值逐项复查，不能把全表承诺为入口“完整条件矩阵”。AKA e09aea9a1c888171d188559398e9d9ebe5b9eadf 的 reference-projects/flashinfer 0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf，Apache-2.0。来源 flashinfer/prefill.py:4293–4350、4373–4427；decode.py:2725–2749、2797–2855、2886–2940；utils.py:646–664、727–797；csrc/trtllm_fmha_kernel_launcher.cu:245–254、300–311、524–529，真正的 TRTLLM-gen CUDA launch 从这些包装器取得输出和 LSE 指针/stride。

可刊说明：合法输入可显式选 out_dtype="nvfp4" 且 out=None；也可给 FP4Tensor 并省略 out_dtype。后者先解开 out.data 与 out.scale、保存起始行并把 out_dtype 补成 "nvfp4"，再校验内部 out 已是 torch.Tensor。新分配需先给 dtype 字符串，否则普通输出有自己的分支。两路都要求 query=FP8 E4M3FN、o_sf_scale 非 None、SF vec_size 缺省或 16；传一个裸 uint8 tensor 当 NVFP4 out 会被拒。auto decode 在 CC major=10 时选 TRTLLM-gen，XQA 拒这种输出以及 LSE。对于 Q=[T,H,D]=[3,8,128]，data=[3,8,64] uint8 共 1536 B；新 SF=[round_up(T,128),round_up(H*D//16,4)]=[128,64] E4M3FN 共 8192 B，起始行零。复用时检查已有行数（128 的倍数）及足够宽；start125 + 3 = 128 合法，start126 + 3 > 128 在 FP4Tensor 构造就拒；[256,64] 可从 126 起，留够三行。两路返回新 FP4Tensor 包装，复用时保留两个输入缓冲和 start。公式中的 SF 存储是内核所需 swizzled 组织，仅有 shape 并未解码。

若预置 lse:[T,H] float32，host 会传实际 token/head 的元素 stride。即使 return_lse=False 也传入这个地址，但 Python 只返回 out；True 返回 (out,lse)，预置时返回同一 lse 对象。仅设置 True 则内部申请。prefill 测试 tests/attention/test_trtllm_gen_attention_prefill.py:230–256、267–317、495–517 的 FP16 正交四态验证了 NaN 哨兵、对象身份、参考以及 workspace guard；decode 对应 test_trtllm_gen_attention_decode.py:855–865、894–961、1178。两套 LSE 正确性对照主动跳过 FP8 Q、NVFP4 O 等，不能用这些测试证明 FP4+LSE 联合数值。FP4 另由 decode 测试的 create_output:383–422、unpack_compare_nvfp4:431 起及两入口的实际 caller 与输出比较覆盖；本轮未运行 GPU pytest。支持 audit1b_host_checks.py/.out，直接执行实际源码里的 FP4Tensor、两条输出 branch 及 checker；只用 CPU 张量形状替身，验证了 2 次分配、4 次别名复用与负例。发布时一个自包含形状/别名示例和一张四态 LSE 小表已足够；无需引入原包。

## P1　按 mask 的“原位”结果依赖 LSE 的 dtype 与 mask 的实际 stride

落点 E50003#fi-trace-merge-state-in-place-h32-d128。沿同一 FlashInfer pin 的 flashinfer/cascade.py:109–154 → csrc/flashinfer_cascade_binding.cu:24–32 → csrc/cascade.cu:60–100 → include/flashinfer/attention/cascade.cuh:87–115、605–618。四个数据张量经 csrc/tvm_ffi_utils.h:299–309 CHECK_INPUT（CUDA、完整 contiguous）；其中 s、s_other 在 Python 先调用 .to(float32)。FP32 contiguous s 与原对象共存储，改写能被调用方看到。若传入 BF16 s，转换产生 FP32 临时副本，kernel 即使更新成功，调用方手里的原 BF16 s 不会跟着改变；该用法超出 documented FP32 输入合同。V 仍会改，Python 返回 None。mask 文档为 bool [T]，本版 C++ 对 mask 只核 rank/长度/device，把指针转 uint8_t*，设备按 mask[pos] 连读，没有 stride 或 dtype 参数。用原存储 [真,真,假,假] 作 stride 2 的 [真,假] view：持相同 shape 的合法 contiguous mask 表示第二行不改，直接传 strided view 时设备读取开头两字节 [真,真]。在调用端准备 contiguous bool；切片经 contiguous() 重新实体化再传。本例不需要发非法指针。

数例 T=2、H32、D128，初始 V=2、other V=4，s=0、other s=1，base-2 合并得到第一行精确算术 10/3，BF16 写回 3.328125；FP32 s=1.5849624872。mask=[真,假] 第二行保持 2 与 0。源测试 tests/attention/test_shared_prefix_kernels.py:235–306 验了全真、全假与连续随机 mask，未含 stride=2 或输入 s 降精度。audit1b_mutation.py/.out 用 PyTorch 2.15.0+cpu 实际执行原 Python wrapper（去除注册装饰器，后端用等式替身），另在相同 storage 上比较逻辑索引与连读字节：FP32 原 s 更新，BF16 原 s 始终 0。硬件值只从源语义推导，没有把本轮 CPU 结果标作 CUDA 运行。

## P1　SM103 真正可达的 backward 会拒绝 SM90 可用的稀疏块

落点 E70008#sm90-backward-shapes 后新 #sm103-backward-sparse。固定 FlashAttention 6f644f9eb89c0572887986187cb0efca285a50f5（BSD-3-Clause）；flash_attn/cute/interface.py:77–93、1348–1361、1387–1432、1454–1463、1583–1602、1652–1689、1891–1904、2537；utils.py:67–99；block_sparsity.py:585–628；flash_bwd_sm100.py:86、107–108。公共 flash_attn_func/autograd 的 backward 进入 _flash_attn_bwd；将 CC 10.3 编码为 103，取 arch//10=10。架构 override 和 CUTE_DSL_ARCH 编译目标不同。限定 ordinary BF16 Dqk=Dv=128。普通 SM10x backward tile_m=tile_n=128；稠密路径 head_dim≥128 且导入前 FA_DISABLE_2CTA 未置 1 时 cluster=2/use2CTA=true，disable 后 1/false。SK=257 先补成 384（3×128），双 CTA 需偶数块再补 512。GQA 若多 Q heads 共享 KV，在这条通常路径按补后长度为 dK/dV 申请 FP32 临时区；逻辑 K 长始终 257。deterministic 不直接选择 cluster。

若传 block_sparse_tensors，103 的 cluster 变 1，SM90 之外 sparse_q 保持空，q_subtile_factor=2，因此 normalize_block_sparse_config_bwd 要求稀疏 Q/K 块恰为 [256,128]。同样输入的 sparse=[160,128] 在 SM90 M80 下可满足这项，在 SM103 因 Q≠256 抛 ValueError；[256,128] 只通过大小检查。全空 mask、缺 backward 方向索引或不完整 deterministic 顺序元数据不能由这一关保证。deterministic 需 dq_write_order，有 full_block_cnt 时再需 dq_write_order_full，还需 spt。源码在进入 normalize 前已调用预处理，因此拒绝发生在主反向内核前，不保证未发生任何 GPU 工作。HD256/256 有另行 kernel 与特性门禁，别沿用这些结论。tests/cute/test_mask_mod.py:601、628–632、727–738 有真实 backward 和梯度对照路径；源测试没有提供此机 103 的 Session。支持 audit1b_host_checks.py/.out 从固定片段运行 4 组，包括 160 的原异常。可在网页只给 4 行、一次 K 工作区例和条件，不需要依赖 DSL 软件包。

## P1　例 89 的 K 跨原子后，scale 的物理存储与有效组数分离

落点 E60001#scale-layout。CUTLASS e8ecfad75b44d1ad56264f5001d877e9e47fe080，BSD-3-Clause。examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu:374–397 用 CollectiveMainloop::Sm1xxBlkScaledConfig；sm103_blockscaled_mma_warpspecialized.hpp:144 别名实为 Sm103BlockScaledConfig，勿按同名的老 SM100 布局猜。include/cutlass/detail/sm103_blockscaled_layout.hpp:48–58、89–111 是 K-major SfAtom 与两侧 Step<_2,_1,_3>。原例对物理数组实际使用 size(filter_zeros(layout))，本组与 cosize 相等。这里是 host layout；不表示该 K 可运行整个 Ultra GEMM。

M=128,N=256,VS16。K64 每 batch SFA/SFB 512/1024 B。K80 逻辑每行 5 组，但 K64 的原子按整块扩展，和 K128 一样每 batch 1024/2048 B。K80 时每 batch 真正使用的 128×5=640 与 256×5=1280 个 scale 值；不能取这两个紧凑数量作真实 physical extent。第二个 K 原子分别有 A(0,64,0)=512；B(128,0,0)=1024、B(128,64,0)=1536。A/B 下一批首地址是 1024/2048；拿旧 K64 行内公式把 k=64 算成 4 会读错。令 G=ceil(K/64)，对本组整 128 行块的 batch，物理偏移等于 512*(G*(row//128)+(k//64)) + 16*(row%8) + 128*((row//8)%4) + 4*((row%128)//32) + ((k%64)//16)，再加各自的 batch stride。支持 audit1b_scale.cu/.out，真实 nvcc 13.1.115 + 固定原生头编译并在 host 执行，L2 给出每 batch stride；第三轮用 K80 外加 E60001 原 K64 锚验回归。

## P2　PTX 的 acquire 与 relaxed 前后指令需要成段看

E80004#multimem-code-and-address 已可回答多播 VA 的建立、范例 half 与 BF16 以及 ld_reduce、red、st 的操作角色；本页 #detail 枚举已给 sem_relaxed/sem_acquire。缺的是 FP32 带返回值与实际顺序差异，索引关键词也偏半精度。给定 PTX 9.1、ptxas 13.1.115 / sm_103a、有效 FP32 多播源、普通本地结果缓冲，multimem.ld_reduce.acquire.sys.global.add.f32 sum,[src] 与 relaxed.sys 均汇编成功，0x20 都是 LDGMC.E.ADD.F32.RN.STRONG.SYS；acquire 在 0x30 多 CCTL.IVALL，普通 st.global.f32 的 STG 从 relaxed 的 0x50 移到 0x60。release.sys 的读在同一输入返回 255，首条诊断 Illegal modifier '.release' for instruction 'multimem.ld_reduce'。不要从一个 .STRONG.SYS 或 store 助记符还原完整顺序、推断成员集合。使用本操作需受支持的 GPU / interconnect / driver，按 E80004 建立并映射 multicast 地址，普通 cudaMalloc 指针当作 src 不满足该合同。该 PTX 不用来执行对未映射地址的试验。audit1b_multimem.ptx / .out 是原创 12 行程序及真实编译三态。可为 E80004 增一个小对照并在 PTX README 直接给“取回和”词项；无需新文章。

## P2　解读 B300 工具的 before/after 结论要先识别选中的窗口与正确性门槛

落点 E40019 新 #comparison-basis；仅收入使用者需要的判法，源工具和路径可放后端溯源，不应成为独立读者的前提。ATH 4b36474c3b9525e96d13427d5a241792c306bb60 的 athanor/profiler/selftest/REPORT.md:221–227 报告同 st_stream、grid 111→1184 时应用读 3645→6474 GB/s，按原印值约 +77.6%，是原作者摘要；原报告行与 inputs 未随这对摘要给出，不能借别次 NCU duration。其 compare.py:34–45、80–106 依次选双方都有的非零应用 TFLOP/s、应用 GB/s、单次 NCU dur_ns，严格超过 1% 正/负得变化，遇 duration 用 (before-after)/before，不能把 100→80 ns 的 +20% 标成 1.20×（速度比 1.25×）。例如 GB/s 100→110、NCU 时长 100→120，工具按 GB/s 打 +10% 而这个 NCU 窗本身慢 20%；优先级不能证明两份 shape、dtype、单位和 kernel 相同。明确 after bench_valid=False 或正确性分子/分母不等才被截为 INVALID。正确性缺失仍可能给 EFFECTIVE，'0/0' 由于旧 helper 仅比对左右文本甚至显示 [OK]。输出标记不能替代相同输入上非零样本的参考。audit1b_compare.py/.out 调原件 CLI 四个最小构造，不依赖设备。与正例 E40019 C_tensor_sat 的应用 vs NCU 分子/分母连读。ATH 未见根 LICENSE；只刊自写抽象算法和已授权事实，不搬运内部代码。

## 已答后独立复核的工况与边界

- E20047#null-launch-series：用 ATH 固定版正式查询 get q:arch/grid_sched.launch.per_launch_back_to_back_us 重取。N=10 行真的是“先摊到每次，再取 grid 1..2368 的中位 2.6112，min/max=2.4096/2.6432 µs”；N=1000 行 2.2709 [2.2641,2.2912]。原入参不含各主机等待样本，未从该单条记录验证四个独立历史 host 快照，本题无需改正文。一次自然语言 search('null_launch') 没命中，之后使用先前目录提供的正式 quantity ID；没有重搜拼接字窗。收到的单条有界回包为 audit1b_launch_receipt.json。
- B300 冷查的 E20043 容量模型，已用正式 derive occupancy --regs 40 --smem 204800 --threads 256 回算。它计每块 205824 B，限制为 warps8、blocks32、regs6、smem1，最终 1 CTA / 8 warp / 理论 12.5%。已有 113/114 KiB 启动边界可帮助判断 200 KiB 举例；这轮没有重跑真卡或从派生值宣称自己复现了 1 KiB 步进扫描。
- E40017/19 中的 aggregate tensor-active 无法认 opcode：ATH 命名自测的 k_mma.cu:36–53 只有带 BF16 输入的经典 mma.sync.m16n8k16 热循环和有条件的哨值写回；GPU2 after_final.json C_tensor_sat 给 532.95 TFLOP/s / 2,922,176 ns / 93.78%，deep_sass 给 532.88 / 2,914,912 / 93.74%。独立汇总与现文一致。GPU2 缺 UUID / 完整 Session，不能当作 GPU1 已验身份的同一物理卡。PTX 不足以代替所有目标指令的动态采样。
- E60001 原 K64 的 512/1024 B 每 batch 经原生 host probe 复核，原公式在原域正确。多一个 K 原子的检验是扩充适用边界，未发现原示例的错误。
- E60016#grouped-inputs 对 grouped TMA 的 placeholder 解释有源证：array mainloop sm103_blockscaled_mma_array_warpspecialized.hpp:437–458 在 grouped 分支临时用 tile 的 SFA layout 建 SFB 描述，:1572–1648 在设备用相应 per-group 地址和真实 layout_SFB[next_group] 重写 shape/stride；不能凭 458 行报出“所有分组错误地共享 SFA”的故障。此项无需追加已经存在的总述。
- E70008 的 “SM90 sparse Q=160 保留 M80” 与 6f644f9 的实际 selector/后续归一吻合；SM103 的失配点是自身入口。E80004 已有有效多播地址与 SM90 最低 PTX 门槛、所用 v4 half/BF16 正反例；此次新增为标量 FP32 的可复现正反序列。
- 初答曾用 E50032 的当前 wording 暂判两种 NVFP4 调用失败。源赋值序与宿主实验纠正为两个合法输出分支，工作负载其余验证仍独立。初答仅给 10/3 的数学值；BF16 实际可见值与 LSE 别名条件现已补出。

## 覆盖限度与下一轮验收

先前 inventory gap02_b_shards.tsv 的 405/407 行把 FlashAttention flash_attn/、tests/ 留作索引或关键词筛后无新增，497/500/504 行把 FlashInfer flashinfer/、include/、tests/ 归到索引或未独立核成新增题。此轮为这些宽分片补了从真正 caller 到 CUDA 地址读取和可达测试的链；392/393 行 CUTLASS 对原有主线做不同 K/批次回归。仅对文中函数/固定版作判断。0 个新 B300/多 GPU 测次；没有按测试名猜测试已执行，没有读取 ATH KB 的受限原始目录。使用 ATH 原生 profiler 的代码/发布 JSON 与 KB 正式 verb 分开；KB 仅通过 query.sh 检索，不读缓存、不绕返回量上限。AKA 公开上游依赖与 Moral 的本地已下载研究都限定固定版本；外站不是 reader 前提。正式页面只需读者用得上的问题、数字、作用域和本地小例，机器绝对路径、审计过程、内部测试清单和私仓入口留在本审查。

最小复核：从三个领域分别给路径+新措辞；P0 报告题以 C2-01 任选两份报 kernel/regs/NA，P0 编程题将 T=3 改到 4 检 start124/125，写出 scale 和 returned vs mutated。P1 mask 采用 3 项非连续布尔向量对照实际字节寻址；P1 layout 改用 K96、L2 再编原头（与 K80 同 padded extent）；P1 DSL 用 SK=256 与 257，各在 disable 前后看 rounded K，并让 deterministic sparse 缺顺序字段。两项 P2 可用提交的最小样本（ptxas 编译及 CPU 构造窗口）验证。任何本地教学样例都应纯构造或保留已许可的事实，不把这批需源路径的审计脚本原样作为独立 Wiki 的使用说明。
