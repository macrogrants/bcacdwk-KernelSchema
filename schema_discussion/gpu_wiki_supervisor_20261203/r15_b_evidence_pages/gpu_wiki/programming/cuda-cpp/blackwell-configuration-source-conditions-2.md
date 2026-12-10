# BLACKWELL · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4826d1cdb3075"></a> `75_blackwell_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L110)

<a id="rule-b1c4a66274603"></a> `75_blackwell_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L110)

<a id="rule-376951003af6d"></a> `75_blackwell_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L110)

<a id="rule-b9dc73b55b6fb"></a> `75_blackwell_grouped_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L110)

<a id="rule-5bb4124385468"></a> `78_blackwell_emulated_bf16x9_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L96)

<a id="rule-38a2a49aa78cb"></a> `78_blackwell_emulated_bf16x9_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L96)

<a id="rule-0b44b42b66bfe"></a> `78_blackwell_emulated_bf16x9_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L96)

<a id="rule-30fb3ea69a9d2"></a> `81_blackwell_gemm_blockwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L81)

<a id="rule-304d3ff9cf230"></a> `81_blackwell_gemm_blockwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L81)

<a id="rule-c4a3479ed528d"></a> `81_blackwell_gemm_groupwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L81)

<a id="rule-e7e4873aa6804"></a> `81_blackwell_gemm_groupwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L81)

<a id="rule-917846974fa1f"></a> `81_blackwell_grouped_gemm_blockwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L83)

<a id="rule-774e12b574c47"></a> `81_blackwell_grouped_gemm_blockwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L83)

<a id="rule-d39e28c4955cd"></a> `81_blackwell_grouped_gemm_groupwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L83)

<a id="rule-36cd68f4fb44f"></a> `81_blackwell_grouped_gemm_groupwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L83)

<a id="rule-1290791847f0e"></a> `82_blackwell_distributed_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L163)

<a id="rule-fedd63547b210"></a> `82_blackwell_distributed_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L163)

<a id="rule-5a7307d53e576"></a> `82_blackwell_distributed_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L163)

<a id="rule-26e12ee118cc2"></a> `83_blackwell_sparse_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L101)

<a id="rule-1d076c1b18a5a"></a> `83_blackwell_sparse_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L101)

<a id="rule-b39b4a42fbf1e"></a> `86_blackwell_mixed_dtype`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L84)

<a id="rule-2b690f56c3492"></a> `86_blackwell_mixed_dtype`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L84)

<a id="rule-7b9d27a035d3a"></a> `86_blackwell_mixed_dtype`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L84)

<a id="rule-838a9dac0a330"></a> `87a_blackwell_geforce_fp8_bf16_gemm_blockwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L102)

<a id="rule-fc4b735dd1c4c"></a> `87a_blackwell_geforce_fp8_bf16_gemm_blockwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L102)

<a id="rule-fc6ffa87c8630"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L103)

<a id="rule-8ff0088e22407"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L103)

<a id="rule-9834b335b7529"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L99)

<a id="rule-172af082be06d"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L99)

<a id="rule-0707eb1cfbba0"></a> `92_blackwell_moe_gemm_rcgrouped`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L112)

<a id="rule-4c0b7d4c4d8d2"></a> `92_blackwell_moe_gemm_rcgrouped`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L112)

<a id="rule-576f14e4a5109"></a> `86_blackwell_mixed_dtype`。B 的元素对齐 `AlignmentBdq` 取 `128 / cutlass::sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L335)

<a id="rule-f9b5b4964dc44"></a> `86_blackwell_mixed_dtype`。B 的元素对齐 `AlignmentBdq` 取 `128 / cutlass::sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L336)

<a id="rule-f864ad705cfb0"></a> `86_blackwell_mixed_dtype`。B 的元素对齐 `AlignmentBdq` 取 `128 / cutlass::sizeof_bits<MmaType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L336)

<a id="rule-c5b2eaa59f203"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L104)

<a id="rule-024010dbe1bea"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L104)

<a id="rule-5cce9fa7a93e2"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L104)

<a id="rule-5b525cf9fbdee"></a> `79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L106)

<a id="rule-87bfc1a2e0cbc"></a> `79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L106)

<a id="rule-a99c14f000969"></a> `84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L107)

<a id="rule-cf9e06e05f949"></a> `84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`。B 的对齐常量 `AlignmentB` 取 `128`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L107)

<a id="rule-cdb6bbd90683e"></a> `80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`。B 的对齐常量 `AlignmentB` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L92)

<a id="rule-f4e32fe42658a"></a> `80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`。B 的对齐常量 `AlignmentB` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L92)

<a id="rule-06af879bc78fd"></a> `92_blackwell_moe_gemm_blockscaled_rcgrouped`。B 的对齐常量 `AlignmentB` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L112)

<a id="rule-c2c84b1a7f107"></a> `92_blackwell_moe_gemm_blockscaled_rcgrouped`。B 的对齐常量 `AlignmentB` 取 `16`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L112)

<a id="rule-1cad294b8ca10"></a> `72a_blackwell_nvfp4_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L103)

