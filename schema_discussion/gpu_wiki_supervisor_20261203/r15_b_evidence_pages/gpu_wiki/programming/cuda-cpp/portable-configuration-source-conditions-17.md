# PORTABLE · 内核配置如何取值（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-10117d9bab999"></a> `fp8Quantize`。步幅 `columnGroupStride` 取 `kColumnGroup0Size * kRowGroup1Size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp8Quantize.h#L42)

<a id="rule-9a2ea86cb127b"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `indices_stride` 取 `static_cast<int>(indices.stride(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L44)

<a id="rule-900d2546523a2"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `indices_stride` 取 `static_cast<int>(indices.stride(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L98)

<a id="rule-87cffc9e718fd"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `indices_stride` 取 `static_cast<int>(indices.stride(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L139)

<a id="rule-c043e7f58f761"></a> `device_primitives`。步幅 `kLoopStride` 取 `32 * (UNROLL_FACTOR)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L22)

<a id="rule-ba3709a324237"></a> `utils`。步幅 `kLoopStride` 取 `32 * (UNROLL_FACTOR)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L29)

<a id="rule-ee52bd004f9d5"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `logit_stride` 取 `static_cast<int>(logits.stride(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L43)

<a id="rule-9a4cb183e77bf"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `logit_stride` 取 `static_cast<int>(logits.stride(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L97)

<a id="rule-8bfca9abd4e18"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `logit_stride` 取 `static_cast<int>(logits.stride(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L138)

<a id="rule-f5edeff1137e6"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `ovf_stride` 取 `static_cast<int>(cached_overflow.stride(0)) / (4 * n_clusters)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L47)

<a id="rule-8288608bd132a"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `ovf_stride` 取 `static_cast<int>(cached_overflow.stride(0)) / (4 * n_clusters)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L101)

<a id="rule-a6fcc9e450cff"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `ovf_stride` 取 `static_cast<int>(cached_overflow.stride(0)) / (4 * n_clusters)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L141)

<a id="rule-ffc48aa0438d3"></a> `flashinfer_fast_topk_clusters_binding`。步幅 `page_table_stride` 取 `static_cast<int>(page_table.stride(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/flashinfer_fast_topk_clusters_binding.cu#L99)

<a id="rule-9c777c7edd196"></a> `fp4Op`。步幅 `rowGroup0Stride` 取 `kColumnGroup0Size * rowGroup1Stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp4Op.cpp#L124)

<a id="rule-ddfdff3d105a0"></a> `fp8Quantize`。步幅 `rowGroup0Stride` 取 `kColumnGroup0Size * rowGroup1Stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp8Quantize.h#L48)

<a id="rule-72895343e0f16"></a> `fp4Op`。步幅 `rowGroup1Stride` 取 `kColumnGroup0Size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp4Op.cpp#L123)

<a id="rule-dca55ba8d20c5"></a> `fp8Quantize`。步幅 `rowGroup1Stride` 取 `kColumnGroup0Size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp8Quantize.h#L47)

<a id="rule-51f02a1ca5378"></a> `strided_iterator`。步幅 `stride` 取 `sizeof(pair) / sizeof(double)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/strided_iterator.cu#L72)

<a id="rule-f648bd81da7aa"></a> `_bench`。注意力头配置 `MAX_FFPA_BENCHMARK_HEAD_DIM` 取 `1024`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L93)

<a id="rule-6f7124ba1c6a1"></a> `_bench`。注意力头配置 `MIN_BENCHMARK_HEAD_DIM` 取 `64`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L92)

<a id="rule-46c4aa14048e3"></a> `ampere_gemm_universal_streamk_broadcast`。流水级数 `EVTEpilogueStages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L127)

<a id="rule-3547ab8e73cdd"></a> `ampere_gemm_universal_streamk_broadcast`。流水级数 `EVTEpilogueStages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L127)

<a id="rule-16723ad20b164"></a> `la_decode`。流水级数 `NUM_STAGES_BIG` 取 `3`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L62)

<a id="rule-6767363855e5a"></a> `gdn_decode_nontranspose`。流水级数 `NUM_STAGES_NT` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L40)

<a id="rule-4603528bf6e79"></a> `la_decode`。流水级数 `NUM_STAGES_SMALL` 取 `3`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L61)

<a id="rule-79cb2287ece9d"></a> `utils`。流水级数 `NUM_STAGES_SMEM` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L332)

<a id="rule-7f681b42f6a82"></a> `utils`。流水级数 `NUM_STAGES_SMEM` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L329)

<a id="rule-bd66d09d3564c"></a> `kda_decode`。流水级数 `NUM_STAGES` 取 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L51)

<a id="rule-6baee6c62147c"></a> `gdn_decode_pretranspose`。流水级数 `NUM_STAGES` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L38)

<a id="rule-1377e16458fbc"></a> `ampere_sparse_tensorop_gemm_with_visitor`。流水级数 `NumEVTEpilogueStages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L102)

<a id="rule-610ada54487c3"></a> `ampere_sparse_tensorop_gemm_with_visitor`。流水级数 `NumEVTEpilogueStages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L102)

<a id="rule-cffcb74062971"></a> `volta_tensorop_gemm`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L179)

<a id="rule-e42d1d487e35d"></a> `volta_tensorop_gemm`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L179)

<a id="rule-d2560ad25e52e"></a> `volta_tensorop_gemm`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L179)

<a id="rule-f4b747660204d"></a> `turing_tensorop_gemm`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L177)

<a id="rule-2b887f6cf0fba"></a> `turing_tensorop_gemm`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L177)

<a id="rule-c46b5edbf9760"></a> `turing_tensorop_gemm`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L177)

<a id="rule-2a124a3ef40f1"></a> `turing_tensorop_conv2dfprop`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L177)

<a id="rule-5ca72052afc17"></a> `turing_tensorop_conv2dfprop`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L177)

<a id="rule-d8f95fc788f08"></a> `turing_tensorop_conv2dfprop`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L177)

<a id="rule-1a8cf16c3e0ed"></a> `gemm_bias_relu`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L105)

<a id="rule-a2aa69313a537"></a> `gemm_bias_relu`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L105)

<a id="rule-6c34e0721c7d5"></a> `quaternion_conv`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L85)

<a id="rule-7b37ce028b75d"></a> `quaternion_conv`。流水级数 `NumStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L85)

