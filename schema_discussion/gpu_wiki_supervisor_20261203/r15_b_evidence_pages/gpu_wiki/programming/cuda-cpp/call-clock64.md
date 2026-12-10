# clock64 · 调用时的参数与作用域

读取本 SM 的时钟计数器；用同一线程的前后差测区间时保留依赖与调度条件。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7b6ee3f63ed07b"></a> 调用未传显式数据参数。 [test_backend.cu 第 21 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L21)

[返回clock64 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
