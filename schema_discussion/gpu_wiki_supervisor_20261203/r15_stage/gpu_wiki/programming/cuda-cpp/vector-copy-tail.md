# 四路向量 dot product · 怎样同时避免漏算和越界

同样是 FP32，标量 kernel 先检查 idx<N，再取一个元素；原向量 kernel 把 a[idx]、b[idx] 先作为 float4 读，再判断 idx<N。末尾没有四个可访问元素时，判断点积是否参与归约已经太晚。[标量路径](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L35-L55) · [float4 加载发生在谓词前](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L63-L86)

## 从公开 wrapper 追到尾块

每个线程取四个连续 FP32。以 source 的非二维 flatten 路径为例，grid 使用 ceil(N/256) 后再整除 4。N=1025 时得到一个 block，只处理 1024 个元素，漏掉第 1025 项。若仅把 grid 改成向上取整，第二个 block 仍会按 float4 读其不完整尾部。应在发出向量读之前保证地址满足对齐且四个元素均有效；再用单独的标量尾部，或者给输入提供并明确验证足够的 padding。两个输入要独立检查。[dtype、维数分支和元素数](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L251-L294)

## 一个能复现错误结果的可控输入

用一维长度 1025 的 A、B，前 1024 项均置 0，仅最后一项分别设 2 和 3。正确点积为 6，漏掉尾元素的路径会返回 0。另测相同张量向前偏移一个 float 的视图，以确认到 16 B 边界的真实对齐。作者 README 的 S=1024、K=1024 情况下，标量和四路向量报告分别约为 11.25 和 11.34 µs。那是整函数作者运行，只说明在该形状向量宽度并未带来可见加速；示例编译命令中的 Ada 不是这次采集的设备回显。[原命令和这一形状的计时](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L12-L32)

[返回四路向量 dot product 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)
