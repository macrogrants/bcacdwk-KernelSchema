# R3B 原件、调用与边界复查

本轮从 2026-12-04 13:05 UTC 起。B 独立题面、初答分别封存在 audit3b_initial_questions 与 audit3b_initial_blind，SHA 与落笔时间另存。以下均在初答封存后核查，作者补的定向回归不计入初见命中率。

## 采集身份与分母

- 原始 GB300 发布的 b6d72b970142dbed778212e25b1e73cb0abf3a38 → runs/study-20261021T202311Z。用 NCU 2025.4.1 Report API 离线载入 2025.4.0.0 的 34 份原 .ncu-rep，每份 1 range、1 action。24 个 campaign 的完整文件名、SHA、核名、range/action、寄存器 correlation ID 与 value 逐份相同。附表 12 个标量列共 288 格，240 格实数逐个比较，48 格 NA 逐一检查 raw 中确无该键。该表用 campaign 和完整文件名才能锁定原件。余 10 份 G 组用于覆盖计数。所有 34 个 action 均缺此次问的 eligible 和 issue-active 两键。[独立解码](audit3b_reportcheck.py) · [输出](audit3b_reportcheck.log)
- 未取作者题的另一档，C1-copy03 vs C2-copy03 为同名 03_ldgsts_s4_bif32.ncu-rep、同一核，却分别为 3,359,680 ns 与 3,369,664 ns。两组 DRAM 读写是 17,226,031,872+5,133,824 B 和 17,226,151,680+5,175,296 B。用后一组 duration 配前一组字节便会造出不存在的 action。C2-umma00 给 2,018,117,254.1710274 cycle/s，未采读写字节。
- 2025.4.0.0 build 36690805 的 ncu 对 --chips gb110 独立查字段。smsp__warps_eligible.avg.per_cycle_active 单位 warp，smsp__issue_active.avg.pct_of_peak_sustained_active 单位 %，解释分别为每有效周期平均候选 warp 和活跃周期发射率。用户本次报告里有可用采样才可算发射空泡。
- 独立向 NVIDIA 下载两份原 .deb，校验包 SHA，再从各包的 x86_64 collector 查询 GB110。2026.1.0.0 build 37166530 与 2026.1.1.0 build 37634170 的 11 个基名 484 行，整份 stdout 完全相同，SHA-256 为 ad7c2ebd0d0b0d02a0bacb21020f1dde1791b3015d04e9133b94ad938ff1cf51。题外增选 smsp__warps_eligible、smsp__issue_active 两基名，共 88 个派生项，两个版本也逐字节相同。均为字段定义，没有执行或产生 Session。[查询脚本](audit3b_query.py) · [两版独立结果](audit3b_query.log)
- 固定 Athanor **已提交源码** 4b36474c3b9525e96d13427d5a241792c306bb60，原 after_final/after_deep_sass.json 各取 GPU2 C/G 两行，本文默认/深采四对应用 TFLOP/s、单发 ns、Tensor % 全相符。原 k_mma.cu 的 PTX 是经典 BF16 mma.sync，F32 加到寄存器，最后仅哨值写出。源码无 warp 选举，每个 128 线程 CTA 的四个 warp 都执行热循环，单条 mma.sync 的协作单位才是一个 warp；把热循环理解成只有一个 warp 参与，C 工况工作量会少算四倍。原 compare.py 由本轮构造输入调用 CLI。250→275 GB/s 与 80→92 ns 先选 +10%；把前端 GB/s 设 0 则选择 −15% 时长比较；另验 0/1 → INVALID，100→101 严格 +1% → NEUTRAL。0/0 字符串两边相等，独立正确性样本仍为零。[调用记录](audit3b_hostcheck.log)
- E40001 真 GEMM 的 validation 在配对的 .worker.json 中；DRAM、ns 在 .ncu-rep 中。业务输入来源和报告以相同 stem/shape 配对，不将 PASS 误称为 NCU metric。独立抽 04_8192x8192x8192_persistent_2cta_256x256 的 worker，也有 first_launch 和 after_profiled_launch 均 PASS、最大绝对误差 0、atol 0.1、rtol 1e-5，配对 action 读写 2,053,920,000+273,749,760 B、557,536 ns、4,174.923 GB/s。把另一采集 epoch 的自测摘要、GB110 字典、500 个 active.max 参考周期拼成这次 Session 均无依据。

## B300 延迟、吞吐、地址

