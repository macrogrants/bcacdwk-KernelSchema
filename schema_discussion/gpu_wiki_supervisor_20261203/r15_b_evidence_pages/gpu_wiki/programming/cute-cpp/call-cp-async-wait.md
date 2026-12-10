# cp_async_wait · 调用时的参数与作用域

按模板给定未决组上限等待此前按组提交的 cp.async。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6e662da453f0b1"></a> 调用未传显式数据参数。 模板参数 `0`。 [sgemm_1.cu 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L210)

<a id="args-102d71581918c5"></a> 调用未传显式数据参数。 [copy_sm80.hpp 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L177)

<a id="args-39bb9762a8b4c3"></a> 调用未传显式数据参数。 模板参数 `N`。 [copy_sm80.hpp 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L193)

<a id="args-1d62d243379633"></a> 调用未传显式数据参数。 模板参数 `1`。 [mainloop_bwd_sm80.hpp 第 605 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L605)

<a id="args-9deb45881306ce"></a> `SM80_CP_ASYNC_CACHEGLOBAL_ZFILL`：`Int<N>`。 [copy_sm80.hpp 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm80.hpp#L191)

[返回cp_async_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
