# HOPPER · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5fd07ed162f58"></a> `55_hopper_int4_bf16_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L120)

<a id="rule-349aeda2561a8"></a> `55_hopper_int4_bf16_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L139)

<a id="rule-d2a3160c5f7ed"></a> `55_hopper_int4_fp8_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L124)

<a id="rule-dca5edbaf5473"></a> `55_hopper_int4_fp8_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L132)

<a id="rule-cb56083da7c77"></a> `55_hopper_int4_fp8_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L124)

<a id="rule-b8eacb07ef852"></a> `55_hopper_int4_fp8_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L124)

<a id="rule-a82b675cd05e4"></a> `55_hopper_mixed_dtype_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L117)

<a id="rule-a2b42139b1a60"></a> `55_hopper_mixed_dtype_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L117)

<a id="rule-1b847e8b8a24b"></a> `55_hopper_mixed_dtype_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L117)

<a id="rule-ad2fc5ec65792"></a> `69_hopper_int4_bf16_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L94)

<a id="rule-2d592a4642301"></a> `69_hopper_int4_bf16_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L94)

<a id="rule-625500b997a5f"></a> `69_hopper_int4_bf16_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L94)

<a id="rule-310e540215209"></a> `69_hopper_int4_fp8_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L94)

<a id="rule-66d577e725dc5"></a> `69_hopper_int4_fp8_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L94)

<a id="rule-2b1bcec0879ba"></a> `69_hopper_int4_fp8_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L94)

<a id="rule-4649966f91774"></a> `69_hopper_mixed_dtype_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L97)

<a id="rule-c06f8a51ccebe"></a> `69_hopper_mixed_dtype_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L97)

<a id="rule-33fbd6bbda959"></a> `69_hopper_mixed_dtype_grouped_gemm`。几何形状 `TileShapeK` 取 `128 * 8 / sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L97)

<a id="rule-c0a1a85ad39a1"></a> `55_hopper_int4_bf16_gemm`。几何形状 `TileShapeK` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L137)

<a id="rule-26f87f2c6fad8"></a> `flash_fwd_launch_template`。块配置 `kBlockM` 取 `Arch >= 90 ? std::get<0>(kBlockMN_RS_IntraWGOverlap) : std::get<0>(kBlockMN_kNWarps_Stages_RS)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L42)

<a id="rule-02ba73c13353a"></a> `flash_fwd_combine_launch_template`。块配置 `kBlockM` 取 `kBlockK % 128 == 0 ? 8 : (kBlockK % 64 == 0 ? 16 : 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L60)

<a id="rule-0e3f3a0f421d2"></a> `flash_fwd_launch_template`。块配置 `kBlockN` 取 `Arch >= 90 ? std::get<1>(kBlockMN_RS_IntraWGOverlap) : std::get<1>(kBlockMN_kNWarps_Stages_RS)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L43)

<a id="rule-8dac1770d6642"></a> `generate_kernels`。数据类型 `DTYPE_MAP_BWD` 取 `{'fp16': 'cutlass::half_t', 'bf16': 'cutlass::bfloat16_t'}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/generate_kernels.py#L26)

<a id="rule-b965c9a4aa9c4"></a> `generate_kernels`。数据类型 `DTYPE_MAP_FWD_SM8x` 取 `{'fp16': 'cutlass::half_t', 'bf16': 'cutlass::bfloat16_t'}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/generate_kernels.py#L21)

<a id="rule-49d1755473244"></a> `generate_kernels`。数据类型 `DTYPE_MAP` 取 `{'fp16': 'cutlass::half_t', 'bf16': 'cutlass::bfloat16_t', 'e4m3': 'cutlass::float_e4m3_t'}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/generate_kernels.py#L15)

<a id="rule-3f1c0f36f733f"></a> `benchmark_attn`。数据类型 `dtype_gen` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_attn.py#L221)

<a id="rule-1a681ed7836dd"></a> `flash_bwd_launch_template`。流水级数 `Stages_dS` 取 `Arch >= 90 ? Stages_dS_or_QSm80 : 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L81)

<a id="rule-167ab71812095"></a> `flash_bwd_launch_template`。流水级数 `Stages` 取 `Arch >= 90 ? 2 : Stages_dS_or_QSm80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L80)

<a id="rule-df553ef5f3f03"></a> `flash_fwd_launch_template`。流水级数 `kStages` 取 `Arch >= 90 ? 2 : std::get<3>(kBlockMN_kNWarps_Stages_RS)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L47)

