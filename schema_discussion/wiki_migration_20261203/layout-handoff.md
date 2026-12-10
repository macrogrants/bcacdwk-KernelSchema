# GPU Wiki 布局交接 · 2026-12-03

精简后的活动库有 42 个 Markdown 文件，含 7 份型号档、3 个型号的同次微测、8 个编程栈的 12 篇正文、4 个分析工具的 5 篇正文。华为 Ascend C 在编程索引中引用既有资料。此前的两份通过裁决属于修订冻结的 40 件。R1–R9 和原 handoff 的路径、行号及事实判断按各自记录的版本回读。[活动平台导航](../../gpu_wiki/README.md) · [原修订交接](execution/design-wiki/handoff.md#修订版交接) · [原文库复审](execution/design-wiki/closeout/navigation.md) · [原事实复审](execution/design-wiki/closeout/facts.md)

## 冻结路径与现行入口

以下旧路径相对包内的 `gpu_wiki/`。首页把平台与四类资料交叉列出，各类目录负责收录全部主题。

| 冻结路径 | 现行归属 |
| --- | --- |
| `hardware/<MODEL>.md` 六份卡档 | 增加厂商目录，型号与文件名沿用原拼写。新增型号与来源口径见[型号索引](../../gpu_wiki/hardware/README.md)。 |
| `hardware/B300_hardware_datasheet.md` | 用户原件与 L20D 卡档同在 `hardware/nvidia/`，保留原名与原字节。[来源原表](../../gpu_wiki/hardware/nvidia/B300_hardware_datasheet.md) · [卡档中的来源说明](../../gpu_wiki/hardware/nvidia/L20D.md#h06) |
| `hardware/athanor-grid-20260812.md`、`microbench/athanor-runs/grid-sched-20260812.md` | 两页原名移入 `microbench/nvidia/L20D/`。[GPU5 批次身份 #h03](../../gpu_wiki/microbench/nvidia/L20D/athanor-grid-20260812.md#h03) · [wave、localbar、gbar 结果](../../gpu_wiki/microbench/nvidia/L20D/grid-sched-20260812.md) |
| `microbench/athanor-runs/{async-and-burst,reads-and-cache}.md` | 两页原名移入[按来源待归属的 Athanor 记录](../../gpu_wiki/microbench/unattributed/athanor/README.md)。GPU2、build5 和各读缓存记录都需各自的同次设备身份。 |
| `microbench/<MODEL>/opencl-global-read.md` | clpeak 的 RTX 5060、M1 Pro 两次结果各增加厂商目录。共用计时和字节分母留在 `methods/`。[按卡查测量](../../gpu_wiki/microbench/README.md) |
| `programming/cuda-cpp/cutlass-4.2.1/`、`profile/atrex-timeline/1.0/` | 分别归 [C++ CuTe / CUTLASS 4.2.1](../../gpu_wiki/programming/cute-cpp/4.2.1/layout.md) 和 [CUDA writer ABI 1.0](../../gpu_wiki/profile/atrex-timeline/cuda-writer-abi-1.0/cuda-writer.md)。其他已收录栈、工具仍按原对象与修订寻址。 |
| `sota/kernel/` 五篇、`sota/schema/` 两篇 | 七篇原文可从下方冻结包按旧路径提取。现行 [SOTA](../../gpu_wiki/sota/README.md) 直达两库，技术页的具体案例链接指向库内原件或固定上游原记录。 |

## 上一版布局的静态验收（历史）

当时按 Markdown 渲染核对旧布局与本目录三份说明的表格链接、引用式定义、标题与显式锚点、源码行段。对照原包，当时沿用的 31 份主题保留全部 36 张表的单元格文本及 61 个显式锚点。

从编程页核回原件时，K07 落在 AKA 固定提交 `bf5557a` 的 SM120 报告第 73–85 行，K09 落在同提交 MI355X 的 SmemPtr 负例第 49–60 行。S05 落在本仓 `schema_workflow/examples/vector_add/task.md` 第 5 行，006 的七个样本另链当次记录。归档后按原清单复验了全部 40 件。

## 恢复修订冻结集

历史包只收原清单中的 40 个文件，包内保留仓库相对路径。冻结包按摘要识别，后续布局修订另记。包 SHA-256 为 `fda3933f48509200766bc134a582816177548081440b7ee6cddbd40258d7f764`，逐件清单 SHA-256 为 `a586afd0141c4180414edcdbb705a9400e8a48f3bb77b95f7ef78c2cf0750260`。用户原表 SHA-256 为 `cd001b4e372b838011d28f73cfbafffb752cbd00992bd6a9608e7b1ef74de01c`。[冻结包](execution/design-wiki/archive/gpu_wiki-a586afd0.tar.gz) · [原逐件清单](execution/design-wiki/closeout/manifest.sha256)

从仓库根目录解到新的临时目录并核对原清单。第一个命令组输出包和清单的摘要，末行按旧路径逐件校验。

```sh
audit_dir="$PWD/schema_discussion/wiki_migration_20261203/execution/design-wiki"
archive_file="$audit_dir/archive/gpu_wiki-a586afd0.tar.gz"
sha256sum "$archive_file" "$audit_dir/closeout/manifest.sha256"
restore_dir=$(mktemp -d)
tar -xzf "$archive_file" -C "$restore_dir"
(cd "$restore_dir" && sha256sum -c "$audit_dir/closeout/manifest.sha256")
```
