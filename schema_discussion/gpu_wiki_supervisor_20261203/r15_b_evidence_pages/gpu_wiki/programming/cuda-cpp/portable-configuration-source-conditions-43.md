# PORTABLE · 内核配置如何取值（43）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-683dfe4474a8e"></a> `ConvTestbed`。缩放项 `IsPerChannelScaleEnabled` 取 `cutlass::epilogue::collective::detail::IsThreadEpilogueOpWithPerChannelScaled<FusionOp>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L175)

<a id="rule-5a1a746845a39"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L113)

<a id="rule-fca4fe3c7a5ad"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L113)

<a id="rule-96a675bb6cb59"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L113)

<a id="rule-94bdfea9b41dd"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMmaM` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L113)

<a id="rule-9933fe4d35e49"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L114)

<a id="rule-2d42526fe753d"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L114)

<a id="rule-8356e37eef0a7"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L114)

<a id="rule-de951041c6abc"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMmaN` 取 `cute::ceil_div(WarpsInMma, WarpsInMmaM)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L114)

<a id="rule-09785d2a2f05b"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename ConvKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L112)

<a id="rule-336109010831c"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename ConvKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L112)

<a id="rule-c29ec06647510"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename ConvKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L112)

<a id="rule-336188689fd00"></a> `ConvUniversalAdapter`。warp 数 `WarpsInMma` 取 `cute::max(4, CUTE_STATIC_V(cute::size(typename ConvKernel::TiledMma{})) / 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L112)

<a id="rule-fd98ae0c15a36"></a> `ConvUniversalAdapter`。流水级数 `kStages` 取 `CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L121)

<a id="rule-b91f11db0428e"></a> `ConvUniversalAdapter`。流水级数 `kStages` 取 `CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L121)

<a id="rule-be914f4198c02"></a> `ConvUniversalAdapter`。流水级数 `kStages` 取 `CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L121)

<a id="rule-ae5f1f4a37747"></a> `ConvUniversalAdapter`。流水级数 `kStages` 取 `CollectiveMainloop::DispatchPolicy::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/conv_universal_adapter.hpp#L121)

<a id="rule-533f9551327ca"></a> `CreateConv2dFewChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L742)

<a id="rule-4927d810d6156"></a> `CreateConv2dFewChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L742)

<a id="rule-5a9e737251b00"></a> `CreateConv2dFewChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L742)

<a id="rule-ca8216efe1c84"></a> `CreateConv2dFewChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L742)

<a id="rule-50fca4518eaf4"></a> `CreateConv2dFewChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L727)

<a id="rule-3686597854afd"></a> `CreateConv2dFewChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L742)

<a id="rule-eac012e97709f"></a> `CreateConv2dFewChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L742)

<a id="rule-5f3fb7b67f469"></a> `CreateConv2dFixedChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L695)

<a id="rule-6e4591c62c2b6"></a> `CreateConv2dFixedChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L695)

<a id="rule-7de7e19193f7e"></a> `CreateConv2dFixedChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L695)

<a id="rule-bc2fa248fc520"></a> `CreateConv2dFixedChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L695)

<a id="rule-bd1eb862f153a"></a> `CreateConv2dFixedChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L680)

<a id="rule-8de7a6d85e147"></a> `CreateConv2dFixedChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L695)

<a id="rule-e8aeef5794152"></a> `CreateConv2dFixedChannelsOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L695)

<a id="rule-578bbcf80c509"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L586)

<a id="rule-8c8ad58c13f9d"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L586)

<a id="rule-856de9554f128"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L586)

<a id="rule-37922f6d7dece"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L586)

<a id="rule-2bf8a82c2a2fc"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L571)

<a id="rule-35b7fce4c05e1"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L586)

<a id="rule-b19177fb751eb"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L586)

<a id="rule-6e6837d5833d2"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L587)

<a id="rule-c06f926ceadc9"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L587)

<a id="rule-66f9fb2a05ddc"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L587)

<a id="rule-cfec441ea534c"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L587)

<a id="rule-19f0270ec0fd6"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L572)

<a id="rule-22901028c9292"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L587)

<a id="rule-57c9fd2ec20d8"></a> `CreateConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L587)

<a id="rule-520ec059a156f"></a> `CreateConv3dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L787)

<a id="rule-fc2a7958ebc46"></a> `CreateConv3dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L787)

<a id="rule-398f7fa42061b"></a> `CreateConv3dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L787)

<a id="rule-e38c8afc521ce"></a> `CreateConv3dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L787)

<a id="rule-062f18d7e9db6"></a> `CreateConv3dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L772)

<a id="rule-f8cd14c4c0de2"></a> `CreateConv3dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L787)

<a id="rule-24106adca7b2c"></a> `CreateConv3dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L787)

<a id="rule-d4a0447ab25a4"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L860)

<a id="rule-0924414f6e52f"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L860)

<a id="rule-ef3ead248d59b"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L860)

<a id="rule-79b885ad7afe3"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L860)

<a id="rule-6535cda207b46"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L845)

<a id="rule-7907afbbdfb32"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L860)

<a id="rule-2f87c2c10ce9c"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L860)