<a id="rule-c87846fea6fef"></a> `ampere_sparse_tensorop_gemm`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L100)

<a id="rule-d92c99748a16b"></a> `ampere_sparse_tensorop_gemm`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm.cu#L100)

<a id="rule-3b51470c06145"></a> `ampere_sparse_tensorop_gemm_universal`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L100)

<a id="rule-4fb849b022885"></a> `ampere_sparse_tensorop_gemm_universal`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_universal.cu#L100)

<a id="rule-7e5f9758f1f89"></a> `ampere_sparse_tensorop_gemm_with_visitor`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L100)

<a id="rule-bfbbf5d1bf2c6"></a> `ampere_sparse_tensorop_gemm_with_visitor`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/15_ampere_sparse_tensorop_gemm/ampere_sparse_tensorop_gemm_with_visitor.cu#L100)

<a id="rule-02ce049352fcd"></a> `ampere_tensorop_conv2dfprop`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L263)

<a id="rule-4f9c260c5916b"></a> `ampere_tensorop_conv2dfprop`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L263)

<a id="rule-e9f23eed31c99"></a> `ampere_tensorop_conv2dfprop`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L263)

<a id="rule-19272b5d99588"></a> `ampere_fp64_tensorop_affine2_gemm`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L111)

<a id="rule-11c14cd02f626"></a> `ampere_fp64_tensorop_affine2_gemm`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L111)

<a id="rule-7974b01bf935a"></a> `ampere_fp64_tensorop_affine2_gemm`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L111)

<a id="rule-43de0d3da9321"></a> `ampere_3xtf32_fast_accurate_tensorop_fprop`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L93)

<a id="rule-794acc49df81a"></a> `ampere_3xtf32_fast_accurate_tensorop_fprop`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L93)

<a id="rule-b756c44925209"></a> `30_wgrad_split_k`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L98)

<a id="rule-89cba31d41818"></a> `30_wgrad_split_k`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L98)

<a id="rule-148f07ec1b4f1"></a> `34_transposed_conv2d`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L96)

<a id="rule-34cc582d5c2c9"></a> `34_transposed_conv2d`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L96)

<a id="rule-1cc62ced754d5"></a> `ampere_tensorop_group_conv`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L100)

<a id="rule-d61c260d4964c"></a> `ampere_tensorop_group_conv`。流水级数 `NumStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L100)

<a id="rule-accfd75f3df90"></a> `fprop_per_channel_bias`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L89)

<a id="rule-dcf13143d1727"></a> `fprop_per_channel_bias`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/17_fprop_per_channel_bias/fprop_per_channel_bias.cu#L89)

<a id="rule-cfd4ca5596375"></a> `ampere_gemm_operand_reduction_fusion`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L99)

<a id="rule-dcc8283f213d7"></a> `ampere_gemm_operand_reduction_fusion`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L99)

<a id="rule-5ab87b669c3d0"></a> `ampere_3d_fprop_mainloop_fusion`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L108)

<a id="rule-e700982127748"></a> `ampere_3d_fprop_mainloop_fusion`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L108)

<a id="rule-e004cf14371f3"></a> `ampere_fprop_mainloop_fusion`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L108)

<a id="rule-a4b9911ce7296"></a> `ampere_fprop_mainloop_fusion`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L108)

<a id="rule-e72989a657757"></a> `depthwise_simt_conv2dfprop`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L127)

<a id="rule-7a78266a4c407"></a> `depthwise_simt_conv2dfprop`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L127)

<a id="rule-49e10549b960a"></a> `ampere_gemm_universal_streamk`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L137)

<a id="rule-3abcba4cced28"></a> `ampere_gemm_universal_streamk`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk.cu#L137)

<a id="rule-baf0f7ba637df"></a> `ampere_gemm_universal_streamk_broadcast`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L126)

<a id="rule-97b80e7961d96"></a> `ampere_gemm_universal_streamk_broadcast`。流水级数 `NumStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/47_ampere_gemm_universal_streamk/ampere_gemm_universal_streamk_broadcast.cu#L126)

