# cvt quant：按拼法选择计量窗口

按源类型、舍入模式和输出编码选变体；打包两个元素时同时查看每指令与每元素分母。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#cvt-f32-bf16) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## cvt quant：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-1f1a2ae9c5aa"></a>`cvt.f32.bf16` · `SHF.L.U32` | 判词 correctness pass | random+host-ref · 独立试验 f:cvt_quant/M002 · cuobjdump-SASS · BF16 到 FP32 由 SHF 左移 16 位完成 | `get i:cvt.f32.bf16/merged` · instruction_measured.csv:12 |
| <a id="v-b81f142d7d26"></a>`cvt.rn.bf16.f32` · `F2FP` | 判词 correctness pass | random+host-ref · 独立试验 f:cvt_quant/M009 · random bit-exact vs host · 最近偶舍入 BF16 在百万随机样本对齐标量与向量，回扩 FP32 无损 | `get i:cvt.rn.bf16.f32/merged` · instruction_measured.csv:11 |
| <a id="v-3436891f2fb1"></a>`cvt.rn.bf16x2.f32` · `F2FP.PACK_AB` | 实测 throughput 2.57 x-vs-scalar | clock64 · 独立试验 f:cvt_quant/M026 · microbench · BF16x2 的元素吞吐约为标量的 2.57 倍 | `get i:cvt.rn.bf16x2.f32/merged` · instruction_measured.csv:18 |
| <a id="v-b28062980a2a"></a>`cvt.rn.satfinite.e2m1x2.f32` · `F2FP` | 判词 correctness pass | random+host-ref · 独立试验 f:cvt_quant/M014 · random bit-exact · FP4 E2M1 的幅值为 0、0.5、1、1.5、2、3、4、6，每字节低 nibble 对应第一输入 | `get i:cvt.rn.satfinite.e2m1x2.f32/merged` · instruction_measured.csv:14 |
| <a id="v-d2409d861039"></a>`cvt.rn.satfinite.e4m3x2.f32` · `F2FP` | 判词 correctness pass | random+host-ref · 独立试验 f:cvt_quant/M011 · random bit-exact · E4M3/E5M2 最大有限值分别 448/57344，最小次正规分别 2^-9/2^-16，饱和最近舍入通过随机对照 | `get i:cvt.rn.satfinite.e4m3x2.f32/merged` · instruction_measured.csv:13 |
| <a id="v-b8d28455d496"></a>`cvt.rp.satfinite.ue8m0x2.f32` · `F2FP` | 判词 correctness pass | random+host-ref · 独立试验 f:cvt_quant/M017 · random bit-exact + neg-control · ue8m0 值为 2^(code-127)，RP/RZ 对参考一致，91.6 万样本结果有别，饱和上限 2^127 · f:cvt_quant/M018 · ptxas-legality · ue8m0 只通过 RZ/RP，RN 在所测汇编器被拒 | `get i:cvt.rp.satfinite.ue8m0x2.f32/merged` · instruction_measured.csv:16 |
| <a id="v-197ca6177aaf"></a>`cvt.rs.bf16x2.f32` · `F2FP.RS` | 判词 correctness pass | random+host-ref · 独立试验 f:cvt_quant/M023 · statistical (sr_stats) · 随机舍入往上取整概率随剩余小数比例变化，2^20 样本均值误差约 1e-6 · f:cvt_quant/M025 · microbench · 含随机位生成的 SR 比 RN 向量路径慢约 20%，转换本身各用单条 F2FP | `get i:cvt.rs.bf16x2.f32/merged` · instruction_measured.csv:15 |
| <a id="v-7721e4618055"></a>`redux.sync.max.abs.f32` · `CREDUX.MAXABS.F32` | 判词 correctness pass | random+host-ref · 独立试验 f:cvt_quant/M015 · random bit-exact + SASS · sm_103a 的 max.abs.f32 用一条 CREDUX，fabs 位串再 u32 reduction 也对齐参考 | `get i:redux.sync.max.abs.f32/merged` · instruction_measured.csv:17 |

