裁决：通过

# 修订冻结集的命名与导航复审

本次独立静态复审覆盖 `gpu_wiki/` 的 40 个常规文件。按仓库相对路径以 C 序排序，逐文件取 SHA-256，保留清单各行末尾的 LF。清单本身的 SHA-256 为 `a586afd0141c4180414edcdbb705a9400e8a48f3bb77b95f7ef78c2cf0750260`。[逐文件清单](manifest.sha256)

- **覆盖与迁移。** 仓库旧根 `wiki/` 已退出。导读直达 38/38 个不同主题，硬件 7、编程 12、微测 7、Sota 7（Kernel 5、Schema 2）、Profile 5。按 R8 的 39 个主题逐项对账，38 个在新根下沿用相对页名，旧 `wiki/hardware/B300.md` 的全卡分析、八卡折算与撤回模型并入 L20D 页。另计 1 份导读与 R8 后新增的 1 份来源附件。[现行导读](../../../../../gpu_wiki/README.md) · [R8 原清单](../handoff.md#r8--40-份文件) · [合并落点](../../../../../gpu_wiki/hardware/L20D.md#full-card-scenario)
- **命名与数值归属。** 规范页名为 L20D。CUDA 原字段 `name=NVIDIA L20D`、作者标签 `B300`、上游 `b300kb/` 与 `b300.json` 均按来源拼写保留。148 SM 随具体作业，160 SM 随第三方全卡分析，稠密 FP32 的 600 ÷ 8 = 75 TFLOP/s/卡随八卡系统均摊。微测和 Profile 注明来源标签与缺失的同次字段，分组 GEMM 的分派仍取当次 148 SM。全库仅 L20D 规范页链接原名附件。附件保留原文、自述测量和推算，仅供回读，未计作第二张卡、独立主题或已核实的 SKU 规格。[设备原字段](../../../../../gpu_wiki/hardware/athanor-grid-20260812.md#h03) · [分派案例](../../../../../gpu_wiki/sota/schema/fp8-scaled-grouped-gemm.md#r5b-s03) · [来源原表](../../../../../gpu_wiki/hardware/B300_hardware_datasheet.md)
- **仓内链接。** 按 Markdown 渲染后的链接逐一解析，279 处仓内链接均可定位，其中 110 处在 Wiki 内，169 处通向本仓其他材料。另核 73 条仓内引用式定义。36 个不同的“目标文件＋片段”分别落在 13 个显式锚点、14 个按 GitHub 标题规则生成的锚点和 9 个有效源码或数据行段。发布页没有指向旧根的活动链接。正文中的上游仓路径按所列提交解释，文中页名和行号按原文件读取。[标题锚示例](../R9-A.md#可复核的观察与边界)
- **R9-B 的三个案例入口。** 逐一从编程页核到已刊案例段落，均可直接到达。对应关系见下表。

| 编程页 | 直达的案例段落 |
| --- | --- |
| [PDL](../../../../../gpu_wiki/programming/cuda-cpp/13.1.1/dependent-launch.md) | [SM120 行级交接 K07](../../../../../gpu_wiki/sota/kernel/sm120-parallelism-and-handoff.md#r5b-k07) |
| [FlyDSL](../../../../../gpu_wiki/programming/flydsl/0.3.4/layout-copy-lds.md) | [MI355X 动态偏移 K09](../../../../../gpu_wiki/sota/kernel/flydsl-intermediates.md#r5b-k09) |
| [Triton 尾块](../../../../../gpu_wiki/programming/triton/3.7.1/masked-tail.md) | [向量加分派 S05](../../../../../gpu_wiki/sota/schema/vector-add-tail.md#r5b-s05) |

审计限于冻结字节、命名、归类与导航。AKA 和 Athanor 的定版链接按现有本地提交核了文件及所引行段。其他外站未逐链联网验证，附件内各项数据未经本岗独立取证。
