# R18 编程与 Profile 修订回执

两名读者冻结初答后，针对四项问题修改 10 个 B 范围正式页，并在 B300 设备查询页末尾补一条回链。R17 的逐页清单、签表与来源底账保留原 SHA。作者按修改后的正式树计算的 340 页 `path + sha256` 清单为 `9f2d8818090e721e8bf38c5f233a0729ea37fd1f692ba4495058c5d10e72ee60`。两位读者独立核定 R18 终版。[变更页与前后 SHA](r18_fix_b_pages.tsv) · [作者全树指纹](r18_fix_b_tree_sha256.tsv) · [R17 冻结清单](r17_final_path_sha256.tsv)

## 例 89 的版本与 SM90 selector 的输入

- 新版 e8ecfad7 的 1SM 与 2SM tile 分别为 128×256×768、256×256×768。cluster 的 X/Y 运行时指定、Z 固定为 1；preferred 和 fallback 默认均为 2×1×1。旧 59b61c60 的 tile 为 128×128×768、cluster 编译期固定 2×4×1。正文在两处保留原入口，分别给到类型、默认值、命令行和 hw_info 的原行。[新版接口](../../gpu_wiki/programming/cute-cpp/b300-blockscaled-gemm-layout.md#example-89) · [旧版配置](../../gpu_wiki/programming/cute-cpp/b300-blockscaled-gemm-layout.md#source-nv-cpp-p23) · [固定源段](r18_fix_b_example89_origins.tsv)
- 修正 70 个 SM90 selector 表行对 K-major 的解释。58 行要求 A、B 均为 K-major，6 行只要求 A，6 行没有这项限制。旧 37f3a01e 的 INT32 父分支已检查 A、B 和 K；新版在相应叶分支检查。RS 还在函数入口约束寄存器 A。沿原 2,596 个成员重新取 12 个仓位、11 个修订的实际头文件，得到 3 个不同 blob。从指令返回语句向外复核输入类型、累加、各层静态断言、K 与 N。两个明列修订中的 2,016 个返回位置另存明细。[有序类型对与完整条件](../../gpu_wiki/programming/cute-cpp/hopper-mma-operands.md#selector-dtype) · [指定旧行](../../gpu_wiki/programming/cute-cpp/hopper-mma-operands.md#select-35756e71b2aa) · [70 行](r18_fix_b_selector_rows.tsv) · [成员原坐标与祖先断言](r18_fix_b_selector_source_members.tsv.gz)
- 固定静态 tile=(128,64,32)，分别实例化两版普通 SS/RS、有符号/无符号 A/B 四种有序对及 A/B 的四种 major 组合。64 份 nvcc 检查中 16 份接受、48 份触发 major 拒绝。读者原来的八次只改 MajorB 的结果全部重现。这些是模板实例化与编译结果；稀疏形式在上述逐源复核内，未把普通 INT8 编译登记成稀疏设备实跑。[64 次编译](r18_fix_b_selector_compile.tsv) · [各实际返回路径](r18_fix_b_selector_source.tsv.gz)

## 500 个参考工况的形状与采集条件

按固定 CycleScope 8cc965b1 的七份 manifest 逐项审查全部 4,271 个候选。只给原 reference.tsv 已有的 500 个 case 配计数。450 行补充或改写输入栏；其余 50 个 cuBLAS 参考行的原计算输入逐一与 CLI 相符，另说明全组共同的 --default。500 行各有两个源定位，分别返回确切 manifest 区间与 reference.tsv 的原行。原 kernel ordinal、grid/block/cluster、周期三值和 SM 时钟逐行一致。[七套分母](r18_fix_b_suite_balance.tsv) · [manifest 与实际 runner 固定 blob](r18_fix_b_suite_originals.tsv) · [全部候选原字段](r18_fix_b_manifest_inputs.tsv.gz) · [500 行双向坐标与 SHA](r18_fix_b_reference_recheck.tsv.gz)

| 套件 | manifest 候选 | 已有参考 | 补正或复核的工程判断 |
|---|---:|---:|---|
| cuBLAS | 50 | 50 | M/N/K、dtype、layout、batch、beta、epilogue 与命令一致；--default 取首个 heuristic 结果。 |
| CUTLASS | 1,492 | 100 | 按 full runner 的有效参数取分组问题、Q/KV 长度、精度、tile、cluster 与 split。C++/DSL 的计时循环覆盖分别回查。 |
| DeepGEMM | 746 | 100 | P01 的 pmqa=(128,8192,64)、pmqa_api=fp8_fp4。Q 的前两轴是 (seq_len,1)；普通 MQA、paged MQA、M-grouped 与 K-grouped 各用自己的轴。 |
| FlashAttention | 744 | 100 | 分列 SQ、SK、Q/KV 头、Dq/Dv；topk MLA 会将头覆盖为 128/1，区分 manifest 请求和 runner 传入值。 |
| FlashInfer | 401 | 50 | FMHA R02 的 mma_tiler=128×128、RESIDUAL_MASK、ex2_emulation=false、skip_correction=true、tma_store=true 各自影响构造。GQA/BSA 等还要核独立 KV 长度及 full 模式选择。 |
| FlashMLA | 212 | 50 | 33 个 dense_fwd 候选有 11 种 SK，27 个 dense_bwd 候选有 12 种 SK；取得周期参考的只有 8 与 2 个。10 行均分列 SQ、SK、B、头与 D、causal。C10 是 3898/512；两个反向参考同 SQ=731，但 SK 为 1536、3584。 |
| Triton | 626 | 50 | 有参考的 22 个固定 autotune 配置各在自己的测量行。C04 的 M/N/K tile 为 128/128/32、group M=8、4 warp、4 stage、1 CTA。用途限于复查计数的工况。 |

[C10](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1.1.0/b300-flashmla-active-cycles.md#mlf-mldense-fwd-c10) · [DeepGEMM P01](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1.1.0/b300-deepgemm-active-cycles.md#dgf-paged-mqa-logits-fp8fp4-p01) · [FlashInfer R02](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1.1.0/b300-flashinfer-active-cycles.md#fif-fmha-fp16-r02) · [Triton C04](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2026.1.1.0/b300-triton-active-cycles.md#trf-tut-matmul-fp16-c04)

## FlashKDA 与变更来源

B300 的 cfbi::rows_kernel 和 cfbi::ref::rows_kernel 同为每 CTA 256 线程、静态 shared 8,192 B、动态 shared 0 B。作者决策 JSON 给出 128 与 40 regs/thread，相应的 occupancy API 为 2 与 6 CTA/SM。它们可用于解释理论驻留差别；逐 PC、冷热指标和实际时延须按自己的采集窗取。已对三棵完整 Git 树重新核对 B300 的六个同名文件均缺失，并复核固定 JSON 与根 MIT 许可。Profile 页可去设备原行，设备页末有回程；原有 A 主行位置保持可查。[工具页](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#other-captures) · [B300 实例](../../gpu_wiki/microbench/nvidia/B300/device-query.md#v-990fa547707c) · [原字段与 SHA](r18_fix_b_flashkda_sources.tsv) · [18 项树内检索](r18_fix_b_flashkda_trees.tsv)

变更页的 1,235 个既有显式入口全部保留，重算行号与段落指纹。另对 767 个 B 来源分组的 50,174 个原物理关系给出新位置。统一渲染 340/340 页可达，70,506 个 ID、16,502 个链接、3,916 个内链，断链和同页重复 ID 均为零。本页是作者修订回执，读者的独立复测记录另存。[入口更新](r18_fix_b_anchor_overlay.tsv.gz) · [来源分组更新](r18_fix_b_member_overlay.tsv.gz) · [最终渲染](r18_fix_b_render.tsv) · [作者交付文件](r18_fix_b_delivery_sha256.tsv)
