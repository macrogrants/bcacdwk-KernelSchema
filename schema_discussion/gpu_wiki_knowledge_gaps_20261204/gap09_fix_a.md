# R09 作者修复与原件回验

两位读者的 R08 冷读初答在写入前已封存。下列校正保留原 E 号和原有显式锚；给读者的是另一份无答案的复测题。E40019 的发射活跃周期归一指标交该页作者 R08B 依读者和采集器原件裁定。[复测题](gap09_fix_a_reader_questions.tsv)

| 发现 | 修后落点与核对结果 |
| --- | --- |
| 两条 FP4 指令的模型表掉进 HGX INT8 厂规小节，模型来源与输入不清。 | E10001 以独立题头说明 B300 微测库的 peak_tflops、148 SM、1.902 GHz、每 MAC 两 FLOP、kind/K/源位置；给 9,164×64.4/72≈8,196.7 与另一个 K32 的 4,582 TFLOP/s。Moral 的全名和实测角色也已注明。E20049 的默认/sm_103 同值精度键合写，并注明原“实测”标签和调用方的上界用途。两个模型锚双向互通。[卡档](../../gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md#fp4-operand-peak) · [模型](../../gpu_wiki/microbench/nvidia/b300/tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#ss-ts-peak) |
| E80007 的“F8−”可能被误判成 dtype。 | 回读正式 M063 的 measured_via 与针对 M64 的单行 claim。E80007 用行标记、所读的 D 与实际低半有效/高半零叙述；E20006 只在明确标为方法名的位置保留原拼法，并写明该行未给输入 dtype。[规范与探针](../../gpu_wiki/programming/ptx/E80007-tensor-memory-allocation-and-completion.md#layout-f) · [原方法窗口](../../gpu_wiki/microbench/nvidia/b300/tensor/E20006-tensor-memory-load-store-and-wait.md#tcgen05-ld-operands-and-participants) |
| H800 SXM 三份给出原数的结果表在 R06 未签出。 | 同一父锁 benchmark 有 16 个路径、3 个结果 README。两份 GEMM 每表各 7 个 K，M=N=8192。按各表头 s 计算小 1,000 倍，按 ms 重算的 14 项取整全部吻合。另 6 行 chunk-scan 固定输入形状按 seq_len 扫，最短点用表列 0.169 ms 算得 127.070，原报 126.477 TFLOP/s。三份均只标 H800 SXM、driver 560.35.05，运行提交各异且不在当前对象库。对照图解码后像素标题 NVIDIA H800，横轴 CC0…CC5；README 图注和替代文本写 H100，不能拼作各 seq_len 的同卡同次基线。没有新增 TileLang 编程教程或照搬原代码、原图。[GEMM 14 项](../../gpu_wiki/microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm) · [chunk-scan 6 项](../../gpu_wiki/hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md#h800-sxm-chunk-scan) |
| MI355X 已有 LDS 行 XOR，缺同一架构的实际服务相。 | 从 ebce3d75 固定正文重取四个 16-lane 相，验证覆盖 wave64、两读各触四个 bank 的同相/异相反例。另收同篇 MI355X/gfx950、ROCm 7.1.0 的 13 个 FP8 GEMM 平均值；4096³ 的 direct Global→LDS 与加 LDS swizzle 为 0.271/0.276 ms。这里是整核计时，对设备实际冲突计数未作推断。[四相映射](../../gpu_wiki/microbench/amd/mi355x/E21504-lds-swizzle-and-attention-dispatch.md#ds-read-b128-phases) · [同源时窗](../../gpu_wiki/microbench/amd/mi355x/E21504-lds-swizzle-and-attention-dispatch.md#fp8-gemm-stages) |
| 型号索引原来没有 H20-3e 这一种实测名称。 | 独立列出 H20-3e 的 CUDA 12.8 KDA decode 到 R08B 所写的 FLA 及两种 cuLA 包装计时，H20、H20Z 图例、另一份 GB200 环境保留各自身份。[NVIDIA 型号索引](../../gpu_wiki/hardware/nvidia/README.md#by-measured-device) · [KDA 的三个布局与基线测窗](../../gpu_wiki/programming/cuda-cpp/E50010-attention-timing-windows.md#kda-decode-fla-layouts) |

R06 分片旧账第 598 行将 reference-projects/tilelang::benchmark 记入 346 个“原生用途已筛，未签额外问题”的分片。此次在其中找到三个独立测量窗口，是该筛查的一条具体漏项。R08 的 E21701 来源计数反映的是修前冻结版；新补的 H800 FP16/FP8 两张结果表及对应计量程序须计入修后该 E 的来源，chunk-scan 落到既有硬件 E10009，CDNA4 归已存在的 E21504/E10020。未把剩余分片断言为逐句核清。[各固定文件、运行提交及来源使用边界](gap09_fix_a_sources.tsv)

[H800 按原时间和单位逐行重算](gap09_fix_a_measurements.tsv) · [MI355X 13 次均值与按显示 ms 复算](gap09_fix_a_mi355x.tsv) · [检查程序](gap09_fix_a_verify.py) · [修前/修后文件指纹](gap09_fix_a_files.tsv) · [检查结果](gap09_fix_a_checks.json)

修后 8 篇 E 与各级目录共 21 个文件，399 条经渲染的本地链接均可解析；21 个文件的指纹包括双方共用的索引。原 6 项 R04–R06 验收在新模型/卡型/代码锚均就位后重新运行，全部成功。没有改写两份冷读原答或执行新的 GPU 测试。[原验收逐项复跑](gap09_fix_a_regression.tsv)