<a id="rule-cdee0dcb8e6b1"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/cooperative_gemm.cu#L47)

<a id="rule-55bc74cf22253"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/cooperative_gemm.cu#L123)

<a id="rule-0bc9a657a3f05"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/cooperative_gemm.cu#L47)

<a id="rule-bb9421ba1f9c1"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/cooperative_gemm.cu#L123)

<a id="rule-b3a8a41914264"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/cooperative_gemm.cu#L47)

<a id="rule-dc677ce68cf17"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/cooperative_gemm.cu#L83)

<a id="rule-d211f83e6fff7"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/cooperative_gemm.cu#L83)

<a id="rule-90c0ef29f9dd4"></a> `cooperative_gemm`。线程布局 `thread_block_size` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/cooperative_gemm.cu#L83)

<a id="rule-240b5ec36f55a"></a> `flash_fwd_launch_template`。线程数 `NumProducerThreads` 取 `Arch >= 90 ? CollectiveMainloop::NumProducerThreads : CollectiveMainloop::NumMmaThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L60)

<a id="rule-e7cf1563c983e"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L130)

<a id="rule-3c51a17a6eca7"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L124)

<a id="rule-0203cdfe29d24"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L124)

<a id="rule-e2f5fa048f35b"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L138)

<a id="rule-1e24fce97cf3f"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L138)

<a id="rule-69a10574e1034"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L140)

<a id="rule-a2c99863974fc"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleGranularityK` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L140)

<a id="rule-59000d971d1fb"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L128)

<a id="rule-3cd4f755c2be8"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L122)

<a id="rule-405e5430dcdf3"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L122)

<a id="rule-180b32afd7a27"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L136)

<a id="rule-8d914fb8289ca"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L136)

<a id="rule-9920605b2811e"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L138)

<a id="rule-fce4dc9fe7875"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleGranularityM` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L138)

<a id="rule-0c92c5daeed32"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L129)

<a id="rule-79c4d82ed62fe"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L123)

<a id="rule-cb2903cea9ac0"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L123)

<a id="rule-ca970787fdb33"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L137)

<a id="rule-c408615184ec4"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L137)

<a id="rule-3be0b30d46401"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L139)

<a id="rule-1ed36965c4b69"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L139)

<a id="rule-0b79072d54b9d"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L132)

<a id="rule-071fcd1a44d9f"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L126)

<a id="rule-017da54d6b21e"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L126)

<a id="rule-dfd5c8d402ca6"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L140)

<a id="rule-30f0c9207c117"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L140)

<a id="rule-2c956459d36b2"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L141)

<a id="rule-76b836394f8f0"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L141)

<a id="rule-41d7fd613cb0a"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L133)

<a id="rule-1b612b687c0ef"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L127)

<a id="rule-1a5fa65f129b8"></a> `67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L127)

<a id="rule-b110f6fc3dade"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L141)

<a id="rule-78ba9d9d4bfa3"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L141)

<a id="rule-efd6071b275b0"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L142)

<a id="rule-fc6568a109e79"></a> `68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L142)

<a id="rule-38de2b98ad5ab"></a> `69_hopper_mixed_dtype_grouped_gemm`。缩放项 `scale_k` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L285)

<a id="rule-e64b57664b1d7"></a> `69_hopper_mixed_dtype_grouped_gemm`。缩放项 `scale_k` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L558)

<a id="rule-b5e6c5a25bb8a"></a> `benchmark_flash_attention_fp8`。缩放项 `softmax_scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_flash_attention_fp8.py#L281)

<a id="rule-0cc3d6bf46431"></a> `benchmark_flash_attention_fp8`。分支 `attention_triton is not None`。缩放项 `scale` 取 `1 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_flash_attention_fp8.py#L263)

<a id="rule-8d73a3e90972b"></a> `setup`。分支 `not SKIP_CUDA_BUILD`。数据类型 `DTYPE_BWD` 取 `['bf16'] + (['fp16'] if not DISABLE_FP16 else [])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/setup.py#L545)

<a id="rule-08e1963c3f187"></a> `setup`。分支 `not SKIP_CUDA_BUILD`。数据类型 `DTYPE_BWD` 取 `['bf16'] + (['fp16'] if not DISABLE_FP16 else [])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/hopper/setup.py#L528)

<a id="rule-0977efb725bd5"></a> `setup`。分支 `not SKIP_CUDA_BUILD`。数据类型 `DTYPE_FWD_SM80` 取 `['bf16'] + (['fp16'] if not DISABLE_FP16 else [])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/setup.py#L542)

