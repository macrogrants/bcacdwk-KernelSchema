# cute.nvgpu.cpasync.create_tma_multicast_mask · 调用时的参数与作用域

按 CTA 坐标和集群布局构造多播目标位图。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-48f84d29318e97"></a> `PipelineCpAsyncUmma._compute_peer_cta_mask`：`cta_layout_vmnk`，`block_in_cluster_coord_vmnk_peer`，`mcast_mode=0`。 [custom_pipeline.py 第 460 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L460)

<a id="args-2f0e851f92198a"></a> `PipelineCpAsyncUmma._compute_peer_cta_mask`：`cta_layout_vmnk`，`cta_in_cluster_coord_vmnk`，`mcast_mode=0`。 [custom_pipeline.py 第 453 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L453)

<a id="args-3e9836b2ad9498"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`：`cta_layout_vmnk`，`block_in_cluster_coord_vmnk_peer`，`mcast_mode=1`。 [custom_pipeline.py 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L121)

<a id="args-4baf290bf084c8"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`：`cta_layout_vmnk`，`block_in_cluster_coord_vmnk_peer`，`mcast_mode=2`。 [custom_pipeline.py 第 118 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L118)

<a id="args-56494796e11087"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`：`cta_layout_vmnk`，`cta_in_cluster_coord_vmnk`，`mcast_mode=1`。 [custom_pipeline.py 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L110)

<a id="args-5060a7e402ba36"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`：`cta_layout_vmnk`，`cta_in_cluster_coord_vmnk`，`mcast_mode=2`。 [custom_pipeline.py 第 107 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L107)

[返回cute.nvgpu.cpasync.create_tma_multicast_mask 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
