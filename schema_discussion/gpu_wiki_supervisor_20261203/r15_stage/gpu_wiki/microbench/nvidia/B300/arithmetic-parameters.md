# 算术、格式与操作数参数

按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。 [返回主题](instructions.md#quantity-issue-cost) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## fp32_throughput：已返回的原曲线能回答什么？ · 固定测量或模型曲线的逐点值

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-db27fc325a27"></a>`fp32_throughput.curve.items` | 0→5.6，1→25.0，2→22.2，3→99.8，4→85.2，5→105.0 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/fp32_throughput.curve.items[0]` · `q:arch/fp32_throughput.curve.items` + 表内方括号下标 |

## global_layout：已返回的原曲线能回答什么？ · 固定测量或模型曲线的逐点值

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-2764184074b1"></a>`global_layout.l2_working_set_cliff.curve` | 0→20.0，1→29.4，2→24.6，3→18.7，4→6.9 | 原单位 TB/s · unknown；须按原证据身份使用 | `get q:arch/global_layout.l2_working_set_cliff.curve[0]` · `q:arch/global_layout.l2_working_set_cliff.curve` + 表内方括号下标 |

## predication_divergence：已返回的原曲线能回答什么？ · 固定测量或模型曲线的逐点值

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-72fb3d586690"></a>`predication_divergence.FFMA` | 0→11.129，1→3.413，2→2.586，3→1.008，10→1.803，11→0.387 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/predication_divergence.FFMA[0]` · `q:arch/predication_divergence.FFMA` + 表内方括号下标 |
| <a id="v-30155ce4c406"></a>`predication_divergence.HFMA2` | 0→7.757，1→3.012，2→2.188，3→0.886，10→1.644，11→0.361 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/predication_divergence.HFMA2[0]` · `q:arch/predication_divergence.HFMA2` + 表内方括号下标 |
| <a id="v-433b1b9f6879"></a>`predication_divergence.IMAD` | 0→9.845，1→3.16，2→2.306，3→0.908，10→1.662，11→0.366 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/predication_divergence.IMAD[0]` · `q:arch/predication_divergence.IMAD` + 表内方括号下标 |
| <a id="v-4276cc64f1b8"></a>`predication_divergence.MUFU_RCP` | 0→3.764，1→3.764，2→1.414，3→0.602，10→1.129，11→0.27 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/predication_divergence.MUFU_RCP[0]` · `q:arch/predication_divergence.MUFU_RCP` + 表内方括号下标 |

## rates：已返回的原曲线能回答什么？ · 固定测量或模型曲线的逐点值

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-827bd4886e92"></a>`rates.bandwidth.l2.working_set_curve.curve.items` | 0→24.0，1→29.4，2→24.6，3→18.7，4→6.9 | 原单位 TB/s · unknown；须按原证据身份使用 | `get q:arch/rates.bandwidth.l2.working_set_curve.curve.items[0]` · `q:arch/rates.bandwidth.l2.working_set_curve.curve.items` + 表内方括号下标 |
| <a id="v-cf37dccd5524"></a>`rates.bandwidth.tmem.throughput_curve.curve.items` | 0→33.3，1→66.6，2→112.7，3→209.7 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/rates.bandwidth.tmem.throughput_curve.curve.items[0]` · `q:arch/rates.bandwidth.tmem.throughput_curve.curve.items` + 表内方括号下标 |

## collector_ws 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-58348205103c"></a>collector_ws.throughput_benefit | "none" measured | — | `get q:arch/collector_ws.throughput_benefit` |

## cvt_unit 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-1be0e211f381"></a>cvt_unit.per_instruction.CVT_BF16X2.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/cvt_unit.per_instruction.CVT_BF16X2.dep_latency_cyc` |
| <a id="v-ef287792f1bd"></a>cvt_unit.per_instruction.CVT_BF16X2.peak_op_per_cyc_sm | 62.934 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_BF16X2.peak_op_per_cyc_sm` |
| <a id="v-4cc5a32a51ab"></a>cvt_unit.per_instruction.CVT_BF16X2.single_warp_issue_cyc_per_warp_instr | 4.0011 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_BF16X2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-59ddf3c1e322"></a>cvt_unit.per_instruction.CVT_CTL_XOR.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/cvt_unit.per_instruction.CVT_CTL_XOR.dep_latency_cyc` |
| <a id="v-2808f20520b6"></a>cvt_unit.per_instruction.CVT_CTL_XOR.peak_op_per_cyc_sm | 126.493 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_CTL_XOR.peak_op_per_cyc_sm` |
| <a id="v-8a9645683770"></a>cvt_unit.per_instruction.CVT_CTL_XOR.single_warp_issue_cyc_per_warp_instr | 2.0011 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_CTL_XOR.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-3a0444578a75"></a>cvt_unit.per_instruction.CVT_E2M1X2.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/cvt_unit.per_instruction.CVT_E2M1X2.dep_latency_cyc` |
| <a id="v-4b02a65e170e"></a>cvt_unit.per_instruction.CVT_E2M1X2.peak_op_per_cyc_sm | 53.357 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_E2M1X2.peak_op_per_cyc_sm` |
| <a id="v-42cc6138fe4a"></a>cvt_unit.per_instruction.CVT_E2M1X2.single_warp_issue_cyc_per_warp_instr | 4.4207 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_E2M1X2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-2ae4f086da79"></a>cvt_unit.per_instruction.CVT_E4M3X2.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/cvt_unit.per_instruction.CVT_E4M3X2.dep_latency_cyc` |
| <a id="v-ac6cdfb7a455"></a>cvt_unit.per_instruction.CVT_E4M3X2.peak_op_per_cyc_sm | 53.357 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_E4M3X2.peak_op_per_cyc_sm` |
| <a id="v-d7dbdc393ab1"></a>cvt_unit.per_instruction.CVT_E4M3X2.single_warp_issue_cyc_per_warp_instr | 4.4207 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_E4M3X2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-ce529fcbf741"></a>cvt_unit.per_instruction.CVT_E5M2X2.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/cvt_unit.per_instruction.CVT_E5M2X2.dep_latency_cyc` |
| <a id="v-bd49824a47e6"></a>cvt_unit.per_instruction.CVT_E5M2X2.peak_op_per_cyc_sm | 53.357 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_E5M2X2.peak_op_per_cyc_sm` |
| <a id="v-1dcbd717cb1a"></a>cvt_unit.per_instruction.CVT_E5M2X2.single_warp_issue_cyc_per_warp_instr | 4.4207 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_E5M2X2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-efb2b1c1dc70"></a>cvt_unit.per_instruction.CVT_F16X2.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/cvt_unit.per_instruction.CVT_F16X2.dep_latency_cyc` |
| <a id="v-c326084f6ef9"></a>cvt_unit.per_instruction.CVT_F16X2.peak_op_per_cyc_sm | 59.781 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_F16X2.peak_op_per_cyc_sm` |
| <a id="v-a71af0a2a805"></a>cvt_unit.per_instruction.CVT_F16X2.single_warp_issue_cyc_per_warp_instr | 4.0011 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_F16X2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-a112b5201744"></a>cvt_unit.per_instruction.CVT_RT_BF16.dep_latency_cyc | 24.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_BF16.dep_latency_cyc` |
| <a id="v-df9d8e4b0ebf"></a>cvt_unit.per_instruction.CVT_RT_BF16.peak_op_per_cyc_sm | 31.99 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_BF16.peak_op_per_cyc_sm` |
| <a id="v-50430b98a3a5"></a>cvt_unit.per_instruction.CVT_RT_BF16.single_warp_issue_cyc_per_warp_instr | 12.5012 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_BF16.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-f453be81ebd1"></a>cvt_unit.per_instruction.CVT_RT_F16.dep_latency_cyc | 10.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_F16.dep_latency_cyc` |
| <a id="v-d56132fb7ac6"></a>cvt_unit.per_instruction.CVT_RT_F16.peak_op_per_cyc_sm | 113.722 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_F16.peak_op_per_cyc_sm` |
| <a id="v-5c6e788b9215"></a>cvt_unit.per_instruction.CVT_RT_F16.single_warp_issue_cyc_per_warp_instr | 2.0197 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_F16.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-895ba83788a2"></a>cvt_unit.per_instruction.CVT_RT_S32.dep_latency_cyc | 24.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_S32.dep_latency_cyc` |
| <a id="v-d1f3a5cf6887"></a>cvt_unit.per_instruction.CVT_RT_S32.peak_op_per_cyc_sm | 31.995 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_S32.peak_op_per_cyc_sm` |
| <a id="v-6d90c18c20e4"></a>cvt_unit.per_instruction.CVT_RT_S32.single_warp_issue_cyc_per_warp_instr | 12.5012 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/cvt_unit.per_instruction.CVT_RT_S32.single_warp_issue_cyc_per_warp_instr` |

## fp32_alu 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-6d50aff69fdc"></a>fp32_alu.per_instruction.FADD.dep_latency_cyc | 3.976 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FADD.dep_latency_cyc` |
| <a id="v-d23b9f97a3c4"></a>fp32_alu.per_instruction.FADD.pct_of_structural_limit | 84.1 measured &#124; pct_of_structural_limit | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FADD.pct_of_structural_limit` |
| <a id="v-a79b204842dc"></a>fp32_alu.per_instruction.FADD.peak_op_per_cyc_sm | 107.69 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FADD.peak_op_per_cyc_sm` |
| <a id="v-c3136a400a29"></a>fp32_alu.per_instruction.FADD.single_warp_issue_cyc_per_warp_instr | 0.9654 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/fp32_alu.per_instruction.FADD.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-929f724c692c"></a>fp32_alu.per_instruction.FFMA.dep_latency_cyc | 4.161 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FFMA.dep_latency_cyc` |
| <a id="v-3d6ba33b6c93"></a>fp32_alu.per_instruction.FFMA.pct_of_structural_limit | 88.9 measured &#124; pct_of_structural_limit | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FFMA.pct_of_structural_limit` |
| <a id="v-b3520ac250b5"></a>fp32_alu.per_instruction.FFMA.peak_op_per_cyc_sm | 113.774 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FFMA.peak_op_per_cyc_sm` |
| <a id="v-a5c85c9fa16d"></a>fp32_alu.per_instruction.FFMA.single_warp_issue_cyc_per_warp_instr | 1.0327 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/fp32_alu.per_instruction.FFMA.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-fa7ed4908d95"></a>fp32_alu.per_instruction.FMUL.dep_latency_cyc | 3.976 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FMUL.dep_latency_cyc` |
| <a id="v-a242a9108871"></a>fp32_alu.per_instruction.FMUL.pct_of_structural_limit | 84.1 measured &#124; pct_of_structural_limit | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FMUL.pct_of_structural_limit` |
| <a id="v-39c808ee0daa"></a>fp32_alu.per_instruction.FMUL.peak_op_per_cyc_sm | 107.69 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp32_alu.per_instruction.FMUL.peak_op_per_cyc_sm` |
| <a id="v-4db9cf1b8993"></a>fp32_alu.per_instruction.FMUL.single_warp_issue_cyc_per_warp_instr | 0.9654 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/fp32_alu.per_instruction.FMUL.single_warp_issue_cyc_per_warp_instr` |

## fp32_throughput 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-340fdb335487"></a>fp32_throughput | 115.4 FMA/cyc/SM measured | — | `get q:arch/fp32_throughput` |

## fp64_alu 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-33409e184b82"></a>fp64_alu.per_instruction.DADD.dep_latency_cyc | 64.015 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp64_alu.per_instruction.DADD.dep_latency_cyc` |
| <a id="v-f726bde15385"></a>fp64_alu.per_instruction.DADD.peak_op_per_cyc_sm | 1.684 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp64_alu.per_instruction.DADD.peak_op_per_cyc_sm` |
| <a id="v-e7e0b20281fa"></a>fp64_alu.per_instruction.DADD.single_warp_issue_cyc_per_warp_instr | 63.9892 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/fp64_alu.per_instruction.DADD.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-261bbb80868e"></a>fp64_alu.per_instruction.DFMA.dep_latency_cyc | 63.976 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp64_alu.per_instruction.DFMA.dep_latency_cyc` |
| <a id="v-67caf6814033"></a>fp64_alu.per_instruction.DFMA.peak_op_per_cyc_sm | 1.684 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp64_alu.per_instruction.DFMA.peak_op_per_cyc_sm` |
| <a id="v-fb133d66bbfa"></a>fp64_alu.per_instruction.DFMA.single_warp_issue_cyc_per_warp_instr | 64.3903 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/fp64_alu.per_instruction.DFMA.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-0354cc1a9f34"></a>fp64_alu.per_instruction.DMUL.dep_latency_cyc | 64.015 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp64_alu.per_instruction.DMUL.dep_latency_cyc` |
| <a id="v-8fe0192d87de"></a>fp64_alu.per_instruction.DMUL.peak_op_per_cyc_sm | 1.684 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/fp64_alu.per_instruction.DMUL.peak_op_per_cyc_sm` |
| <a id="v-ba229851260c"></a>fp64_alu.per_instruction.DMUL.single_warp_issue_cyc_per_warp_instr | 63.9892 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/fp64_alu.per_instruction.DMUL.single_warp_issue_cyc_per_warp_instr` |

## handshake 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-7d58350bf2a0"></a>handshake.cluster_bar.round_trip_cyc | 356.46 measured | `get q:arch/handshake.cluster_bar.round_trip_cyc` |
| <a id="v-b21d820d31da"></a>handshake.mbarrier.round_trip_cyc | 487 measured | `get q:arch/handshake.mbarrier.round_trip_cyc` |
| <a id="v-424dd0fa9d6d"></a>handshake.named_bar.round_trip_cyc | 38 measured | `get q:arch/handshake.named_bar.round_trip_cyc` |
| <a id="v-8915f5530740"></a>handshake.none.round_trip_cyc | 0 measured | `get q:arch/handshake.none.round_trip_cyc` |
| <a id="v-003426f3c446"></a>handshake.tcgen05_wait.round_trip_cyc | 2 measured | `get q:arch/handshake.tcgen05_wait.round_trip_cyc` |

## int_alu 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-58b29a99b534"></a>int_alu.per_instruction.FLO.dep_latency_cyc | 18.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.FLO.dep_latency_cyc` |
| <a id="v-f17c5b4becea"></a>int_alu.per_instruction.FLO.peak_op_per_cyc_sm | 16.0 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.FLO.peak_op_per_cyc_sm` |
| <a id="v-362f6299d347"></a>int_alu.per_instruction.FLO.single_warp_issue_cyc_per_warp_instr | 8.0011 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/int_alu.per_instruction.FLO.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-115e364f4c3e"></a>int_alu.per_instruction.IADD.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/int_alu.per_instruction.IADD.dep_latency_cyc` |
| <a id="v-ef6d2005a9a0"></a>int_alu.per_instruction.IADD.peak_op_per_cyc_sm | 107.701 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.IADD.peak_op_per_cyc_sm` |
| <a id="v-30d44e537cfd"></a>int_alu.per_instruction.IADD.single_warp_issue_cyc_per_warp_instr | 0.9511 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/int_alu.per_instruction.IADD.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-d8c43f052e2e"></a>int_alu.per_instruction.IMAD.dep_latency_cyc | 4.161 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.IMAD.dep_latency_cyc` |
| <a id="v-7a2ab3a85fe1"></a>int_alu.per_instruction.IMAD.peak_op_per_cyc_sm | 63.247 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.IMAD.peak_op_per_cyc_sm` |
| <a id="v-64aec9996237"></a>int_alu.per_instruction.IMAD.single_warp_issue_cyc_per_warp_instr | 2.0609 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/int_alu.per_instruction.IMAD.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-8962ddcbd93d"></a>int_alu.per_instruction.LOP3.dep_latency_cyc | 4.161 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.LOP3.dep_latency_cyc` |
| <a id="v-dd1756612ccc"></a>int_alu.per_instruction.LOP3.peak_op_per_cyc_sm | 63.965 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.LOP3.peak_op_per_cyc_sm` |
| <a id="v-13fa1a949727"></a>int_alu.per_instruction.LOP3.single_warp_issue_cyc_per_warp_instr | 2.0609 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/int_alu.per_instruction.LOP3.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-ac2d4b6c1672"></a>int_alu.per_instruction.POPC.dep_latency_cyc | 18.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.POPC.dep_latency_cyc` |
| <a id="v-124d7b141875"></a>int_alu.per_instruction.POPC.peak_op_per_cyc_sm | 16.0 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.POPC.peak_op_per_cyc_sm` |
| <a id="v-0261e5368377"></a>int_alu.per_instruction.POPC.single_warp_issue_cyc_per_warp_instr | 7.9793 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/int_alu.per_instruction.POPC.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-680ce35731c8"></a>int_alu.per_instruction.PRMT.dep_latency_cyc | 4.074 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.PRMT.dep_latency_cyc` |
| <a id="v-d74807c8c6a0"></a>int_alu.per_instruction.PRMT.peak_op_per_cyc_sm | 55.704 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.PRMT.peak_op_per_cyc_sm` |
| <a id="v-8b1ae2f0e0a8"></a>int_alu.per_instruction.PRMT.single_warp_issue_cyc_per_warp_instr | 2.049 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/int_alu.per_instruction.PRMT.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-e4e0e7485686"></a>int_alu.per_instruction.SHF.dep_latency_cyc | 4.161 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.SHF.dep_latency_cyc` |
| <a id="v-4a3122eb774c"></a>int_alu.per_instruction.SHF.peak_op_per_cyc_sm | 63.246 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/int_alu.per_instruction.SHF.peak_op_per_cyc_sm` |
| <a id="v-4ba6979e6ae9"></a>int_alu.per_instruction.SHF.single_warp_issue_cyc_per_warp_instr | 2.0609 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/int_alu.per_instruction.SHF.single_warp_issue_cyc_per_warp_instr` |

## issuer_poll_cost 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-db4096b5efac"></a>issuer_poll_cost.cyc_per_poll | 143 cyc measured | — | `get q:arch/issuer_poll_cost.cyc_per_poll` |

## lane_rate 的参数与测量口径 · 参数选择

原条件与窗口：按 SASS 或操作数精度从原探针投影 lane/元素率，用原单位判断粒度。

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-f26c202a991d"></a>lane_rate.cvt.per_opcode[0].speedup_vs_scalar | 2.57 measured &#124; 按 opcode 的来源速率、倍率或时延 | `get q:arch/lane_rate.cvt.per_opcode[0].speedup_vs_scalar` |
| <a id="v-6089fd783a9f"></a>lane_rate.fp32.aggregate | 87 op/cyc/SM measured &#124; aggregate | `get q:arch/lane_rate.fp32.aggregate` |
| <a id="v-247e226cd0e4"></a>lane_rate.fp32.per_opcode[0].rate | 128 fp32-elem/cyc/SM measured &#124; 按 opcode 的来源速率、倍率或时延 | `get q:arch/lane_rate.fp32.per_opcode[0].rate` |
| <a id="v-02b9868d2190"></a>lane_rate.fp32.per_opcode[1].rate | 128 fp16-elem/cyc/SM measured &#124; 按 opcode 的来源速率、倍率或时延 | `get q:arch/lane_rate.fp32.per_opcode[1].rate` |
| <a id="v-ae5e3496857c"></a>lane_rate.fp32.per_opcode[2].rate | 128 bf16-elem/cyc/SM measured &#124; 按 opcode 的来源速率、倍率或时延 | `get q:arch/lane_rate.fp32.per_opcode[2].rate` |
| <a id="v-ccb2b71f17f8"></a>lane_rate.fp64.aggregate | 1.68 op/cyc/SM measured &#124; aggregate | `get q:arch/lane_rate.fp64.aggregate` |
| <a id="v-e73339951abb"></a>lane_rate.int.aggregate | 63 op/cyc/SM measured &#124; aggregate | `get q:arch/lane_rate.int.aggregate` |
| <a id="v-a05b901d4be4"></a>lane_rate.int.per_opcode[0].latency_cyc | 4.44 measured &#124; 按 opcode 的来源速率、倍率或时延 | `get q:arch/lane_rate.int.per_opcode[0].latency_cyc` |
| <a id="v-c100d3ffdc42"></a>lane_rate.int.per_opcode[1].latency_cyc | 13 measured &#124; 按 opcode 的来源速率、倍率或时延 | `get q:arch/lane_rate.int.per_opcode[1].latency_cyc` |
| <a id="v-90f31495d43c"></a>lane_rate.lsu.aggregate | 45 req/cyc/SM measured &#124; aggregate | `get q:arch/lane_rate.lsu.aggregate` |
| <a id="v-ddfef67bd9fb"></a>lane_rate.sfu.aggregate | 16 op/cyc/SM measured &#124; aggregate | `get q:arch/lane_rate.sfu.aggregate` |
| <a id="v-952393358f1e"></a>lane_rate.sfu.per_opcode[0].rate | 32 thread-op/cyc/SM measured &#124; 按 opcode 的来源速率、倍率或时延 | `get q:arch/lane_rate.sfu.per_opcode[0].rate` |
| <a id="v-946a19da5d3f"></a>lane_rate.sfu.per_opcode[1].rate | 16 thread-op/cyc/SM measured &#124; 按 opcode 的来源速率、倍率或时延 | `get q:arch/lane_rate.sfu.per_opcode[1].rate` |

## lsu_ref 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-53d56184d972"></a>lsu_ref.per_instruction.LD_GLOBAL_V4.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/lsu_ref.per_instruction.LD_GLOBAL_V4.dep_latency_cyc` |
| <a id="v-587583757eec"></a>lsu_ref.per_instruction.LD_GLOBAL_V4.peak_op_per_cyc_sm | 7.987 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/lsu_ref.per_instruction.LD_GLOBAL_V4.peak_op_per_cyc_sm` |
| <a id="v-6662a7e29913"></a>lsu_ref.per_instruction.LD_GLOBAL_V4.single_warp_issue_cyc_per_warp_instr | 14.7555 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/lsu_ref.per_instruction.LD_GLOBAL_V4.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-ce21637fa98a"></a>lsu_ref.per_instruction.LD_SHARED_V4.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/lsu_ref.per_instruction.LD_SHARED_V4.dep_latency_cyc` |
| <a id="v-54cfa1d902fd"></a>lsu_ref.per_instruction.LD_SHARED_V4.peak_op_per_cyc_sm | 8.0 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/lsu_ref.per_instruction.LD_SHARED_V4.peak_op_per_cyc_sm` |
| <a id="v-0c3c17d864bd"></a>lsu_ref.per_instruction.LD_SHARED_V4.single_warp_issue_cyc_per_warp_instr | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/lsu_ref.per_instruction.LD_SHARED_V4.single_warp_issue_cyc_per_warp_instr` |

## mma_accumulate_vs_overwrite 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-24b95c254204"></a>mma_accumulate_vs_overwrite.cost_difference | 0.0 cyc measured | — | `get q:arch/mma_accumulate_vs_overwrite.cost_difference` |

## mma_operand_supply 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-8507989c5611"></a>mma_operand_supply.pipe_limit_is_tensor_core_not_smem_fetch | true measured &#124; pipe_limit_is_tensor_core_not_smem_fetch | 单发起者每组四 MMA 后 commit 一次但不等，改变 A 源或 B 收集器，检验 SMEM 供给是否约束节奏。 | `get q:arch/mma_operand_supply.pipe_limit_is_tensor_core_not_smem_fetch` |

## packed_16b 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-d52cac2036f3"></a>packed_16b.per_instruction.BFADD2.dep_latency_cyc | 3.976 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.BFADD2.dep_latency_cyc` |
| <a id="v-d64ce6c46069"></a>packed_16b.per_instruction.BFADD2.pct_of_structural_limit | 49.4 measured &#124; pct_of_structural_limit | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.BFADD2.pct_of_structural_limit` |
| <a id="v-01c845068756"></a>packed_16b.per_instruction.BFADD2.peak_op_per_cyc_sm | 63.246 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.BFADD2.peak_op_per_cyc_sm` |
| <a id="v-be3911da1dda"></a>packed_16b.per_instruction.BFADD2.single_warp_issue_cyc_per_warp_instr | 2.0011 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/packed_16b.per_instruction.BFADD2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-ed59f7a62eb7"></a>packed_16b.per_instruction.BFFMA2.dep_latency_cyc | 4.124 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.BFFMA2.dep_latency_cyc` |
| <a id="v-571ce0ff30e8"></a>packed_16b.per_instruction.BFFMA2.pct_of_structural_limit | 43.5 measured &#124; pct_of_structural_limit | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.BFFMA2.pct_of_structural_limit` |
| <a id="v-9f7b1390dc0b"></a>packed_16b.per_instruction.BFFMA2.peak_op_per_cyc_sm | 55.704 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.BFFMA2.peak_op_per_cyc_sm` |
| <a id="v-84936a40e483"></a>packed_16b.per_instruction.BFFMA2.single_warp_issue_cyc_per_warp_instr | 2.0512 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/packed_16b.per_instruction.BFFMA2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-bff9b31e3b6e"></a>packed_16b.per_instruction.HADD2.dep_latency_cyc | 3.976 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HADD2.dep_latency_cyc` |
| <a id="v-55909ad26663"></a>packed_16b.per_instruction.HADD2.pct_of_structural_limit | 49.4 measured &#124; pct_of_structural_limit | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HADD2.pct_of_structural_limit` |
| <a id="v-011c5e5685f3"></a>packed_16b.per_instruction.HADD2.peak_op_per_cyc_sm | 63.246 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HADD2.peak_op_per_cyc_sm` |
| <a id="v-e5f35c2d55c5"></a>packed_16b.per_instruction.HADD2.single_warp_issue_cyc_per_warp_instr | 2.0011 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/packed_16b.per_instruction.HADD2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-f12f3e2ca6a9"></a>packed_16b.per_instruction.HFMA2.dep_latency_cyc | 4.124 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HFMA2.dep_latency_cyc` |
| <a id="v-263c2236c48e"></a>packed_16b.per_instruction.HFMA2.pct_of_structural_limit | 50.0 measured &#124; pct_of_structural_limit | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HFMA2.pct_of_structural_limit` |
| <a id="v-aa42f762346f"></a>packed_16b.per_instruction.HFMA2.peak_op_per_cyc_sm | 63.994 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HFMA2.peak_op_per_cyc_sm` |
| <a id="v-3e91a0817b50"></a>packed_16b.per_instruction.HFMA2.single_warp_issue_cyc_per_warp_instr | 2.051 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/packed_16b.per_instruction.HFMA2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-2da31012756f"></a>packed_16b.per_instruction.HMUL2.dep_latency_cyc | 3.976 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HMUL2.dep_latency_cyc` |
| <a id="v-b76104be78cf"></a>packed_16b.per_instruction.HMUL2.pct_of_structural_limit | 50.0 measured &#124; pct_of_structural_limit | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HMUL2.pct_of_structural_limit` |
| <a id="v-10104c6dfaf6"></a>packed_16b.per_instruction.HMUL2.peak_op_per_cyc_sm | 63.997 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/packed_16b.per_instruction.HMUL2.peak_op_per_cyc_sm` |
| <a id="v-0b9eab2c2c7d"></a>packed_16b.per_instruction.HMUL2.single_warp_issue_cyc_per_warp_instr | 2.0011 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/packed_16b.per_instruction.HMUL2.single_warp_issue_cyc_per_warp_instr` |

## rates 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-50140a0d4ac8"></a>rates.bandwidth.l2.peak_at_16mb | 29.4 TB/s measured | — | `get q:arch/rates.bandwidth.l2.peak_at_16mb` |
| <a id="v-3734e9fbca13"></a>rates.bandwidth.smem2tmem | 18.5 TB/s measured | dimensions=[128x256] | `get q:arch/rates.bandwidth.smem2tmem` |
| <a id="v-6d5cf532273e"></a>rates.bandwidth.smem_read | 128.0 B/cyc/SM measured | workload=[warp 独占区段, warp ×] | `get q:arch/rates.bandwidth.smem_read` |
| <a id="v-27e7143cf0cc"></a>rates.bandwidth.smem_write | 111.0 B/cyc/SM measured | workload=[warp 聚合] | `get q:arch/rates.bandwidth.smem_write` |
| <a id="v-7c9dde32ce8e"></a>rates.bandwidth.tmem.latency_cyc | 145 cyc measured | workload=[ILP 扫描] | `get q:arch/rates.bandwidth.tmem.latency_cyc` |
| <a id="v-28875a0618e3"></a>rates.bandwidth.tmem.read_write_symmetric | True measured | — | `get q:arch/rates.bandwidth.tmem.read_write_symmetric` |
| <a id="v-2111e1577c2f"></a>rates.bandwidth.tmem.regime | latency_bound measured | — | `get q:arch/rates.bandwidth.tmem.regime` |
| <a id="v-8b8d4f701d82"></a>rates.compute.fp32.ilp_sensitive | True measured | — | `get q:arch/rates.compute.fp32.ilp_sensitive` |
| <a id="v-a5727c660004"></a>rates.compute.fp32.peak_fma_per_cyc_sm | 115.4 FMA/cyc/SM measured | workload=[warp ×] | `get q:arch/rates.compute.fp32.peak_fma_per_cyc_sm` |
| <a id="v-c5565221d5b0"></a>rates.compute.fp32.sustained_fma_per_cyc_sm | 87.0 FMA/cyc/SM reference-derived | — | `get q:arch/rates.compute.fp32.sustained_fma_per_cyc_sm` |
| <a id="v-2f581fd66f8e"></a>rates.compute.mma_sync_f16.peak_mac_per_cyc_sm | 1015.6 MAC/cyc/SM measured | workload=[warp 即饱和] | `get q:arch/rates.compute.mma_sync_f16.peak_mac_per_cyc_sm` |
| <a id="v-abd554b2ac12"></a>rates.datasheet_reference.items.fp4_real_ceiling | 9150.0 TFLOPS reference-derived | — | `get q:arch/rates.datasheet_reference.items.fp4_real_ceiling` |
| <a id="v-867d79050f77"></a>rates.datasheet_reference.items.hbm_tbps | 8.0 TB/s vendor-spec | — | `get q:arch/rates.datasheet_reference.items.hbm_tbps` |
| <a id="v-4bf4a680c6fb"></a>rates.datasheet_reference.items.l2_mb | 126 MB vendor-spec | — | `get q:arch/rates.datasheet_reference.items.l2_mb` |
| <a id="v-c27f16423e89"></a>rates.datasheet_reference.items.peak_tflops_bf16 | 3375.0 TFLOPS vendor-spec | — | `get q:arch/rates.datasheet_reference.items.peak_tflops_bf16` |
| <a id="v-b26f869483a6"></a>rates.datasheet_reference.items.peak_tflops_fp32 | 76.0 TFLOPS derived | — | `get q:arch/rates.datasheet_reference.items.peak_tflops_fp32` |
| <a id="v-99c28a3a3330"></a>rates.datasheet_reference.items.peak_tflops_fp4 | 13500.0 TFLOPS vendor-spec | — | `get q:arch/rates.datasheet_reference.items.peak_tflops_fp4` |
| <a id="v-a03f69f959c0"></a>rates.datasheet_reference.items.peak_tflops_fp8 | 6750.0 TFLOPS vendor-spec | — | `get q:arch/rates.datasheet_reference.items.peak_tflops_fp8` |
| <a id="v-4202e98a06c4"></a>rates.latency.mbarrier_cyc | 56 cyc reference-derived &#124; mbarrier_cyc | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.mbarrier_cyc` |
| <a id="v-12022245b90b"></a>rates.latency.sass_opclass_cyc.items.control | 4.0 unknown &#124; control | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.control` |
| <a id="v-c5c1ae911851"></a>rates.latency.sass_opclass_cyc.items.fp | 8.0 unknown &#124; fp | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.fp` |
| <a id="v-57d79dd25748"></a>rates.latency.sass_opclass_cyc.items.int | 6.0 unknown &#124; int | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.int` |
| <a id="v-cb978c9ce5c5"></a>rates.latency.sass_opclass_cyc.items.mem_global | 400.0 unknown &#124; mem_global | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.mem_global` |
| <a id="v-5f0c5f9f28d4"></a>rates.latency.sass_opclass_cyc.items.mem_shared | 30.0 unknown &#124; mem_shared | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.mem_shared` |
| <a id="v-7ff80a199ed0"></a>rates.latency.sass_opclass_cyc.items.mem_tmem | 80.0 unknown &#124; mem_tmem | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.mem_tmem` |
| <a id="v-b317800466de"></a>rates.latency.sass_opclass_cyc.items.misc | 6.0 unknown &#124; misc | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.misc` |
| <a id="v-8ffdb309aeb0"></a>rates.latency.sass_opclass_cyc.items.mufu | 40.0 unknown &#124; mufu | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.mufu` |
| <a id="v-2745648d5568"></a>rates.latency.sass_opclass_cyc.items.sync | 50.0 unknown &#124; sync | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.sync` |
| <a id="v-8374f00c51ec"></a>rates.latency.sass_opclass_cyc.items.tensor | 512.0 unknown &#124; tensor | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.sass_opclass_cyc.items.tensor` |
| <a id="v-9647cbe33084"></a>rates.latency.tma_full_cyc | 878 cyc measured &#124; tma_full_cyc | 接口列出的架构/类默认延迟，须看置信及来源；代码估计不升为硬件测量。 | `get q:arch/rates.latency.tma_full_cyc` |
| <a id="v-926963abd8b8"></a>rates.load_patterns.items.cp_async_bulk_tensor | 6673.6 GB/s unknown | — | `get q:arch/rates.load_patterns.items.cp_async_bulk_tensor` |
| <a id="v-beafc44dc110"></a>rates.load_patterns.items.cp_async_cg | 6181.9 GB/s unknown | — | `get q:arch/rates.load_patterns.items.cp_async_cg` |
| <a id="v-bbe2d3f1341b"></a>rates.load_patterns.items.ld_global_gather_random | 1069.8 GB/s unknown | — | `get q:arch/rates.load_patterns.items.ld_global_gather_random` |
| <a id="v-cd247198a77c"></a>rates.load_patterns.items.ld_global_v4_128b | 6154.5 GB/s unknown | — | `get q:arch/rates.load_patterns.items.ld_global_v4_128b` |
| <a id="v-1139ab9a1cc2"></a>rates.load_patterns.items.ld_global_v4_rowgather | 5687.2 GB/s unknown | — | `get q:arch/rates.load_patterns.items.ld_global_v4_rowgather` |
| <a id="v-625f99303138"></a>rates.load_patterns.items.ld_global_v8_256b | 6756.8 GB/s unknown | — | `get q:arch/rates.load_patterns.items.ld_global_v8_256b` |
| <a id="v-4fecb8902e1f"></a>rates.load_patterns.items.st_global_scalar | 2335.0 GB/s unknown | — | `get q:arch/rates.load_patterns.items.st_global_scalar` |
| <a id="v-75802b516095"></a>rates.load_patterns.items.st_global_vec | 6216.0 GB/s unknown | — | `get q:arch/rates.load_patterns.items.st_global_vec` |
| <a id="v-40f6b3a0185b"></a>rates.misc_rulings.cluster_barrier_cyc | 356.46 cyc measured | — | `get q:arch/rates.misc_rulings.cluster_barrier_cyc` |
| <a id="v-bbeea628d27b"></a>rates.misc_rulings.cp_async_st12_refuted | 6182.0 GB/s measured | — | `get q:arch/rates.misc_rulings.cp_async_st12_refuted` |
| <a id="v-3e90d74cc00e"></a>rates.misc_rulings.fence_proxy_async_cyc | 145 cyc measured | — | `get q:arch/rates.misc_rulings.fence_proxy_async_cyc` |

## sfu_mufu 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-7236e73866af"></a>sfu_mufu.per_instruction.MUFU_COS.dep_latency_cyc | 24.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_COS.dep_latency_cyc` |
| <a id="v-563b6dba3198"></a>sfu_mufu.per_instruction.MUFU_COS.peak_op_per_cyc_sm | 15.979 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_COS.peak_op_per_cyc_sm` |
| <a id="v-a880fba4bfe7"></a>sfu_mufu.per_instruction.MUFU_COS.single_warp_issue_cyc_per_warp_instr | 8.9794 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/sfu_mufu.per_instruction.MUFU_COS.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-79c9b12925fe"></a>sfu_mufu.per_instruction.MUFU_EX2.dep_latency_cyc | 14.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_EX2.dep_latency_cyc` |
| <a id="v-e02d639ae9a1"></a>sfu_mufu.per_instruction.MUFU_EX2.peak_op_per_cyc_sm | 31.992 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_EX2.peak_op_per_cyc_sm` |
| <a id="v-81231e5e30fa"></a>sfu_mufu.per_instruction.MUFU_EX2.single_warp_issue_cyc_per_warp_instr | 4.0012 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/sfu_mufu.per_instruction.MUFU_EX2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-391dc8df7b6f"></a>sfu_mufu.per_instruction.MUFU_LG2.dep_latency_cyc | 18.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_LG2.dep_latency_cyc` |
| <a id="v-623a0f096c5d"></a>sfu_mufu.per_instruction.MUFU_LG2.peak_op_per_cyc_sm | 16.0 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_LG2.peak_op_per_cyc_sm` |
| <a id="v-f25d52b73df8"></a>sfu_mufu.per_instruction.MUFU_LG2.single_warp_issue_cyc_per_warp_instr | 8.0012 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/sfu_mufu.per_instruction.MUFU_LG2.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-9a6949cab09d"></a>sfu_mufu.per_instruction.MUFU_RCP.dep_latency_cyc | null 无单标量；unknown &#124; 源投影没有单一数值 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 可构造的有效依赖未确认；检查编译器消链/CSE 及该项 measured_via。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RCP.dep_latency_cyc` |
| <a id="v-f250b8f596b5"></a>sfu_mufu.per_instruction.MUFU_RCP.peak_op_per_cyc_sm | 16.0 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RCP.peak_op_per_cyc_sm` |
| <a id="v-8c08d9cae967"></a>sfu_mufu.per_instruction.MUFU_RCP.single_warp_issue_cyc_per_warp_instr | 8.0012 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RCP.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-3fa61b723ec3"></a>sfu_mufu.per_instruction.MUFU_RCP_NOFTZ.dep_latency_cyc | 42.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RCP_NOFTZ.dep_latency_cyc` |
| <a id="v-c43be85e34cb"></a>sfu_mufu.per_instruction.MUFU_RCP_NOFTZ.peak_op_per_cyc_sm | 14.051 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RCP_NOFTZ.peak_op_per_cyc_sm` |
| <a id="v-c8babbd4fa11"></a>sfu_mufu.per_instruction.MUFU_RCP_NOFTZ.single_warp_issue_cyc_per_warp_instr | 8.5325 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RCP_NOFTZ.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-bf8666d9adf3"></a>sfu_mufu.per_instruction.MUFU_RSQ.dep_latency_cyc | 18.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RSQ.dep_latency_cyc` |
| <a id="v-631b00a3adbe"></a>sfu_mufu.per_instruction.MUFU_RSQ.peak_op_per_cyc_sm | 16.0 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RSQ.peak_op_per_cyc_sm` |
| <a id="v-7fd108da5c67"></a>sfu_mufu.per_instruction.MUFU_RSQ.single_warp_issue_cyc_per_warp_instr | 8.0012 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/sfu_mufu.per_instruction.MUFU_RSQ.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-95546b69ef32"></a>sfu_mufu.per_instruction.MUFU_SIN.dep_latency_cyc | 24.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_SIN.dep_latency_cyc` |
| <a id="v-ea6b20131fa3"></a>sfu_mufu.per_instruction.MUFU_SIN.peak_op_per_cyc_sm | 15.979 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_SIN.peak_op_per_cyc_sm` |
| <a id="v-79436ca26f73"></a>sfu_mufu.per_instruction.MUFU_SIN.single_warp_issue_cyc_per_warp_instr | 8.9794 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/sfu_mufu.per_instruction.MUFU_SIN.single_warp_issue_cyc_per_warp_instr` |
| <a id="v-5df9a874d013"></a>sfu_mufu.per_instruction.MUFU_TANH.dep_latency_cyc | 18.0 measured &#124; 依赖链结果延迟 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_TANH.dep_latency_cyc` |
| <a id="v-f1bad3f74c51"></a>sfu_mufu.per_instruction.MUFU_TANH.peak_op_per_cyc_sm | 16.0 measured &#124; 每 SM 的峰值操作率 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 | `get q:arch/sfu_mufu.per_instruction.MUFU_TANH.peak_op_per_cyc_sm` |
| <a id="v-c8d18ca9b396"></a>sfu_mufu.per_instruction.MUFU_TANH.single_warp_issue_cyc_per_warp_instr | 8.0012 measured &#124; 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64；全探针扫 ILP1–64、warp1–32 和依赖长度1–8。逐格查 SASS 与 NCU 管线。具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率；单项未给完整拟合时不补。 | `get q:arch/sfu_mufu.per_instruction.MUFU_TANH.single_warp_issue_cyc_per_warp_instr` |

## arch_res 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-e2fba455836d"></a>arch_res.BANDWIDTH.DRAM | B/s 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.DRAM` |
| <a id="v-752e0dbe5dd8"></a>arch_res.BANDWIDTH.DRAM_read | B/s 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.DRAM_read` |
| <a id="v-75dd544d7c57"></a>arch_res.BANDWIDTH.DSMEM | B/s 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.DSMEM` |
| <a id="v-48cac5be1eb5"></a>arch_res.BANDWIDTH.SMEM_l1_read_legacy | 745.0 B/cyc/SM unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.SMEM_l1_read_legacy` |
| <a id="v-1e430789797e"></a>arch_res.BANDWIDTH.TMEM_rd | 1800000000000.0 B/s/SM measured &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.TMEM_rd` |
| <a id="v-a55c23ba1ade"></a>arch_res.BANDWIDTH.TMEM_wr | 1024.0 B/cyc/SM measured &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.TMEM_wr` |
| <a id="v-6abfbd1beed9"></a>arch_res.BANDWIDTH.rates.bandwidth.l2.peak_at_16mb | 29.4 TB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.rates%2Ebandwidth%2El2%2Epeak_at_16mb` |
| <a id="v-5fc09d982575"></a>arch_res.BANDWIDTH.rates.bandwidth.smem2tmem | 18.5 TB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.rates%2Ebandwidth%2Esmem2tmem` |
| <a id="v-9a8930e7b966"></a>arch_res.BANDWIDTH.rates.bandwidth.smem_read | 128.0 B/cyc/SM unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.rates%2Ebandwidth%2Esmem_read` |
| <a id="v-b4e7299f353b"></a>arch_res.BANDWIDTH.rates.bandwidth.smem_write | 111.0 B/cyc/SM unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.BANDWIDTH.rates%2Ebandwidth%2Esmem_write` |
| <a id="v-239440d2d1e9"></a>arch_res.CAPACITY.L2_bytes | B 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.CAPACITY.L2_bytes` |
| <a id="v-56d1b28cf534"></a>arch_res.CAPACITY.REG_32b | reg32 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.CAPACITY.REG_32b` |
| <a id="v-417d26b79871"></a>arch_res.CAPACITY.SMEM_bytes | B 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.CAPACITY.SMEM_bytes` |
| <a id="v-85e969570e64"></a>arch_res.CAPACITY.TMEM_cols | col 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.CAPACITY.TMEM_cols` |
| <a id="v-2b9550176f50"></a>arch_res.CAPACITY.max_blocks | block 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.CAPACITY.max_blocks` |
| <a id="v-2a48c565b9b6"></a>arch_res.CAPACITY.max_warps | warp 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.CAPACITY.max_warps` |
| <a id="v-8b422d1f1521"></a>arch_res.LATENCY_CYC.DRAM | cyc 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.DRAM` |
| <a id="v-1e6cbf034acb"></a>arch_res.LATENCY_CYC.L1 | cyc 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.L1` |
| <a id="v-c3b1fbd9276e"></a>arch_res.LATENCY_CYC.L2 | cyc 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.L2` |
| <a id="v-b6b4861b588b"></a>arch_res.LATENCY_CYC.MMA_N128 | cyc 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.MMA_N128` |
| <a id="v-539583de560a"></a>arch_res.LATENCY_CYC.TMA_full | cyc 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.TMA_full` |
| <a id="v-3403165e23ed"></a>arch_res.LATENCY_CYC.issue_cost.mbar_arrive.default.issue_occupancy_cyc | 24 cyc unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.issue_cost%2Embar_arrive%2Edefault%2Eissue_occupancy_cyc` |
| <a id="v-9282e7aabbc0"></a>arch_res.LATENCY_CYC.issue_cost.mbar_wait.default.completion_latency_cyc | 487 cyc unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.issue_cost%2Embar_wait%2Edefault%2Ecompletion_latency_cyc` |
| <a id="v-43942b2addb5"></a>arch_res.LATENCY_CYC.issue_cost.mbar_wait.default.issue_occupancy_cyc | 50 cyc unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.issue_cost%2Embar_wait%2Edefault%2Eissue_occupancy_cyc` |
| <a id="v-afd517618c3b"></a>arch_res.LATENCY_CYC.mbarrier | cyc 无单标量；derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.mbarrier` |
| <a id="v-44f2f28ff87a"></a>arch_res.LATENCY_CYC.rates.misc_rulings.cluster_barrier_cyc | 356.46 cyc unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LATENCY_CYC.rates%2Emisc_rulings%2Ecluster_barrier_cyc` |
| <a id="v-729d1cdf0e7b"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.cp_async_bulk_tensor | 6673.6 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Ecp_async_bulk_tensor` |
| <a id="v-c096a8e1d376"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.cp_async_cg | 6181.9 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Ecp_async_cg` |
| <a id="v-561e303b4b75"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.ld_global_gather_random | 1069.8 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Eld_global_gather_random` |
| <a id="v-7c253900ed96"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.ld_global_v4_128b | 6154.5 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Eld_global_v4_128b` |
| <a id="v-731cbd38594a"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.ld_global_v4_rowgather | 5687.2 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Eld_global_v4_rowgather` |
| <a id="v-de5027fb6602"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.ld_global_v8_256b | 6756.8 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Eld_global_v8_256b` |
| <a id="v-9de8af300ef5"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.st_global_scalar | 2335.0 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Est_global_scalar` |
| <a id="v-f30d7ea2faf7"></a>arch_res.LOAD_PATTERNS.rates.load_patterns.items.st_global_vec | 6216.0 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/arch_res.LOAD_PATTERNS.rates%2Eload_patterns%2Eitems%2Est_global_vec` |

## estimate2 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-4f3c91f9c04b"></a>estimate2._ACCUM_COLS.capacity.tmem.legal_sizes | [32, 64, 128, 256, 512] unknown；代码/跨架构表 | `get q:code/estimate2._ACCUM_COLS.capacity%2Etmem%2Elegal_sizes` |
| <a id="v-82da97a44769"></a>estimate2.per_mma_k.f16 | 16 K-elem/mma measured；代码/跨架构表 | `get q:code/estimate2.per_mma_k.f16` |
| <a id="v-74d725e48e56"></a>estimate2.per_mma_k.fp8 | 32 K-elem/mma measured；代码/跨架构表 | `get q:code/estimate2.per_mma_k.fp8` |
| <a id="v-0f36de46c59d"></a>estimate2.per_mma_k.nvf4 | 64 K-elem/mma measured；代码/跨架构表 | `get q:code/estimate2.per_mma_k.nvf4` |

## facts 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-4409543cbd96"></a>facts.ArchFacts.fp32_per_cyc_sm | 87.0 op/cyc/SM measured；代码/跨架构表 | `get q:code/facts.ArchFacts.fp32_per_cyc_sm` |
| <a id="v-9671bad888f5"></a>facts.ArchFacts.lat_hbm_cyc | 665 cyc measured &#124; 程序/模型引用；代码/跨架构表 | `get q:code/facts.ArchFacts.lat_hbm_cyc` |
| <a id="v-05f2fc52c287"></a>facts.ArchFacts.mbarrier_latency_cyc | 56 cyc measured；代码/跨架构表 | `get q:code/facts.ArchFacts.mbarrier_latency_cyc` |
| <a id="v-fda5bf62254b"></a>facts.ArchFacts.sfu_per_cyc_sm | 16.0 op/cyc/SM measured；代码/跨架构表 | `get q:code/facts.ArchFacts.sfu_per_cyc_sm` |
| <a id="v-b6d1c360c4fc"></a>facts.ArchFacts.tma_full_latency_cyc | 878 cyc measured；代码/跨架构表 | `get q:code/facts.ArchFacts.tma_full_latency_cyc` |
| <a id="v-736b971bd117"></a>facts._build_b300.dsmem_bulk_gb_s | 42.0 GB/s measured &#124; 程序/模型引用；代码/跨架构表 | `get q:code/facts._build_b300.dsmem_bulk_gb_s` |
| <a id="v-d7bf56ca51ee"></a>facts._build_b300.hbm_copy_tb_s | 6.59 TB/s measured &#124; 程序/模型引用；代码/跨架构表 | `get q:code/facts._build_b300.hbm_copy_tb_s` |
| <a id="v-b5e3f0e6ee1e"></a>facts._build_b300.lane_rate.fp32.aggregate | 87.0 unknown；代码/跨架构表 | `get q:code/facts._build_b300.lane_rate%2Efp32%2Eaggregate` |
| <a id="v-5f5f4a48c2e6"></a>facts._build_b300.lane_rate.fp64.aggregate | 1.68 unknown；代码/跨架构表 | `get q:code/facts._build_b300.lane_rate%2Efp64%2Eaggregate` |
| <a id="v-6c7a0287ddc7"></a>facts._build_b300.lane_rate.int.aggregate | 63.0 unknown；代码/跨架构表 | `get q:code/facts._build_b300.lane_rate%2Eint%2Eaggregate` |
| <a id="v-b1f24b6c96e0"></a>facts._build_b300.lane_rate.lsu.aggregate | 45.0 unknown；代码/跨架构表 | `get q:code/facts._build_b300.lane_rate%2Elsu%2Eaggregate` |
| <a id="v-7f710ba7af76"></a>facts._build_b300.lane_rate.sfu.aggregate | 16.0 unknown；代码/跨架构表 | `get q:code/facts._build_b300.lane_rate%2Esfu%2Eaggregate` |
| <a id="v-7493faa7dd26"></a>facts._build_b300.mbarrier_latency_cyc | 56 cyc measured；代码/跨架构表 | `get q:code/facts._build_b300.mbarrier_latency_cyc` |
| <a id="v-bab1f61dce90"></a>facts._build_b300.memory_system.hbm.total_bw_tb_per_s | 6.92 TB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/facts._build_b300.memory_system%2Ehbm%2Etotal_bw_tb_per_s` |
| <a id="v-c2243a99873c"></a>facts._build_b300.mma_latency_by_n.128 | 64 cyc measured；代码/跨架构表 | `get q:code/facts._build_b300.mma_latency_by_n%2E128` |
| <a id="v-97ce02f0817f"></a>facts._build_b300.mma_latency_by_n.16 | 45 cyc measured；代码/跨架构表 | `get q:code/facts._build_b300.mma_latency_by_n%2E16` |
| <a id="v-b8f7595083dc"></a>facts._build_b300.mma_latency_by_n.256 | 128 cyc measured；代码/跨架构表 | `get q:code/facts._build_b300.mma_latency_by_n%2E256` |
| <a id="v-a05c66911dc1"></a>facts._build_b300.tma_full_latency_cyc | 878 cyc measured；代码/跨架构表 | `get q:code/facts._build_b300.tma_full_latency_cyc` |
| <a id="v-9fdaa5e3b479"></a>facts._build_b300.tmem_col_bytes | 512 B/col derived &#124; 程序/模型引用；代码/跨架构表 | `get q:code/facts._build_b300.tmem_col_bytes` |

## knowledge 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-8dc7b86863e4"></a>knowledge._apply_memory_kb_overrides.rates.load_patterns.items.cp_async_bulk_tensor | 6673.6 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/knowledge._apply_memory_kb_overrides.rates%2Eload_patterns%2Eitems%2Ecp_async_bulk_tensor` |
| <a id="v-663658e4fd4b"></a>knowledge._apply_memory_kb_overrides.rates.load_patterns.items.cp_async_cg | 6181.9 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/knowledge._apply_memory_kb_overrides.rates%2Eload_patterns%2Eitems%2Ecp_async_cg` |
| <a id="v-98e3ed3e08cf"></a>knowledge._apply_memory_kb_overrides.rates.load_patterns.items.ld_global_gather_random | 1069.8 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/knowledge._apply_memory_kb_overrides.rates%2Eload_patterns%2Eitems%2Eld_global_gather_random` |
| <a id="v-188b0ce77387"></a>knowledge._apply_memory_kb_overrides.rates.load_patterns.items.ld_global_v4_128b | 6154.5 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/knowledge._apply_memory_kb_overrides.rates%2Eload_patterns%2Eitems%2Eld_global_v4_128b` |
| <a id="v-0e533166ed7a"></a>knowledge._apply_memory_kb_overrides.rates.load_patterns.items.ld_global_v4_rowgather | 5687.2 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/knowledge._apply_memory_kb_overrides.rates%2Eload_patterns%2Eitems%2Eld_global_v4_rowgather` |
| <a id="v-a6ea402b1a68"></a>knowledge._apply_memory_kb_overrides.rates.load_patterns.items.ld_global_v8_256b | 6756.8 GB/s unknown &#124; 程序/模型引用；代码/跨架构表 | `get q:code/knowledge._apply_memory_kb_overrides.rates%2Eload_patterns%2Eitems%2Eld_global_v8_256b` |
| <a id="v-c9d74d6658fa"></a>knowledge._apply_memory_kb_overrides.tcgen05.cp.128x256b.latency_cyc | 173.94 cyc measured &#124; 程序/模型引用；代码/跨架构表 | `get q:code/knowledge._apply_memory_kb_overrides.tcgen05%2Ecp%2E128x256b%2Elatency_cyc` |

## 实例 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-c485bcf7019e"></a>gpu.cluster_cga.cluster_sync_barrier_cyc | 380 measured | — | `get q:l2/gpu.cluster_cga.cluster_sync_barrier_cyc` |
| <a id="v-0ff6d263804e"></a>gpu.cluster_cga.cluster_sync_vs_block_barrier_x | 5 measured | — | `get q:l2/gpu.cluster_cga.cluster_sync_vs_block_barrier_x` |
| <a id="v-4bd4cbdd920c"></a>gpu.cluster_cga.dsmem_network.peer_read_bw_bytes_per_cycle | 11 measured | — | `get q:l2/gpu.cluster_cga.dsmem_network.peer_read_bw_bytes_per_cycle` |
| <a id="v-074b64c67aa7"></a>gpu.cluster_cga.dsmem_network.peer_read_latency_cycles | 223 measured | — | `get q:l2/gpu.cluster_cga.dsmem_network.peer_read_latency_cycles` |
| <a id="v-2149cf5da2ee"></a>gpu.cluster_cga.dsmem_network.peer_write_bulk_bandwidth_gbps | 42 measured | — | `get q:l2/gpu.cluster_cga.dsmem_network.peer_write_bulk_bandwidth_gbps` |
| <a id="v-b0e22d4bb3d3"></a>gpu.cluster_cga.dsmem_network.peer_write_bulk_issue_latency_cycles | 48 measured | — | `get q:l2/gpu.cluster_cga.dsmem_network.peer_write_bulk_issue_latency_cycles` |
| <a id="v-96a4de0af198"></a>gpu.cluster_cga.dsmem_network.scope | 在同一 cluster 内，mapa 可用本地共享存储指针和 peer rank 形成目标 CTA 地址。这里的 cluster 边界限于一个 GPC。 unknown | — | `get q:l2/gpu.cluster_cga.dsmem_network.scope` |
| <a id="v-446aba635899"></a>gpu.cluster_cga.role | CGA 由 cluster launch 的多个 CTA 构成，可跨 SM、共享 DSMEM 寻址并执行 cluster.sync。卡上物理组件数不能据 CGA 数计算。 unknown | — | `get q:l2/gpu.cluster_cga.role` |
| <a id="v-3d08836c41bb"></a>gpu.cluster_launch_control.query_cancel_available | true measured | [ptxas] | `get q:l2/gpu.cluster_launch_control.query_cancel_available` |
| <a id="v-1268d1e177a9"></a>gpu.cluster_launch_control.role | 持久 kernel 可用 cluster launch control 试取消尚未派发的 CTA 工作，并查询是否取得该工作。实际成功和加速另查对应格。 unknown | — | `get q:l2/gpu.cluster_launch_control.role` |
| <a id="v-a01e8b1783b0"></a>gpu.cluster_launch_control.try_cancel_available | true measured | [sm_103a] | `get q:l2/gpu.cluster_launch_control.try_cancel_available` |
| <a id="v-4dccb5c8f2bf"></a>gpu.gigathread_engine.kernel_launch_latency_us | 2.4 measured | — | `get q:l2/gpu.gigathread_engine.kernel_launch_latency_us` |
| <a id="v-e63a234bfeba"></a>gpu.gigathread_engine.launch_grid_independent | true measured | — | `get q:l2/gpu.gigathread_engine.launch_grid_independent` |
| <a id="v-b1b5cf5db9a5"></a>gpu.gigathread_engine.launch_plus_sync_roundtrip_us | 9.4 measured | — | `get q:l2/gpu.gigathread_engine.launch_plus_sync_roundtrip_us` |
| <a id="v-e7df36d9f447"></a>gpu.gigathread_engine.writeback_overhead_us | 35.0 reference-derived | — | `get q:l2/gpu.gigathread_engine.writeback_overhead_us` |
| <a id="v-cf60f394817b"></a>gpu.gsp.observability | "blocked" blocked | — | `get q:l2/gpu.gsp.observability` |
| <a id="v-91d95d316073"></a>gpu.pmu.fma_load_power_w | 426 measured | — | `get q:l2/gpu.pmu.fma_load_power_w` |
| <a id="v-511f50bca90e"></a>gpu.pmu.fma_load_throttle | false measured | — | `get q:l2/gpu.pmu.fma_load_throttle` |
| <a id="v-97fa68bbb42f"></a>gpu.pmu.idle_power_w | 238 measured | — | `get q:l2/gpu.pmu.idle_power_w` |
| <a id="v-254b6b7a84f9"></a>gpu.pmu.mma_load_throttle | true measured | — | `get q:l2/gpu.pmu.mma_load_throttle` |
| <a id="v-3285defdcc8d"></a>gpu.pmu.tdp_power_limit_w | 1100 measured | — | `get q:l2/gpu.pmu.tdp_power_limit_w` |

## arch/issue_cost 的参数与测量口径 · 参数选择

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-da5b6f62db45"></a>arch/issue_cost.mma.default.back_to_back_cyc.curve[0] · /also_measured/superseded/0 | 130.5 | 旧曲线在 in_flight=64 的投影为 130.5。新七点曲线覆盖旧数组，[0] 改为 45.8；不可认为两次实验都在相同并发度。 | `get q:arch/issue_cost.mma.default.back_to_back_cyc.curve[0]` |
| <a id="v-84d2e5763a8f"></a>arch/issue_cost.tma_load.default.fixed_overhead_cyc · /also_measured/superseded/0 | 319.8 cyc measured-proxy | [NREP=2000, R=2..16]；线性 bulk 作为 TMA 固定成本代理给 319.8 cyc；专门 TMA 探针 325 cyc，相差约 1.6%。 | `get q:arch/issue_cost.tma_load.default.fixed_overhead_cyc` |
| <a id="v-19f6c20562d0"></a>arch/issue_cost.tma_load.default.issue_occupancy_cyc · /also_measured/superseded/0 | 65.5 cyc measured-proxy | [NREP=2000, R=2..16]；旧线性 bulk 的 65.5 cyc 斜率混入 burst 末等待的完成成本，较 TMA 发起侧 44.8 cyc 高约 1.46 倍；保留两种窗口。 | `get q:arch/issue_cost.tma_load.default.issue_occupancy_cyc` |
| <a id="v-ac9871686ae4"></a>arch/issue_cost.tmem_st.default.issue_occupancy_cyc · /also_measured/superseded/0 | 4.0 cyc/instr measured | [nrep=4000, 2-warp, R4, grid=1]；4.12 cyc 和 4.0 cyc/instr 来源于两种独立探针，后者 GPU2、nrep4000，前者 burst 以 wait::st 收尾。 | `get q:arch/issue_cost.tmem_st.default.issue_occupancy_cyc` |
