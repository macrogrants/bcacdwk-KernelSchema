# 调度、状态与同步 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h515"></a>

### sm120-moe-data-prep · nvidia/blackwell-geforce/any/cutedsl

原 SM120 MoE 数据准备按 token/expert 的本地直方图与 merge 切分。低重复率下 warp 内聚合原子没有消掉跨 warp 的冲突。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/kernel-opt/cutedsl/sm120-moe-data-prep.md，105-113 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/kernel-opt/cutedsl/sm120-moe-data-prep.md，114-126 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/kernel-opt/cutedsl/sm120-moe-data-prep.md，22-104 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/kernel-opt/cutedsl/sm120-moe-data-prep.md，12-21 行`。

<a id="h120"></a>

### gdn-chunk-fwd-pitfalls · nvidia/blackwell-geforce/any/cutedsl

该 GDN 的 V 直接标量 global 读取输给 cp.async staging；去掉 STS.U16 后仍有 LDS.U16、LDS.64 与打包操作。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-chunk-fwd-pitfalls.md，385-404 行`。

<a id="h143"></a>

### gdn-decode-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 streaming GDN 中每 CTA 的 V tile 加宽、跨 warp 拆 K、提高 L1 命中率各改变资源和重用；以同一输出和 wall clock 复核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，217-232 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/gdn-decode-pitfalls.md，102-119 行`。

<a id="h159"></a>

### sm120-moe-data-prep-pitfalls · nvidia/blackwell-geforce/any/cutedsl

原 MoE 直方图低重复率时 warp-aggregated atomic 省不掉跨 warp 冲突；大键集 sorting 和细分 warp 同时改变指令数、分支和占用。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-moe-data-prep-pitfalls.md，17-55 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-moe-data-prep-pitfalls.md，56-110 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-moe-data-prep-pitfalls.md，111-176 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell-geforce/pitfalls/cutedsl/sm120-moe-data-prep-pitfalls.md，177-238 行`。

[返回调度、状态与同步 专题](historical-techniques.md#scheduling) · [GPU Wiki 目录](../../README.md)
