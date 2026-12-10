# 从 PTX 的操作数和作用域查一次调用 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[精确指令形式](#category-0ce000a65)

<a id="category-0ce000a65"></a>

## 精确指令形式

- [cp 指令的修饰与格式（1）](cp-source-forms-1.md)　`cp.async … cp.async.bulk.tensor.2d.shared::cta.global.tile::gather4.mbarrie`

- [cp 指令的修饰与格式（2）](cp-source-forms-2.md)　`cp.async.bulk.tensor.2d.shared::cta.global.tile::gather4.mbarrie … cp.async.bulk.tensor.5d.shared::cta.global.tile.mbarrier::comple`

- [cp 指令的修饰与格式（3）](cp-source-forms-3.md)　`cp.async.bulk.wait_all … cp.reduce.async.bulk.tensor.2d.global.shared::cta.add.tile.bulk_`

- [cp 指令的修饰与格式（4）](cp-source-forms-4.md)　`cp.reduce.async.bulk.tensor.2d.global.shared::cta.and.tile.bulk_ … cp.reduce.async.bulk.tensor.5d.global.shared::cta.xor.tile.bulk_`

- [ld 指令的修饰与格式（1）](ld-source-forms-1.md)　`ld.acquire.cta.b32 … ld.global.L1::evict_last.b64`

- [ld 指令的修饰与格式（2）](ld-source-forms-2.md)　`ld.global.L1::evict_last.b8 … ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b32`

- [ld 指令的修饰与格式（3）](ld-source-forms-3.md)　`ld.global.nc.L1::evict_first.L2::cache_hint.L2::256B.b64 … ld.global.nc.L2::cache_hint.L2::256B.b8`

- [ld 指令的修饰与格式（4）](ld-source-forms-4.md)　`ld.global.nc.L2::cache_hint.b128 … ld.volatile.global.v2.u32`

- [ld 指令的修饰与格式（5）](ld-source-forms-5.md)　`ld.volatile.global.v2.u64 … ld.volatile.v4.u32`

- [ldmatrix 指令的修饰与格式](ldmatrix-source-forms.md)　`ldmatrix.sync.aligned.m16n16.x1.trans.shared.b8 … ldmatrix.x4`

- [mapa 指令的修饰与格式](mapa-source-forms.md)　`mapa.shared::cluster.u32 … mapa.u64`

- [multimem 指令的修饰与格式（1）](multimem-source-forms-1.md)　`multimem.cp.async.bulk.global.shared::cta.bulk_group … multimem.ld_reduce.global.add.acc::f16.e4m3x4`

- [multimem 指令的修饰与格式（2）](multimem-source-forms-2.md)　`multimem.ld_reduce.global.add.acc::f16.e5m2x4 … multimem.ld_reduce.relaxed.sys.global.add.acc::f32.v4.f16x2`

- [multimem 指令的修饰与格式（3）](multimem-source-forms-3.md)　`multimem.ld_reduce.relaxed.sys.global.add.s32 … multimem.red.relaxed.cta.global.or.b32`

- [multimem 指令的修饰与格式（4）](multimem-source-forms-4.md)　`multimem.red.relaxed.cta.global.or.b64 … multimem.red.release.cta.global.or.b64`

- [multimem 指令的修饰与格式（5）](multimem-source-forms-5.md)　`multimem.red.release.cta.global.xor.b32 … multimem.st.weak.global.b64`

- [prefetch 指令的修饰与格式](prefetch-source-forms.md)　`prefetch.const.tensormap … prefetch.tensormap`

- [st 指令的修饰与格式（1）](st-source-forms-1.md)　`st.L1::no_allocate.relaxed.sys.global.u64 … st.global.L2::cache_hint.b8`

- [st 指令的修饰与格式（2）](st-source-forms-2.md)　`st.global.L2::cache_hint.v4.b64 … st.volatile.global.u32`

- [st 指令的修饰与格式（3）](st-source-forms-3.md)　`st.volatile.global.u64 … st.weak.shared::cta.b128`

- [stmatrix 指令的修饰与格式](stmatrix-source-forms.md)　`stmatrix.sync.aligned.m16n8.x1.trans.shared.b8 … stmatrix.sync.aligned.x4.trans.m8n8.shared.b16`

[返回从 PTX 的操作数和作用域查一次调用 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)
