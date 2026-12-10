# SM100 collective · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-871285a8034ce5"></a> **`::check_input_datatypes`**。

<a id="type-871285a8034ce5-629ea7"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L169)

<a id="type-871285a8034ce5-21115f"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L170)

<a id="type-58815dfac7872e"></a> **`::cute::tuple<Load2TransformPipelineState, KTileIterator> load`**。

<a id="type-58815dfac7872e-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L481)

<a id="type-47c2030455f58b"></a> **`::cute::tuple<Load2TransformPipelineState, KTileIterator> load`**。

<a id="type-47c2030455f58b-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L479)

<a id="type-18e10b6325ec21"></a> **`::cute::tuple<Load2TransformPipelineState, KTileIterator> load`**。

<a id="type-18e10b6325ec21-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L482)

<a id="type-eaa53642a6a42b"></a> **`::cute::tuple<Load2TransformPipelineState, KTileIterator> load`**。

<a id="type-eaa53642a6a42b-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L484)

<a id="type-b82fe30622ea5e"></a> **`::load`**。

<a id="type-b82fe30622ea5e-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L508)

<a id="type-dfb6b65a5df86e"></a> **`::load`**。

<a id="type-dfb6b65a5df86e-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L637)

<a id="type-ee4b140ea6b250"></a> **`::load`**。

<a id="type-ee4b140ea6b250-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L513)

<a id="type-be1d50f7af5599"></a> **`::load`**。

<a id="type-be1d50f7af5599-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L514)

<a id="type-7d08d2ff6d7860"></a> **`::load`**。

<a id="type-7d08d2ff6d7860-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L511)

<a id="type-cbb39707de041d"></a> **`::load`**。

<a id="type-cbb39707de041d-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L927)

<a id="type-cc58ecf88900fa"></a> **`::load`**。

<a id="type-cc58ecf88900fa-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L652)

<a id="type-0b5c651eae4641"></a> **`::load`**。

<a id="type-0b5c651eae4641-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L668)

<a id="type-56256a5ac17d3b"></a> **`::load`**。

<a id="type-56256a5ac17d3b-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L523)

<a id="type-bbfc0a0192bfe8"></a> **`::load`**。

<a id="type-bbfc0a0192bfe8-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L722)

<a id="type-8854f56b23606d"></a> **`::load`**。

<a id="type-8854f56b23606d-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L506)

<a id="type-35d1714ec09ddd"></a> **`::load`**。

<a id="type-35d1714ec09ddd-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L506)

<a id="type-20334eb1e8c71e"></a> **`::load`**。

<a id="type-20334eb1e8c71e-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L706)

<a id="type-e28bfa6c9e5902"></a> **`::load`**。

<a id="type-e28bfa6c9e5902-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L507)

<a id="type-2a61ce2a941d7c"></a> **`::load`**。

<a id="type-2a61ce2a941d7c-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L516)

<a id="type-dc9e53a026bca7"></a> **`::load`**。

<a id="type-dc9e53a026bca7-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L725)

<a id="type-57b235c171ad6d"></a> **`::load`**。

<a id="type-57b235c171ad6d-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L893)

<a id="type-d1cb5565058f9b"></a> **`::load`**。

<a id="type-d1cb5565058f9b-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L509)

<a id="type-0506c2203ef277"></a> **`::load`**。

<a id="type-0506c2203ef277-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L913)

<a id="type-45465a73231504"></a> **`::load`**。

<a id="type-45465a73231504-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L637)

<a id="type-240fbfaea06abe"></a> **`::load`**。

<a id="type-240fbfaea06abe-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L943)

<a id="type-0408cbeaa42425"></a> **`::load`**。

<a id="type-0408cbeaa42425-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L910)

<a id="type-27565151496e3c"></a> **`::load`**。

<a id="type-27565151496e3c-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L506)

<a id="type-249a7da28af0d7"></a> **`::load`**。

<a id="type-249a7da28af0d7-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L640)

<a id="type-c41e92978f6684"></a> **`::load`**。

<a id="type-c41e92978f6684-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L910)

<a id="type-d37e5569f9af16"></a> **`::load`**。

<a id="type-d37e5569f9af16-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L509)

<a id="type-8550a493ddc2f1"></a> **`::load`**。

<a id="type-8550a493ddc2f1-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L613)

<a id="type-28b63f4d8de234"></a> **`::load`**。

<a id="type-28b63f4d8de234-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L946)

<a id="type-de3e883c8cb6ab"></a> **`::load`**。

<a id="type-de3e883c8cb6ab-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L673)

<a id="type-b1db7d675fc23c"></a> **`::load`**。

<a id="type-b1db7d675fc23c-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L508)

<a id="type-373042ef65bfc1"></a> **`::load`**。

<a id="type-373042ef65bfc1-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L655)

<a id="type-bcf46d33382201"></a> **`::load`**。

<a id="type-bcf46d33382201-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L722)

<a id="type-85169ff04a1e46"></a> **`::load`**。

<a id="type-85169ff04a1e46-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L639)

<a id="type-717cc53ac876fe"></a> **`::load`**。

<a id="type-717cc53ac876fe-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L526)

<a id="type-b9dcb8559688ec"></a> **`::load`**。

<a id="type-b9dcb8559688ec-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L652)

<a id="type-56c976f88883a1"></a> **`::load`**。

