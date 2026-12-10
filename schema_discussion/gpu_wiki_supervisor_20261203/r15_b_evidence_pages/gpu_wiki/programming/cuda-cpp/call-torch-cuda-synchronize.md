# torch.cuda.synchronize · 调用时的参数与作用域

等待指定设备所有流上此前提交的工作完成。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-cc6715925b9ec9"></a> 调用未传显式数据参数。 [test_math.py 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/test_math.py#L76)

<a id="args-4ddab4d0947046"></a> `benchmark_cute_block_sparsity`：设备（省略时当前设备）为 `device`。 [benchmark_block_sparsity.py 第 185 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_block_sparsity.py#L185)

[返回torch.cuda.synchronize 专题](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#replay-controls) · [GPU Wiki 目录](../../README.md)
