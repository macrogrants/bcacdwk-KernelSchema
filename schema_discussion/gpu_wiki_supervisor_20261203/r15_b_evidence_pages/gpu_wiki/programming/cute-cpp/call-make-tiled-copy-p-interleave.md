# make_tiled_copy_P_interleave · 调用时的参数与作用域

按 P_interleave 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ef5eb72e55f73b"></a> 调用未传显式数据参数。 模板参数 `kTileM, Tin`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 281 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L281)

<a id="args-2bd04a514eaf93"></a> 调用未传显式数据参数。 [util_kernels.cuh 第 740 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L740)

[返回make_tiled_copy_P_interleave 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