<a id="rule-2139e30ce0c45"></a> `setup`。分支 `not SKIP_CUDA_BUILD`。数据类型 `DTYPE_FWD_SM80` 取 `['bf16'] + (['fp16'] if not DISABLE_FP16 else [])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/hopper/setup.py#L525)

<a id="rule-4bb636c76a606"></a> `setup`。分支 `not SKIP_CUDA_BUILD`。数据类型 `DTYPE_FWD_SM90` 取 `['bf16'] + (['fp16'] if not DISABLE_FP16 else []) + (['e4m3'] if not DISABLE_FP8 else [])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/setup.py#L543)

<a id="rule-e5d943c15f2d9"></a> `setup`。分支 `not SKIP_CUDA_BUILD`。数据类型 `DTYPE_FWD_SM90` 取 `['bf16'] + (['fp16'] if not DISABLE_FP16 else []) + (['e4m3'] if not DISABLE_FP8 else [])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/hopper/setup.py#L526)

<a id="rule-899ff854fd10d"></a> `setup`。分支 `not SKIP_CUDA_BUILD`。数据类型 `HALF_DTYPE_FWD_SM90` 取 `['bf16'] + (['fp16'] if not DISABLE_FP16 else [])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/setup.py#L544)

<a id="rule-6835333a635f8"></a> `setup`。分支 `not SKIP_CUDA_BUILD`。数据类型 `HALF_DTYPE_FWD_SM90` 取 `['bf16'] + (['fp16'] if not DISABLE_FP16 else [])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/hopper/setup.py#L527)

<a id="rule-1f6938dc93364"></a> `::BatchMLAPageAttentionHopper`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。tile 配置 `CTA_TILE_KV` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L1257)

<a id="rule-9df7ec8791ddb"></a> `::BatchMLAPageAttentionHopper`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。tile 配置 `CTA_TILE_Q` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L1256)

<a id="rule-dce7a27e3b440"></a> `::BatchMLAPageAttentionHopper`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。流水级数 `NUM_STAGES` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L1255)

<a id="rule-7652cb0406df8"></a> `::BatchMLAPageAttentionHopperKernel`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_D_CKV` 取 `KTraits::NUM_MMA_D_CKV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L797)

<a id="rule-9f32bbe2a708d"></a> `::BatchMLAPageAttentionHopperKernel`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。MMA 组织 `NUM_MMA_KV` 取 `KTraits::NUM_MMA_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L796)

<a id="rule-892ba10f80430"></a> `::BatchMLAPageAttentionHopperKernel`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。tile 配置 `CTA_TILE_KV` 取 `KTraits::CTA_TILE_KV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L800)

<a id="rule-11248c2a24068"></a> `::BatchMLAPageAttentionHopperKernel`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。tile 配置 `CTA_TILE_Q` 取 `KTraits::CTA_TILE_Q`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L799)

<a id="rule-2a528aa54bf3b"></a> `::BatchMLAPageAttentionHopperKernel`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。流水级数 `NUM_STAGES` 取 `KTraits::NUM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L801)

<a id="rule-e48d55ddfc356"></a> `::BatchMLAPageAttentionHopperKernel`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。线程数 `NUM_COPY_THREADS` 取 `KTraits::NUM_COPY_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L802)

<a id="rule-5935e7eac87f4"></a> `::Gett`。块配置 `kBlockM` 取 `cute::get<0>(typename MainloopParams::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L161)

<a id="rule-6778013f8f67a"></a> `::Gett`。块配置 `kBlockM` 取 `cute::get<0>(typename MainloopParams::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L161)

<a id="rule-eef5c67860ff3"></a> `::Gett`。块配置 `kBlockN` 取 `cute::get<1>(typename MainloopParams::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L162)

<a id="rule-3bf051a9bbdf8"></a> `::Gett`。块配置 `kBlockN` 取 `cute::get<1>(typename MainloopParams::TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L162)

<a id="rule-4f05682e9cd16"></a> `::allocate`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。缩放项 `scale_k` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L377)

<a id="rule-234568ff30c7b"></a> `::allocate`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。缩放项 `scale_k` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L344)

[返回HOPPER 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-c81fd6164)
