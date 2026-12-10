# 分组 GEMM · 将全局 tile 还原到 expert 和局部坐标

持久化 grouped kernel 用少于总 tile 数的 CTA 在一个 launch 中处理多个问题。工作量取决于各问题的 tile 数及每 tile 的 K 规约长度；只看有几组不足以估尾波。

<a id="round-robin"></a>

## 用前缀和查某个 block 取哪个 tile

将各组的 tile 平铺到一个全局一维区间，CTA 使用自己的 block id 起步，每处理一次加 gridDim.x。例：三组各有 2、0、3 个 tile，前缀为 0、2、2、5。gridDim.x=2 时，CTA 0 取全局 0、2、4，即第一组局部 0、第三组局部 0、2；第二组没有有效工作。局部坐标再按该组 M/N 排布解码，不能拿总网格 M 代入。 [定版文档第 26–91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/grouped_scheduler.md#L26-L91)

<a id="triangle"></a>

## 对称 rank-2k 如何避免无效三角区

普通矩形 round-robin 会让部分 CTA 反复取到不用计算的上/下半区。下三角的方块可为第 i 行累计 i+1 个活动 tile；先由三角数确定工作编号 t 落入哪一行，再用 t 减去该行起点求列。3×3 的活动项顺序为 (0,0)、(1,0)、(1,1)、(2,0)、(2,1)、(2,2)。上三角交换宏观 i、j。非方形及不能整分的网格要核超出实际问题或三角区的 tile，不能把方阵简单推广。 [定版文档第 92–248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/grouped_scheduler.md#L92-L248)

<a id="visitor"></a>

## 哪些输入值得让 host 预先计算调度

默认 kDeviceOnly 由 warp 内每 lane 取一个问题，算它包含的 tile 数，再以 warp 前缀和建立各问题覆盖区间；命中当前全局 tile 的 lane 广播 problem_idx 和起始 tile。kHostPrecompute 预先为每个 block 保存一串 (problem_idx, problem_starting_tile)。当形状当前只在设备上可见，回传和预计算可能抵消收益；当 host 已有问题列表且可与其他 kernel 重叠，则可单独测这笔成本。各组 K 长度差异很大时，即使 tile 个数均分，CTA 的实际计算时间也会不同。按 K 排序后应核整批时长，短组与长组的新分配、调度开销和输出的组次序分别验。 [定版文档第 249–387 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/grouped_scheduler.md#L249-L387)

[返回分组 GEMM 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)