- gpu004 f2b4f8fb 的 b300.measured.json 在 2026-10-12T22:50:21Z 留有 7 个 event 样本。CPU 重新取最小/中位/最大为 346.1266276/346.2300212/346.4042562 ms/kernel，按百万 hops 换成同值 ns/load。CycleScope 8cc965b1 的 memory.l2.service.json 登记 320.726562；它是发布汇总，未用其重造 near/far 的逐 SM 样本。本轮另外在 CPU 跑 262147 元素、524295 步的工作集建环校验。未执行设备 load 计时。
- Moral 原三批 raw/umma_throughput.csv，对每批严格取同 method、N、depth，均含 30 个 correctness=OK 样本。逐行以 elapsed_cycles/(iterations×depth) 重算，三中位均值在 N256、depth256 为 129.484203/130.547387 cyc/UMMA（单/双 SM），新选 N64、depth16 得 70.441937/91.258375。四组共 360 个样本。这里不将这组 depth 测窗当成 H5 单步 334.6 的第二次实验。
- 对 4 B 标量 lane 地址展开，stride 0、1、2、3、6、16、32、33 的最多不同 word/bank 分别是 1、1、2、1、2、16、32、1，可区分所有 lane 同址广播、反复访问同一 bank 的不同 word 与顺序差。另离线编译 Wiki SHFL 探针，sm_103a 全部代码有 5 个静态 SHFL.BFLY，运行无 CUDA 设备返回 77。既不能用 5 当动态操作数，亦不能据此复得 53 cyc。[重新计算脚本](audit3b_b300check.py) · [输出](audit3b_b300check.log)

## 对照原接口和可执行工况

- FlashInfer 0cb2bc9b 原 trtllm_batch_context_with_kv_cache 函数体、FP4Tensor、dtype/shape/device 检查实际在 PyTorch 2.10.0 CPU 执行；设备 SM 查询及最终 CUDA runner 替换为记录桩，装饰器未执行。T=4、H=8、D=128 时无 out 新建 data [4,8,64] 和 scale [128,64]。已有对象传入时重包相同两个 tensor，start=124 通过、125 原构造器拒绝。新发现 o_sf_scale=0.0 虽过非 None 检查，C++ 实参收到 −1.0；prefill.py 和 decode.py 都用 o_sf_scale or -1.0，launcher 将其写入 mScaleSfO。正比例 2.0 的路径与此边界分别审阅。预置 FP32 非连续 LSE 的元素 stride=(24,3)，四种传入/返回组合在 CPU 分派处如实转发；原测试的数值和 workspace guard 来自原项目 GPU 工况，CPU 本轮没有代写 LSE。原 cascade.merge_state_in_place 将 BF16 S 转 FP32 新存储，mask [::2] 的逻辑 T/F/T 与 C++ 原指针前三字节 1/0/0 分开核。[原函数体复核](audit3b_hostcheck.py)
- FlashAttention 6f644f9e 固定版 flash_attn_func 传两个独立 metadata kwargs，forward 只使用 block_sparse_tensors，backward 将 ctx.block_sparse_tensors_bwd 交给 _flash_attn_bwd（qv 为 None 的普通路径）；只给前者而不传后者，会走 dense backward。实际执行固定 SM90 选择函数，sparse Q=128/160/192/240/256/257 的主 tile M=64/80/64/80/64/64，最后一格 Q 块不能整除。核 10.3 分支、sparse normalize、确定性检查与 fixed-length GQA 的 torch.zeros 输入。SK385 已有四个 N 块，1/2 CTA 都是 524288 B/dK；把 SK 换成 513，1/2 CTA 需内部 640/768，B2 Hkv1 下分别 655360/786432 B/dK。固定版两个原入口的结论只适用于给定的 dtype/shape/每头维/前后向元数据。
- CUTLASS e8ecfad7 原 sm103_blockscaled_layout.hpp 与编译时所用头逐字节同 SHA（93361bd8…11982）。用 g++ 调用原 tile_atom_to_shape_SFA/B，对 K=17、96、144、192 和 2/3 个 batch 的全部 (row,k,batch) 做地址对照。K=144、L=3 的 SFA/SFB 全批有效数 3456/6912，容量 4608/9216 B，下批首址 1536/3072 B。文档的 Python 示例在四组也输出一致。固定 CuTe DSL elementwise add 的标量 loadA/loadB/storeC 同用 pred=frgPred，来源是 identity tensor 的逐坐标 elem_less；QuACK 0735c7d4 的 Hadamard 写回还有外层 row_is_valid、is_even_N 和向量包，不泛化成同一条向量谓词可任意截断。[原生布局探针](audit3b_scale.cc) · [编译与输出](audit3b_compilecheck.log)
- ptxas 13.1.115 独立重组 multicast FP32 标量，除 Wiki 原目标 sm_103a，另取 sm_100、sm_90a。三个 target 各跑 relaxed/acquire/release。6 个合法产物同为 0x20 LDGMC.E.ADD.F32.RN.STRONG.SYS；acquire 后 0x30 加 CCTL.IVALL，两次合法写回分别在 0x50、0x60；3 个非法读 release 全部退出 255。未建立设备多播 VA，未运行跨卡归约。[独立编译脚本](audit3b_compilecheck.py)

本轮没有 B300 板卡，新增的是可复查的原报告读数、CPU/编译证据与目录检索轨迹。历史 SHFL 53 cyc、MMA 334.6 cyc、TMEM x32 53 cyc 等数值均按对应文档的实测来源引用，未在本审计对其逐项复测。
