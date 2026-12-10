# cute.copy · 调用时的参数与作用域（14）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ddf59cc4b9bb2a"></a> `tma_get_copy_fn.copy_tma`：`atom`，`src[None, src_idx]`，`dst[None, dst_idx]`，`None=new_kwargs`，`None=kwargs`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 1017 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1017)

<a id="args-3e07cf11fc4dd5"></a> `tma_get_copy_fn.copy_tma_single_stage`：`atom`，`src`，`dst`，`None=new_kwargs`，`None=kwargs`。 [copy_utils.py 第 358 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L358)

<a id="args-07e9aa6563edd5"></a> `tma_get_copy_fn.copy_tma_single_stage`：`atom`，`src`，`dst`，`None=new_kwargs`，`None=kwargs`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 1023 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1023)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
