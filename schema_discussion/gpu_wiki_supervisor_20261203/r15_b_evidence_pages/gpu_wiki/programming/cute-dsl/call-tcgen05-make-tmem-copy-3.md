# tcgen05.make_tmem_copy · 调用时的参数与作用域（3）

构造匹配 TMEM 访问模式和 fragment 映射的拷贝。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3eff036a1d759c"></a> `kernel`：`tmem_copy_atom`，`tEPItAcc[None, None, 0, 0]`。 [dense_gemm_7min.py 第 315 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L315)

<a id="args-8819de896b4b60"></a> `test_tmem_store_shapes`：`store_atom`，`tmem_tensor`。 [minimal_tmem_shape.py 第 60 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L60)

[返回tcgen05.make_tmem_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
