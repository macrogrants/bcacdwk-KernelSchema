# E70011　DSL 的参考、容差、计时与调试

先核运算返回、被改写的输出和持久状态，再按实际 reference dtype、atol/rtol、允许不匹配比例判断。将调试打印限到指定 CTA/warp/lane 和一个坐标，记录逻辑下标与物理偏移；许多 lane 打印同一值不足以确认映射正确。

适用条件为 CuTe DSL，测试与 instrument 按输入、dtype、warmup/stream、参与范围限定。

<a id="contract"></a>

## 输入和验证

基准先做热身，CUDA events 包住目标 stream 上指定次数，结束后同步再取每次均值。调试打印、编译、输入构造与 graph capture 若在时窗内都会改变结论，应和不含它们的热 kernel 窗分别标注。

<a id="printf"></a>

## 怎样有选择地打印一个线程的状态

打印位于 kernel 内时，控制条件决定哪些 lane 和 CTA 执行。对于同一标量，先把打印收窄到一个已知 lane，再核值及其所在迭代。

<a id="detail-3"></a>

在 lane 0 且 block 0 打印一次，再解除 block 条件查看每个 CTA 的结果。输出行的显示次序不能用作跨 CTA 同步。

## 相关条目

[比较器、原位输出和浮点容差](../cuda-cpp/E50022-numeric-oracles-and-observable-outputs.md) · [stream、event 与异步错误的观察边界](../cuda-cpp/E50011-stream-event-and-launch-status.md)