<a id="rule-2dcd401a5c803"></a> `72a_blackwell_nvfp4_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L103)

<a id="rule-6ca250ff56292"></a> `72a_blackwell_nvfp4_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L103)

<a id="rule-40cbe2493d9da"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L102)

<a id="rule-31aa9cffeabf5"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L102)

<a id="rule-bc6497755df80"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L102)

<a id="rule-d9cedc3ecd5d1"></a> `75_blackwell_grouped_gemm_block_scaled`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L117)

<a id="rule-7b37ab963ab51"></a> `75_blackwell_grouped_gemm_block_scaled`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L117)

<a id="rule-9831d627f607a"></a> `75_blackwell_grouped_gemm_block_scaled`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L117)

<a id="rule-48954fdb8c029"></a> `75_blackwell_grouped_gemm_block_scaled`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L117)

<a id="rule-450e9640f1b56"></a> `75_blackwell_grouped_gemm_block_scaled`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L117)

<a id="rule-c9677c3c71bd3"></a> `79a_blackwell_geforce_nvfp4_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L106)

<a id="rule-6622d7f31415a"></a> `79a_blackwell_geforce_nvfp4_bf16_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L106)

<a id="rule-a706e4ba673a4"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L104)

<a id="rule-b1290b74006c0"></a> `79b_blackwell_geforce_nvfp4_nvfp4_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L104)

<a id="rule-b59e61680bd26"></a> `79d_blackwell_geforce_nvfp4_grouped_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L112)

<a id="rule-f36b66a3af6f0"></a> `79d_blackwell_geforce_nvfp4_grouped_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L112)

<a id="rule-708ec67b41def"></a> `80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L92)

<a id="rule-6854a6032f0f5"></a> `80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L92)

<a id="rule-dcb4c1d0d7a45"></a> `84a_blackwell_nvfp4_bf16_sparse_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L107)

<a id="rule-bd65e9ea84632"></a> `84a_blackwell_nvfp4_bf16_sparse_gemm`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L107)

<a id="rule-22ee3f8eb7b47"></a> `70_blackwell_fp16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L106)

<a id="rule-28b16020dfd2e"></a> `70_blackwell_fp16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L106)

<a id="rule-2e580765f5b93"></a> `70_blackwell_fp16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L106)

<a id="rule-a0a91dd26e06d"></a> `70_blackwell_fp8_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L113)

<a id="rule-29c4d1241d5ef"></a> `70_blackwell_fp8_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L113)

<a id="rule-1b9f71cb68dbf"></a> `70_blackwell_fp8_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L113)

<a id="rule-eeeae22825a3b"></a> `72a_blackwell_nvfp4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L111)

<a id="rule-1940e5b90d2e0"></a> `72a_blackwell_nvfp4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L111)

<a id="rule-76f99f387f310"></a> `72a_blackwell_nvfp4_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L111)

<a id="rule-4792a20b106e1"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L113)

<a id="rule-4e4d538a43901"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L113)

<a id="rule-3fbc755fcd39b"></a> `72b_blackwell_nvfp4_nvfp4_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L113)

<a id="rule-852a3329fe594"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L112)

<a id="rule-94aa39abfd7c1"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L112)

<a id="rule-ab6e3ea7b548e"></a> `72c_blackwell_mixed_mxfp8_bf16_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L112)

<a id="rule-72a8ccfc10323"></a> `blackwell_gemm_preferred_cluster`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L122)

<a id="rule-350b6086d7889"></a> `blackwell_gemm_preferred_cluster`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L122)

<a id="rule-123aa4614fb57"></a> `blackwell_gemm_preferred_cluster`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L122)

<a id="rule-ed78bec73aaa9"></a> `blackwell_gemm_streamk`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L126)

<a id="rule-7bff4af3236a4"></a> `blackwell_gemm_streamk`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L126)

<a id="rule-89deeac417e05"></a> `blackwell_gemm_streamk`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L126)

<a id="rule-aa5227e2f9b55"></a> `blackwell_gemm_streamk`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L126)

<a id="rule-4f17c37de5fb7"></a> `75_blackwell_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L114)

<a id="rule-bb64dea522881"></a> `75_blackwell_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L114)

<a id="rule-1174ae1062627"></a> `75_blackwell_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L114)

<a id="rule-8cd32f4a91515"></a> `75_blackwell_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L114)

<a id="rule-069e2135c9a13"></a> `75_blackwell_grouped_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L114)

<a id="rule-05773387d3697"></a> `75_blackwell_grouped_gemm_block_scaled`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L122)

<a id="rule-12fc352c132fa"></a> `75_blackwell_grouped_gemm_block_scaled`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L122)

<a id="rule-0502e87ec5762"></a> `75_blackwell_grouped_gemm_block_scaled`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L122)

<a id="rule-34ef9fa008803"></a> `75_blackwell_grouped_gemm_block_scaled`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L122)

<a id="rule-0f1751e813898"></a> `75_blackwell_grouped_gemm_block_scaled`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L122)

<a id="rule-866e1940725c2"></a> `78_blackwell_emulated_bf16x9_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L101)

<a id="rule-cc8baa6bc74cd"></a> `78_blackwell_emulated_bf16x9_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L101)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
