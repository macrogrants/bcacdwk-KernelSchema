# 从 PTX 的操作数和作用域查一次调用 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[精确指令形式](#category-0ce000a65)

<a id="category-0ce000a65"></a>

## 精确指令形式

- [atom 指令的修饰与格式](atom-source-forms.md)　`atom.acq_rel.gpu.global.inc.u32 … atom.sys.global.add.u64`

- [bfe 指令的修饰与格式](bfe-source-forms.md)　`bfe.u32`

- [clusterlaunchcontrol 指令的修饰与格式](clusterlaunchcontrol-source-forms.md)　`clusterlaunchcontrol.query_cancel.get_first_ctaid.v4.b32.b128 … clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::comp`

- [cvt 指令的修饰与格式](cvt-source-forms.md)　`cvt.f32.f16 … cvt.u8.u16`

- [cvta 指令的修饰与格式](cvta-source-forms.md)　`cvta.global.u64 … cvta.to.shared.u64`

- [elect 指令的修饰与格式](elect-source-forms.md)　`elect.sync`

- [isspacep 指令的修饰与格式](isspacep-source-forms.md)　`isspacep.const … isspacep.shared::cluster`

- [lop3 指令的修饰与格式](lop3-source-forms.md)　`lop3.b32`

- [mma 指令的修饰与格式（1）](mma-source-forms-1.md)　`mma.cuh … mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f32.e2m1.e5m2.f32`

- [mma 指令的修饰与格式（2）](mma-source-forms-2.md)　`mma.sync.aligned.kind::f8f6f4.m16n8k32.row.col.f32.e2m3.e2m1.f32 … mma.sync.aligned.kind::f8f6f4.sp::ordered_metadata.m16n8k64.row.`

- [mma 指令的修饰与格式（3）](mma-source-forms-3.md)　`mma.sync.aligned.kind::mxf4nvf4.block_scale.scale_vec::2X.m16n8k … mma.sync.aligned.m16n8k16.row.col.s32.u8.s8.s32.satfinite`

- [mma 指令的修饰与格式（4）](mma-source-forms-4.md)　`mma.sync.aligned.m16n8k16.row.col.s32.u8.u8.s32 … mma.sync.aligned.m8n8k32.row.col.satfinite.s32.s4.u4.s32`

- [mma 指令的修饰与格式（5）](mma-source-forms-5.md)　`mma.sync.aligned.m8n8k32.row.col.satfinite.s32.u4.s4.s32 … mma.sync.aligned.m8n8k4.row.row.f32.f16.f16.f32`

- [movmatrix 指令的修饰与格式](movmatrix-source-forms.md)　`movmatrix.sync.aligned.m8n8.trans.b16`

- [prmt 指令的修饰与格式](prmt-source-forms.md)　`prmt.b32 … prmt.b32.rc8`

- [red 指令的修饰与格式](red-source-forms.md)　`red.async.relaxed.cluster.shared::cluster.mbarrier::complete_tx: … red.release.sys.global.or.b64`

- [redux 指令的修饰与格式](redux-source-forms.md)　`redux.sync.add.s32 … redux.sync.min.u32`

- [setmaxnreg 指令的修饰与格式](setmaxnreg-source-forms.md)　`setmaxnreg.dec.sync.aligned.u32 … setmaxnreg.inc.sync.aligned.u32`

- [shfl 指令的修饰与格式](shfl-source-forms.md)　`shfl.sync.bfly.b32 … shfl.sync.up.b32`

- [tcgen05 指令的修饰与格式（1）](tcgen05-source-forms-1.md)　`tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32 … tcgen05.ld.red.sync.aligned.16x32bx2.x2.u32.max`

- [tcgen05 指令的修饰与格式（2）](tcgen05-source-forms-2.md)　`tcgen05.ld.red.sync.aligned.16x32bx2.x2.u32.min … tcgen05.ld.red.sync.aligned.32x32b.x4.f32.min`

- [tcgen05 指令的修饰与格式（3）](tcgen05-source-forms-3.md)　`tcgen05.ld.red.sync.aligned.32x32b.x4.f32.min.abs … tcgen05.ld.sync.aligned.16x64b.x2.b32`

- [tcgen05 指令的修饰与格式（4）](tcgen05-source-forms-4.md)　`tcgen05.ld.sync.aligned.16x64b.x2.pack::16b.b32 … tcgen05.mma.cta_group::1.kind::tf32`

- [tcgen05 指令的修饰与格式（5）](tcgen05-source-forms-5.md)　`tcgen05.mma.cta_group::2.kind::f16 … tcgen05.mma.ws.cta_group::1.kind::f16.collector::b1::fill`

- [tcgen05 指令的修饰与格式（6）](tcgen05-source-forms-6.md)　`tcgen05.mma.ws.cta_group::1.kind::f16.collector::b1::lastuse … tcgen05.st.sync.aligned.16x128b.x32.b32`