<a id="rule-7db57f3a83658"></a> `ampere_wgrad_mainloop_fusion`。流水级数 `NumStages` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L105)

<a id="rule-46ec7f27acbe7"></a> `ampere_wgrad_mainloop_fusion`。流水级数 `NumStages` 取 `5`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L105)

<a id="rule-047ac1dd3b617"></a> `nvfp4_quantize`。流水级数 `_TMA_NUM_STAGES` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L806)

<a id="rule-b246b77724d38"></a> `dual_gemm`。流水级数 `kStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/dual_gemm.cu#L69)

<a id="rule-f5ce66965a140"></a> `dual_gemm`。流水级数 `kStages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/dual_gemm.cu#L69)

<a id="rule-9de6e7739b42b"></a> `pipeline_divergent_threads.pass`。流水级数 `stages_count` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_divergent_threads.pass.cpp#L31)

<a id="rule-6c01d3cfe6aec"></a> `gpunetio_backend_aux`。流配置 `DOCA_POST_STREAM_NUM` 取 `4`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend_aux.h#L60)

<a id="rule-66d0c66b753db"></a> `access_property_encoding`。流配置 `__l2_interleave_streaming` 取 `uint64_t{0x12F0000000000000}`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/access_property_encoding.h#L161)

<a id="rule-6c06bec411110"></a> `ep_test`。流配置 `_cuda_rt.cudaStreamCreate.argtypes` 取 `[ctypes.POINTER(ctypes.c_void_p)]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L57)

<a id="rule-94d15839c67bb"></a> `ep_test`。流配置 `_cuda_rt.cudaStreamSynchronize.argtypes` 取 `[ctypes.c_void_p]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L65)

<a id="rule-d211eb3b95b7a"></a> `annotated_ptr_constexpr.pass`。流配置 `streaming` 取 `__l2_interleave(__l2_evict_t::_L2_Evict_First, __l2_evict_t::_L2_Evict_Unchanged, 1.0f)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_constexpr.pass.cpp#L45)

<a id="rule-9615a75a1e99c"></a> `build_kernel_records`。类型 `KERNEL_TYPE_TO_WORKLOAD` 取 `{'attention': 'attention', 'gemm': 'gemm-projection', 'gemv': 'gemm-projection', 'moe': 'moe', 'norm': 'norm', 'reduction': 'misc'}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/build_kernel_records.py#L143)

<a id="rule-d148d0eda2c72"></a> `ep_test`。类型 `_cuda_rt.cudaDeviceReset.argtypes` 取 `[]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L71)

<a id="rule-d5890ef18ec7d"></a> `ep_test`。类型 `_cuda_rt.cudaFree.argtypes` 取 `[ctypes.c_void_p]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L61)

<a id="rule-507e7c0da1093"></a> `ep_test`。类型 `_cuda_rt.cudaFreeHost.argtypes` 取 `[ctypes.c_void_p]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L69)

<a id="rule-3871786104cf5"></a> `ep_test`。类型 `_cuda_rt.cudaHostAlloc.argtypes` 取 `[ctypes.POINTER(ctypes.c_void_p), ctypes.c_size_t, ctypes.c_uint]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L67)

<a id="rule-8bb41594e3847"></a> `ep_test`。类型 `_cuda_rt.cudaMalloc.argtypes` 取 `[ctypes.POINTER(ctypes.c_void_p), ctypes.c_size_t]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L59)

<a id="rule-f2e0de654ff05"></a> `ep_test`。类型 `_cuda_rt.cudaMemcpy.argtypes` 取 `[ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L63)

<a id="rule-e80f05d58ab97"></a> `ep_test`。类型 `_cuda_rt.cudaSetDevice.argtypes` 取 `[ctypes.c_int]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.py#L55)

<a id="rule-0f9b8763ecfba"></a> `fp4_kv_quantization`。线程布局 `CVT_ELTS_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L91)

<a id="rule-e203a0a94a526"></a> `fp4_kv_dequantization`。线程布局 `ELTS_PER_THREAD` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_dequantization.cu#L165)

<a id="rule-ef874b197b151"></a> `hgemv_cute`。线程布局 `NumElemPerThread` 取 `sizeof(LoadType) / sizeof(half)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L330)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