<a id="rule-482083550f517"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L861)

<a id="rule-9d25f225cd3c1"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L861)

<a id="rule-1f97038347295"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L861)

<a id="rule-6c142419040a7"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L861)

<a id="rule-26a76816971c9"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L846)

<a id="rule-785e91ff499d8"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L861)

<a id="rule-c01727857c364"></a> `CreateDepthwiseConv2dOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L861)

<a id="rule-83b076d3bc6c4"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L404)

<a id="rule-40e95f0b2cf91"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L404)

<a id="rule-47b396ac47c8f"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L404)

<a id="rule-e599c03b0f3f5"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L404)

<a id="rule-58481511357c6"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L389)

<a id="rule-9c8cd973fb422"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L404)

<a id="rule-6ba9e5ca60f2d"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。tile 配置 `tile_descriptions` 取 `[tile_descriptions[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L404)

<a id="rule-14b0be485722e"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L405)

<a id="rule-0c2d84d815241"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L405)

<a id="rule-fb3302efff984"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L405)

<a id="rule-8eac0db26061f"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L405)

<a id="rule-fa0403a513e1e"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L390)

<a id="rule-6cb1011dbfe23"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L405)

<a id="rule-eb41d09fe444f"></a> `CreateGemmGroupedOperator`。分支 `manifest.kernel_filter == ''`。对齐要求 `alignment_constraints` 取 `[alignment_constraints[0]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L405)

<a id="rule-4350cbb5eba45"></a> `CreateGemmOperator`。对齐要求 `alignment_a` 取 `alignment if isinstance(alignment, int) else alignment[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L164)

<a id="rule-6415b7060dff2"></a> `CreateGemmOperator`。对齐要求 `alignment_a` 取 `alignment if isinstance(alignment, int) else alignment[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L164)

<a id="rule-e8d969b0eaae5"></a> `CreateGemmOperator`。对齐要求 `alignment_a` 取 `alignment if isinstance(alignment, int) else alignment[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L164)

<a id="rule-29cd6413c61a3"></a> `CreateGemmOperator`。对齐要求 `alignment_a` 取 `alignment if isinstance(alignment, int) else alignment[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L164)

<a id="rule-f5dba6ca0c905"></a> `CreateGemmOperator`。对齐要求 `alignment_a` 取 `alignment if isinstance(alignment, int) else alignment[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L159)

<a id="rule-1fe066c2130e7"></a> `CreateGemmOperator`。对齐要求 `alignment_a` 取 `alignment if isinstance(alignment, int) else alignment[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L164)

<a id="rule-c98458c2d4340"></a> `CreateGemmOperator`。对齐要求 `alignment_a` 取 `alignment if isinstance(alignment, int) else alignment[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L164)

<a id="rule-9ba58c02ba314"></a> `CreateGemmOperator`。对齐要求 `alignment_b` 取 `alignment if isinstance(alignment, int) else alignment[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L165)

<a id="rule-cc943ea866f4a"></a> `CreateGemmOperator`。对齐要求 `alignment_b` 取 `alignment if isinstance(alignment, int) else alignment[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L165)

<a id="rule-8240c8a7402b4"></a> `CreateGemmOperator`。对齐要求 `alignment_b` 取 `alignment if isinstance(alignment, int) else alignment[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L165)

<a id="rule-fe8fc54693b77"></a> `CreateGemmOperator`。对齐要求 `alignment_b` 取 `alignment if isinstance(alignment, int) else alignment[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L165)

<a id="rule-78b3d88118d85"></a> `CreateGemmOperator`。对齐要求 `alignment_b` 取 `alignment if isinstance(alignment, int) else alignment[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L160)

<a id="rule-2d288b2111b41"></a> `CreateGemmOperator`。对齐要求 `alignment_b` 取 `alignment if isinstance(alignment, int) else alignment[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L165)

<a id="rule-ff2f4b4525406"></a> `CreateGemmOperator`。对齐要求 `alignment_b` 取 `alignment if isinstance(alignment, int) else alignment[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L165)

<a id="rule-02774908ff58d"></a> `CreateGemmOperator`。对齐要求 `alignment_c` 取 `min(8, alignment_a) if isinstance(alignment, int) else alignment[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L166)

<a id="rule-5cacc183c0175"></a> `CreateGemmOperator`。对齐要求 `alignment_c` 取 `min(8, alignment_a) if isinstance(alignment, int) else alignment[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L166)

<a id="rule-8ab01a311b2d4"></a> `CreateGemmOperator`。对齐要求 `alignment_c` 取 `min(8, alignment_a) if isinstance(alignment, int) else alignment[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L166)

<a id="rule-8f40a3a9363e9"></a> `CreateGemmOperator`。对齐要求 `alignment_c` 取 `min(8, alignment_a) if isinstance(alignment, int) else alignment[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L166)

<a id="rule-94255212207c9"></a> `CreateGemmOperator`。对齐要求 `alignment_c` 取 `min(8, alignment_a) if isinstance(alignment, int) else alignment[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L161)

<a id="rule-5819de569fc99"></a> `CreateGemmOperator`。对齐要求 `alignment_c` 取 `min(8, alignment_a) if isinstance(alignment, int) else alignment[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L166)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