## cvt quant：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-6b8edc67e00d"></a>`cvt.f32.bf16 r0, h1;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt) | rc=0 · 0040: SHF.L.U32 R5, R0, 0x10, RZ · `c9d844e86e7e181a` | rc=0 · 0040: SHF.L.U32 R5, R0, 0x10, RZ · `a3494e7bbc5cd8e1` | rc=0 · 0040: SHF.L.U32 R5, R0, 0x10, RZ · `c49e00c289887f93` |
| <a id="v-ead2455ee3c4"></a>`cvt.rn.bf16.f32 h0, r1;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt) | rc=0 · 0040: F2FP.BF16.F32.PACK_AB R0, RZ, UR6 · `5a3f43711debb799` | rc=0 · 0040: F2FP.BF16.F32.PACK_AB R0, RZ, UR6 · `be03d194a89581b8` | rc=0 · 0040: F2FP.BF16.F32.PACK_AB R0, RZ, UR6 · `dd372f5717dde0ed` |
| <a id="v-936f5a18dca2"></a>`cvt.rn.satfinite.e2m1x2.f32 u, r1, r2; mov.b16 h0, {u,u};`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt) | rc=255 · Feature 'cvt.e2m1x2.f32' not supported on .target 'sm_103' · `29476e3f87602720` | rc=0 · 0040: F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C R0, R4, R5, RZ &#124; 0050: LOP3.LUT R5, R0, 0xff, RZ, 0xc0, !PT &#124; 0060: PRMT R5, R0, 0x6540, R5 · `12f91c7dc4ff1ecc` | rc=0 · 0040: F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C R0, R4, R5, RZ &#124; 0050: LOP3.LUT R5, R0, 0xff, RZ, 0xc0, !PT &#124; 0060: PRMT R5, R0, 0x6540, R5 · `567875a5fd21c983` |
| <a id="v-479868217373"></a>`cvt.rn.satfinite.e4m3x2.f32 h0, r1, r2;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt) | rc=0 · 0040: F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C R5, R4, R5, RZ · `f063d9a99bcc64b0` | rc=0 · 0040: F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C R5, R4, R5, RZ · `0140df42d34e97cf` | rc=0 · 0040: F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C R5, R4, R5, RZ · `cbd63731115af3e3` |
| <a id="v-508b120bb998"></a>`cvt.rp.satfinite.ue8m0x2.f32 h0, r1, r2;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt) | rc=255 · Instruction 'cvt with .ue8m0x2' not supported on .target 'sm_103' · `8b8055079e2c5491` | rc=0 · 0040: F2FP.SATFINITE.E8.F32.PACK_AB_MERGE_C.RP R5, R4, R5, RZ · `09315c312fa0e11c` | rc=0 · 0040: F2FP.SATFINITE.E8.F32.PACK_AB_MERGE_C.RP R5, R4, R5, RZ · `77dd85e1bdba1031` |
| <a id="v-18ccf20113c1"></a>`cvt.rs.bf16x2.f32 r0, r1,r2,r3;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt) | rc=255 · Feature '.rs' not supported on .target 'sm_103' · `bd0ef920c8599c58` | rc=255 · Feature '.rs' not supported on .target 'sm_103f' · `f8586bff0129da85` | rc=0 · 0050: F2FP.BF16.F32.PACK_AB.RS R4, R4, R5, UR6 · `c46866640ac7641b` |
| <a id="v-7fd1f67953f8"></a>`redux.sync.max.abs.f32 r0,r1,0xffffffff;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-redux-sync) | rc=255 · Instruction 'redux.f32' not supported on .target 'sm_103' · `e26d0e70f632e927` | rc=0 · 0040: CREDUX.MAXABS.F32 UR6, R0 · `65b580deb678a2dd` | rc=0 · 0040: CREDUX.MAXABS.F32 UR6, R0 · `d8edf5228f125925` |

## cvt quant 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e0ae6a9c98e5"></a>FP32 窄化的 F2FP 通过格式、打包和舍入位区分变体 | SASS 静态检查；cuobjdump-SASS | `get f:cvt_quant/M001` |
| <a id="v-9823225c8b88"></a>BF16 到 FP32 由 SHF 左移 16 位完成 | SASS 静态检查；cuobjdump-SASS | `get f:cvt_quant/M002` |
| <a id="v-68eced06ff8e"></a>整数压缩用 I2IP；FP4 字节拼装另用 LOP3/PRMT | SASS 静态检查；cuobjdump-SASS | `get f:cvt_quant/M003` |
| <a id="v-2fcce7b58ea7"></a>从 FP32 到列出的 FP8/FP6/FP4/指数格式须 satfinite，BF16/F16 可省 | 编译可接受性；ptxas-legality | `get f:cvt_quant/M004` |
| <a id="v-4447cd038bdc"></a>作者列举各打包目标寄存器宽度，含 E2M1x2 使用 b8、FP6x2 使用 b16；BF16x2/F16x2 的 b16 记述需按 PTX 复核 | 编译可接受性；ptxas/probe | `get f:cvt_quant/M005` |
| <a id="v-b0e66957d0e0"></a>随机舍入支持带随机位的 packed x2/x4 形式，标量 BF16 形式被拒 | SASS 静态检查、编译可接受性；ptxas/SASS | `get f:cvt_quant/M006` |
| <a id="v-1dbd17e71d9d"></a>cvt.pack.sat 可将两个 s32 压成 s8/u8/s4/u4 并与第三个寄存器合并 | SASS 静态检查；SASS | `get f:cvt_quant/M007` |
| <a id="v-570265a28c4f"></a>所试 E4M3x2、BF16x2 形式可把 ReLU 融入转换 | 编译可接受性；ptxas | `get f:cvt_quant/M008` |
| <a id="v-323dab14cc36"></a>sm_103a 的 max.abs.f32 用一条 CREDUX，fabs 位串再 u32 reduction 也对齐参考 | SASS 静态检查、随机输入/种子、逐元素/位对照；random bit-exact + SASS · [one warp] | `get f:cvt_quant/M015` |
| <a id="v-943ebcbe58e4"></a>ue8m0 只通过 RZ/RP，RN 在所测汇编器被拒 | 编译可接受性；ptxas-legality | `get f:cvt_quant/M018` |
| <a id="v-ea12b00486e2"></a>量化尾声从 TMEM 提取累加器，经单 F2FP 后写出 | SASS 静态检查；analysis + SASS | `get f:cvt_quant/M030` |
| <a id="v-f88c03748549"></a>MERGE_C 把结果装入目标字节位；FP4 每字节含两元素 | SASS 静态检查；SASS/analysis | `get f:cvt_quant/M036` |
| <a id="v-52cfeee8300f"></a>13.0/13.2 的 17 条转换 SASS 相同；12.9 需 PTX≥8.8，在 FP4 解包的字节选择上有差异 | SASS 静态检查；cuobjdump-SASS cross-version | `get f:cvt_quant/M037` |

## cvt quant 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-4357f132f952"></a>最近偶舍入 BF16 在百万随机样本对齐标量与向量，回扩 FP32 无损 | 随机输入/种子、host/CPU 参考、逐元素/位对照；random bit-exact vs host · [N=2] | `get f:cvt_quant/M009` |
| <a id="v-6f869f18e5b2"></a>四种 BF16 舍入各对 CPU 无失配；不同舍入在 1048447/1048576 输入上出现分歧 | 随机输入/种子、逐元素/位对照、负对照；random bit-exact + neg-control · [N=2] | `get f:cvt_quant/M010` |
| <a id="v-f63aac959c32"></a>E4M3/E5M2 最大有限值分别 448/57344，最小次正规分别 2^-9/2^-16，饱和最近舍入通过随机对照 | 随机输入/种子、逐元素/位对照；random bit-exact · [N=2] | `get f:cvt_quant/M011` |
| <a id="v-3033deebfe1d"></a>有限输入溢出时 satfinite 输出有限端点 | 随机输入/种子、逐元素/位对照；random bit-exact | `get f:cvt_quant/M012` |
| <a id="v-a21f405f1b28"></a>两种 FP6 的 x2 窄化都通过百万次对照，每字节取低六位，所有码有限 | 随机输入/种子、逐元素/位对照；random bit-exact · [N=2] | `get f:cvt_quant/M013` |
| <a id="v-356a3687d9f8"></a>FP4 E2M1 的幅值为 0、0.5、1、1.5、2、3、4、6，每字节低 nibble 对应第一输入 | 随机输入/种子、逐元素/位对照；random bit-exact · [N=2] | `get f:cvt_quant/M014` |
| <a id="v-549cde962335"></a>近似倒数最大相对误差 1.19e-7，可用于乘倒数路径 | 随机输入/种子、host/CPU 参考；random vs host | `get f:cvt_quant/M016` |
| <a id="v-a61d48d2282f"></a>ue8m0 值为 2^(code-127)，RP/RZ 对参考一致，91.6 万样本结果有别，饱和上限 2^127 | 随机输入/种子、逐元素/位对照、负对照；random bit-exact + neg-control · [N=2] | `get f:cvt_quant/M017` |
| <a id="v-7f94da16708b"></a>MXF4 配 block32、ue8m0、scale_vec 2X 的 SNR 约 18.77 dB | 方法类别见本行报告方法/试验名；roundtrip-SNR | `get f:cvt_quant/M019` |
| <a id="v-336dbac95403"></a>NVFP4 配 block16、ue4m3、张量级 FP32 scale 的 SNR 约 20.44 dB | 方法类别见本行报告方法/试验名；roundtrip-SNR | `get f:cvt_quant/M020` |
| <a id="v-a1bd3b4eb05d"></a>固定 E8M0，块长 8/16/32/64/128/256 的 SNR 依次 18.99/18.63/18.13/17.35/15.23/13.10 dB | 参数扫量；roundtrip-SNR sweep | `get f:cvt_quant/M021` |
| <a id="v-dc79c81fc4fd"></a>三种种子的块幅值负对照中，正确逐块、单 scale、打乱布局约 18.7、12.0、0.56 dB | 负对照；neg-control | `get f:cvt_quant/M022` |
| <a id="v-22e4214f0d9a"></a>随机舍入往上取整概率随剩余小数比例变化，2^20 样本均值误差约 1e-6 | 方法类别见本行报告方法/试验名；statistical (sr_stats) · [K=2] | `get f:cvt_quant/M023` |
| <a id="v-5217170e640a"></a>反复累加小于半 ULP 的增量时最近舍入停滞，随机舍入保留统计期望 | 方法类别见本行报告方法/试验名；statistical | `get f:cvt_quant/M024` |
| <a id="v-67bbedc1bba7"></a>含随机位生成的 SR 比 RN 向量路径慢约 20%，转换本身各用单条 F2FP | 方法类别见本行报告方法/试验名；microbench | `get f:cvt_quant/M025` |
| <a id="v-b29df39dd869"></a>各形态整卡 GElem/s 为 E4M3 pack4 15575、s8 pack 13499、BF16x2 11838、E4M3x2 10982、随机 BF16x2 9447、E2M1x2 7366、BF16 4601 | 方法类别见本行报告方法/试验名；microbench (anti-DCE sink) | `get f:cvt_quant/M027` |
| <a id="v-1fa15f988fe6"></a>转换探针 NCU 计算利用约 88%，DRAM 近零 | NCU 计数器；ncu-SOL | `get f:cvt_quant/M028` |
| <a id="v-d936324bd665"></a>MoE 中间量化对 FP32 参照的相对误差 BF16 0.17%、逐行 FP8 2.6%、block16 FP4 9.5% | 随机输入/种子；random weights/activations vs fp32 | `get f:cvt_quant/M029` |
| <a id="v-e560b9a555b3"></a>K512 的融合样例中量化计算占比低于 0.2% | NCU 计数器、分析/估计；estimate + ncu microbench · [K=512] | `get f:cvt_quant/M031` |
| <a id="v-177596f74b69"></a>逐行 E4M3 在按 amax 缩放时 SNR 31.53 dB，过大 1e4 倍降至 0，过小 1e-4 倍为 22.74 dB | 参数扫量；SNR sweep (precision_modes) | `get f:cvt_quant/M032` |
| <a id="v-87ea1a3ca14f"></a>正态逐行缩放的 E4M3/E5M2 SNR 分别约 31.6/25.7 dB | 方法类别见本行报告方法/试验名；roundtrip-SNR | `get f:cvt_quant/M033` |
| <a id="v-502f0df0f0ff"></a>BF16 与 F32 指数宽相同；源称有限 F32 不溢出，接近最大值的舍入边界须另核 | 方法类别见本行报告方法/试验名；analysis/probe | `get f:cvt_quant/M034` |
| <a id="v-09f5414c031d"></a>FP8/FP4 从 FP32 的形态有强制饱和，次正规数可保留 | 方法类别见本行报告方法/试验名；probe | `get f:cvt_quant/M035` |
| <a id="v-171375ce4330"></a>f8f6f4、mxf8f6f4 用 K32，后者带 block32；mxf4 和 mxf4nvf4 用 K64，分别配 block32/16 | 方法类别见本行报告方法/试验名；cvt output + cite (tcgen05 MMA experiments) | `get f:cvt_quant/M038` |
| <a id="v-758d321eba5e"></a>scale 位于 TMEM，SF 标识来自地址高位，idesc bit23 选 UE8M0/UE4M3；每行四个 K 块占一字 | 方法类别见本行报告方法/试验名；cite (tcgen05 MMA experiments) | `get f:cvt_quant/M039` |

## cvt quant 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-30579e74fa28"></a>BF16x2 的元素吞吐约为标量的 2.57 倍 | 方法类别见本行报告方法/试验名；microbench | `get f:cvt_quant/M026` |
| <a id="v-2ff6d33f9b00"></a>按 TC 上限估 FP8、FP4 可达 BF16 的约 2/4 倍；被引 FP8 记录为 64 cyc/mma | 分析/估计；estimate + cite (tcgen05 MMA experiments) · 估算/外推 | `get f:cvt_quant/M040` |

## cvt.f32.bf16 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-535a78e73e76"></a>`cvt.f32.bf16` | 本地为 SHF.L.U32 左移；外援 SHF.L.W.U32.HI 的寄存器依赖有不同后缀/输入，不能给这个转换赋时。 | `mechtree.w3.instruction.service.SHF.result_latency` · `get i:cvt.f32.bf16/merged` |

## cvt.rn.bf16.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-74eb600044cf"></a>`cvt.rn.bf16.f32` | 本地 0x40 与作者实测同 F2FP.BF16.F32.PACK_AB；作者两卡 4/4 cycles，单 warp U 依赖 slope；另有四 warp/SMSP 独立链 interval。可写这个机器指令/窗口，缺 H2 的原时长。 | `mechtree.w3.instruction.service.F2FP.result_latency；原字段复核` · `get i:cvt.rn.bf16.f32/merged` |

## cvt.rn.satfinite.e2m1x2.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-18b41ebad42c"></a>`cvt.rn.satfinite.e2m1x2.f32` | 实测 BF16.PACK_AB；本地 E2M1 双输入、satfinite、MERGE_C 还附带结果整理，须另测。 | `mechtree.w3.instruction.service.F2FP.result_latency` · `get i:cvt.rn.satfinite.e2m1x2.f32/merged` |

## cvt.rn.satfinite.e4m3x2.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-694d49231c68"></a>`cvt.rn.satfinite.e4m3x2.f32` | 该外援是 BF16，不能为 E4M3.PACK_AB_MERGE_C 的饱和转换测时。 | `mechtree.w3.instruction.service.F2FP.result_latency` · `get i:cvt.rn.satfinite.e4m3x2.f32/merged` |

## cvt.rp.satfinite.ue8m0x2.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-885a4afbc9c9"></a>`cvt.rp.satfinite.ue8m0x2.f32` | 原测试为 UE8M0 的 .RP；作者 BF16 测时和 DSL 的 scale 选择各回答不同问题。 | `mechtree.w3.instruction.service.F2FP.result_latency；原字段复核` · `get i:cvt.rp.satfinite.ue8m0x2.f32/merged` |

## cvt.rs.bf16x2.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-3365345b321e"></a>`cvt.rs.bf16x2.f32` | 该变体需随机位/双输入和 .RS；BF16 的定型依赖链无相同舍入/熵参数。 | `mechtree.w3.instruction.service.F2FP.result_latency` · `get i:cvt.rs.bf16x2.f32/merged` |

## redux.sync.max.abs.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-0049e6d5b5e0"></a>`redux.sync.max.abs.f32` | CREDUX.MAXABS.F32 对照另一助记符 CREDUX.MAX.F32。H1 吞吐及 H2 单链 31 cyc 留给无 abs 原变体。 | `原字段复核；原字段复核` · `get i:redux.sync.max.abs.f32/merged` |