<a id="type-56c976f88883a1-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L943)

<a id="type-a6c7be1cbe4332"></a> **`::load_A`**。

<a id="type-a6c7be1cbe4332-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L768)

<a id="type-1172e12780f89e"></a> **`::load_A`**。

<a id="type-1172e12780f89e-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L771)

<a id="type-19a8e7588d7f7a"></a> **`::load_A`**。

<a id="type-19a8e7588d7f7a-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L768)

<a id="type-da49ce6edaa0ec"></a> **`::load_A`**。

<a id="type-da49ce6edaa0ec-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L768)

<a id="type-f77b1f0a6399d5"></a> **`::load_B`**。

<a id="type-f77b1f0a6399d5-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L849)

<a id="type-d98e2da79f5680"></a> **`::load_B`**。

<a id="type-d98e2da79f5680-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L852)

<a id="type-dc11af03bc5c77"></a> **`::load_B`**。

<a id="type-dc11af03bc5c77-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L849)

<a id="type-f64f61ec66a974"></a> **`::load_B`**。

<a id="type-f64f61ec66a974-54eeec"></a> 同步对象 `BarrierType` 随 `Load2TransformPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L849)

<a id="type-487ea9a86fdbf9"></a> **`::load_ab`**。

<a id="type-487ea9a86fdbf9-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L842)

<a id="type-b83529f774094c"></a> **`::load_ab`**。

<a id="type-b83529f774094c-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L845)

<a id="type-08de947ff3b6fd"></a> **`::load_ab`**。

<a id="type-08de947ff3b6fd-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L842)

<a id="type-391063fd02cb97"></a> **`::load_tma`**。

<a id="type-391063fd02cb97-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L760)

<a id="type-93b79e2232ad0b"></a> **`::load_tma`**。

<a id="type-93b79e2232ad0b-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L534)

<a id="type-fcb1a7dd233f62"></a> **`::load_tma`**。

<a id="type-fcb1a7dd233f62-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L769)

<a id="type-51ef7d784852df"></a> **`::load_tma`**。

<a id="type-51ef7d784852df-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L760)

<a id="type-a58c1dd1f5ef1d"></a> **`::load_tma`**。

<a id="type-a58c1dd1f5ef1d-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L537)

<a id="type-e72eb7f5810d4f"></a> **`::load_tma`**。

<a id="type-e72eb7f5810d4f-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L544)

<a id="type-00335563e5ff5b"></a> **`::load_tma`**。

<a id="type-00335563e5ff5b-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L763)

<a id="type-74a505092838cb"></a> **`::load_tma`**。

<a id="type-74a505092838cb-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L532)

<a id="type-d6d68720f68c26"></a> **`::load_tma`**。

<a id="type-d6d68720f68c26-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L534)

<a id="type-0216ed55cf3e3f"></a> **`::load_tma`**。

<a id="type-0216ed55cf3e3f-5ec792"></a> 同步对象 `BarrierType` 随 `MainloopPipelineTMA` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L791)

<a id="type-7bb0a6f646f787"></a> **`::mma`**。

<a id="type-7bb0a6f646f787-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L801)

<a id="type-7bb0a6f646f787-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L802)

<a id="type-0ef9569b082591"></a> **`::mma`**。

<a id="type-0ef9569b082591-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L806)

<a id="type-0ef9569b082591-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L807)

<a id="type-d41e9f61a45eab"></a> **`::mma`**。

<a id="type-d41e9f61a45eab-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L802)

<a id="type-d41e9f61a45eab-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L803)

<a id="type-f648435df3fd35"></a> **`::mma`**。

<a id="type-f648435df3fd35-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L799)

<a id="type-f648435df3fd35-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L800)

<a id="type-7d3a346f0b1407"></a> **`::mma`**。

<a id="type-7d3a346f0b1407-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L857)

<a id="type-7d3a346f0b1407-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L858)

<a id="type-18ae7f910643ab"></a> **`::mma`**。

<a id="type-18ae7f910643ab-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L794)

<a id="type-18ae7f910643ab-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L795)

<a id="type-00a111755640cc"></a> **`::mma`**。

<a id="type-00a111755640cc-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L794)

<a id="type-00a111755640cc-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L795)

<a id="type-1aeea45e2c95dd"></a> **`::mma`**。

<a id="type-1aeea45e2c95dd-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L795)

<a id="type-1aeea45e2c95dd-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L796)

<a id="type-a492f6255145a5"></a> **`::mma`**。

<a id="type-a492f6255145a5-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L809)

<a id="type-a492f6255145a5-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L810)

<a id="type-f3f3998f4f8bf5"></a> **`::mma`**。

<a id="type-f3f3998f4f8bf5-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L837)

<a id="type-f3f3998f4f8bf5-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L838)

<a id="type-b6043f43c0fbe5"></a> **`::mma`**。

<a id="type-b6043f43c0fbe5-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L834)

<a id="type-b6043f43c0fbe5-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L835)

<a id="type-20ea8e570b4359"></a> **`::mma`**。

<a id="type-20ea8e570b4359-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L802)

<a id="type-20ea8e570b4359-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L803)

<a id="type-b8bae6ed5a3fba"></a> **`::mma`**。

<a id="type-b8bae6ed5a3fba-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L801)

<a id="type-b8bae6ed5a3fba-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L802)

[返回SM100 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