- [tcgen05 指令的修饰与格式（7）](tcgen05-source-forms-7.md)　`tcgen05.st.sync.aligned.16x128b.x32.unpack::16b.b32 … tcgen05.wait::st.sync.aligned`

- [tensormap 指令的修饰与格式](tensormap-source-forms.md)　`tensormap.cp_fenceproxy.global.shared::cta.tensormap::generic.re … tensormap.replace.tile.swizzle_mode.shared::cta.b1024.b32`

- [vote 指令的修饰与格式](vote-source-forms.md)　`vote.ballot.sync.b32`

- [wgmma 指令的修饰与格式（1）](wgmma-source-forms-1.md)　`wgmma.commit_group … wgmma.mma_async.sp.sync.aligned.m64n136k32.f16.f16.f16`

- [wgmma 指令的修饰与格式（2）](wgmma-source-forms-2.md)　`wgmma.mma_async.sp.sync.aligned.m64n136k32.f32.bf16.bf16 … wgmma.mma_async.sp.sync.aligned.m64n168k64.f16.e5m2.e5m2`

- [wgmma 指令的修饰与格式（3）](wgmma-source-forms-3.md)　`wgmma.mma_async.sp.sync.aligned.m64n168k64.f32.e4m3.e4m3 … wgmma.mma_async.sp.sync.aligned.m64n192k64.s32.s8.s8.satfinite`

- [wgmma 指令的修饰与格式（4）](wgmma-source-forms-4.md)　`wgmma.mma_async.sp.sync.aligned.m64n192k64.s32.s8.u8 … wgmma.mma_async.sp.sync.aligned.m64n224k64.s32.u8.u8.satfinite`

- [wgmma 指令的修饰与格式（5）](wgmma-source-forms-5.md)　`wgmma.mma_async.sp.sync.aligned.m64n232k16.f32.tf32.tf32 … wgmma.mma_async.sp.sync.aligned.m64n256k64.f16.e4m3.e5m2`

- [wgmma 指令的修饰与格式（6）](wgmma-source-forms-6.md)　`wgmma.mma_async.sp.sync.aligned.m64n256k64.f16.e5m2.e4m3 … wgmma.mma_async.sp.sync.aligned.m64n56k32.f32.f16.f16`

- [wgmma 指令的修饰与格式（7）](wgmma-source-forms-7.md)　`wgmma.mma_async.sp.sync.aligned.m64n56k64.f16.e4m3.e4m3 … wgmma.mma_async.sp.sync.aligned.m64n88k64.f32.e4m3.e5m2`

- [wgmma 指令的修饰与格式（8）](wgmma-source-forms-8.md)　`wgmma.mma_async.sp.sync.aligned.m64n88k64.f32.e5m2.e4m3 … wgmma.mma_async.sync.aligned.m64n112k32.s32.s8.u8.satfinite`

- [wgmma 指令的修饰与格式（9）](wgmma-source-forms-9.md)　`wgmma.mma_async.sync.aligned.m64n112k32.s32.u8.s8 … wgmma.mma_async.sync.aligned.m64n152k16.f16.f16.f16`

- [wgmma 指令的修饰与格式（10）](wgmma-source-forms-10.md)　`wgmma.mma_async.sync.aligned.m64n152k16.f32.bf16.bf16 … wgmma.mma_async.sync.aligned.m64n176k32.f16.e5m2.e5m2`

- [wgmma 指令的修饰与格式（11）](wgmma-source-forms-11.md)　`wgmma.mma_async.sync.aligned.m64n176k32.f32.e4m3.e4m3 … wgmma.mma_async.sync.aligned.m64n208k32.s32.s8.s8.satfinite`

- [wgmma 指令的修饰与格式（12）](wgmma-source-forms-12.md)　`wgmma.mma_async.sync.aligned.m64n208k32.s32.s8.u8 … wgmma.mma_async.sync.aligned.m64n240k32.s32.u8.u8.satfinite`

- [wgmma 指令的修饰与格式（13）](wgmma-source-forms-13.md)　`wgmma.mma_async.sync.aligned.m64n240k8.f32.tf32.tf32 … wgmma.mma_async.sync.aligned.m64n32k32.s32.u8.s8.satfinite`

- [wgmma 指令的修饰与格式（14）](wgmma-source-forms-14.md)　`wgmma.mma_async.sync.aligned.m64n32k32.s32.u8.u8 … wgmma.mma_async.sync.aligned.m64n72k16.f32.f16.f16`

- [wgmma 指令的修饰与格式（15）](wgmma-source-forms-15.md)　`wgmma.mma_async.sync.aligned.m64n72k32.f16.e4m3.e4m3 … wgmma.mma_async.sync.aligned.m64n96k32.f32.e4m3.e5m2`

- [wgmma 指令的修饰与格式（16）](wgmma-source-forms-16.md)　`wgmma.mma_async.sync.aligned.m64n96k32.f32.e5m2.e4m3 … wgmma.wait_group.sync.aligned`

[返回从 PTX 的操作数和作用域查一次调用 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)
