# cute.make_ptr · 调用时的参数与作用域（2）

按地址空间与类型构造指针。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a6a10e9fe005ed"></a> `swizzle_ptr`：`ptr.dtype`，`ptr_int`，`ptr.memspace`，`assumed_align=ptr.alignment`。 [copy_utils.py 第 413 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L413)

[返回cute.make_ptr 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
