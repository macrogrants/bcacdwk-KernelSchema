# PORTABLE ptx · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## clusterlaunchcontrol · `::clusterlaunchcontrol_query_cancel_get_first_ctaid`

<a id="gate-f2c83b1f1ca3e471"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L223)

<a id="gate-560122fc19f303d7"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L222)

## clusterlaunchcontrol · `::clusterlaunchcontrol_query_cancel_get_first_ctaid_x`

<a id="gate-03c40522ee97e303"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L107)

<a id="gate-5be7ce32f64c92ed"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L106)

## clusterlaunchcontrol · `::clusterlaunchcontrol_query_cancel_get_first_ctaid_y`

<a id="gate-1aaf920ae56b8b71"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L145)

<a id="gate-963cd2d713f59ebe"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L144)

## clusterlaunchcontrol · `::clusterlaunchcontrol_query_cancel_get_first_ctaid_z`

<a id="gate-9c0150b9bff75eb2"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L183)

<a id="gate-8a0d7101f93c14c2"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L182)

## clusterlaunchcontrol · `::clusterlaunchcontrol_query_cancel_is_canceled`

<a id="gate-589a1940ae32d13b"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h#L67)

## cp_async_bulk_tensor · `::cp_async_bulk_tensor`

<a id="gate-c2f5b67aa3cbe255"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L115)

<a id="gate-c1e075da9d8b82f9"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 296 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L296)

<a id="gate-99ae4bd326247eb8"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 487 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L487)

<a id="gate-b2f1b14b22209178"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 687 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L687)

<a id="gate-6b99d831ca277051"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 893 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h#L893)

## cp_async_bulk_tensor_gather_scatter · `::cp_async_bulk_tensor_tile_gather4`

<a id="gate-3c3f7d615a624078"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.h#L84)

<a id="gate-a11cd2afb3162625"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.h#L212)

## cp_async_bulk_tensor_multicast · `::cp_async_bulk_tensor`

<a id="gate-ed26d2215afcca98"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L89)

<a id="gate-957a3fa95da9f442"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 209 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L209)

<a id="gate-ab5b64476b253d4c"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 332 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L332)

<a id="gate-5e4a72ac335fe5f9"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 458 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L458)

<a id="gate-facba602429e0bf5"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 587 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h#L587)

## cp_reduce_async_bulk · `::cp_reduce_async_bulk`

<a id="gate-fd6ead5428c0f080"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`_Type 的字节数` 必须等于 `4`）；（`_Type 的字节数` 必须等于 `8`）。 [cccl@87686768 第 670 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L670)

<a id="gate-45044180b48cb3dd"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`_Type 的字节数` 必须等于 `4`）；（`_Type 的字节数` 必须等于 `8`）。 [cccl@87686768 第 722 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L722)

<a id="gate-e051a7b93457aa51"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`_Type 的字节数` 必须等于 `4`）；（`_Type 的字节数` 必须等于 `8`）。 [cccl@87686768 第 774 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h#L774)

## cp_reduce_async_bulk_tensor · `::cp_reduce_async_bulk_tensor`

<a id="gate-7e7fcb31694e66ac"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__op` 必须等于 `op_add`）；（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）；（`__op` 必须等于 `op_inc`）；（`__op` 必须等于 `op_dec`）；（`__op` 必须等于 `op_and_op`）；（`__op` 必须等于 `op_or_op`）；（`__op` 必须等于 `op_xor_op`）。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L34)

<a id="gate-c4cea913e62c2605"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__op` 必须等于 `op_add`）；（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）；（`__op` 必须等于 `op_inc`）；（`__op` 必须等于 `op_dec`）；（`__op` 必须等于 `op_and_op`）；（`__op` 必须等于 `op_or_op`）；（`__op` 必须等于 `op_xor_op`）。 [cccl@87686768 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L129)

<a id="gate-27bdfd198ff14643"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__op` 必须等于 `op_add`）；（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）；（`__op` 必须等于 `op_inc`）；（`__op` 必须等于 `op_dec`）；（`__op` 必须等于 `op_and_op`）；（`__op` 必须等于 `op_or_op`）；（`__op` 必须等于 `op_xor_op`）。 [cccl@87686768 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L224)

<a id="gate-238660feb3388d25"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__op` 必须等于 `op_add`）；（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）；（`__op` 必须等于 `op_inc`）；（`__op` 必须等于 `op_dec`）；（`__op` 必须等于 `op_and_op`）；（`__op` 必须等于 `op_or_op`）；（`__op` 必须等于 `op_xor_op`）。 [cccl@87686768 第 351 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L351)

<a id="gate-be14a002c44b1d7b"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__op` 必须等于 `op_add`）；（`__op` 必须等于 `op_min`）；（`__op` 必须等于 `op_max`）；（`__op` 必须等于 `op_inc`）；（`__op` 必须等于 `op_dec`）；（`__op` 必须等于 `op_and_op`）；（`__op` 必须等于 `op_or_op`）；（`__op` 必须等于 `op_xor_op`）。 [cccl@87686768 第 486 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h#L486)

## fence · `::fence`

<a id="gate-2a0986d4092e8239"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L143)

<a id="gate-07d8fddaa3347e9e"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L183)

<a id="gate-ab4273e27a8fbcd7"></a> 当 `编译分支 __cccl_ptx_isa >= 600` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L21)

<a id="gate-71ebcadc131b7724"></a> 当 `编译分支 __cccl_ptx_isa >= 600` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence.h#L82)

## fence_proxy_async · `::fence_proxy_async`

<a id="gate-51dea18c1fabb63d"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__space` 必须等于 `space_global`）；（`__space` 必须等于 `space_cluster`）；（`__space` 必须等于 `space_shared`）。 [cccl@87686768 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async.h#L37)

## fence_proxy_tensormap_generic · `::fence_proxy_tensormap_generic`

<a id="gate-c265e29c17735a7a"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h#L22)

<a id="gate-6ac84b1d621a4ce7"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h#L65)

## ld · `::ld`

<a id="gate-5287951a16291aa6"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L244)

<a id="gate-f6ceddf19aae024c"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L76)

<a id="gate-67b27e4674a3fb4d"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 312 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L312)

<a id="gate-fb4abdb706055e6e"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L132)

<a id="gate-e0f2ea76fda73fa2"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L188)

<a id="gate-04d4750eab43900c"></a> 当 `编译分支 __cccl_ptx_isa >= 100` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L20)

## ld · `::ld_L1_evict_first`

<a id="gate-10b94e9946c8a713"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 936 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L936)

<a id="gate-8c41414d102ffee8"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 768 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L768)

<a id="gate-bdd781ff34b836cb"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 1004 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1004)

<a id="gate-918097e40ad41fd2"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 824 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L824)

<a id="gate-c1f4eb2f9d998a16"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 880 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L880)

<a id="gate-694fc4f813e0ca6a"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 712 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L712)

## ld · `::ld_L1_evict_first_L2_256B`

<a id="gate-4f88ad2932c379c5"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 970 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L970)

<a id="gate-f5c15b7d03e6551f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 796 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L796)

<a id="gate-e811c57fd5628f2d"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 852 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L852)

<a id="gate-be90a5097cfd2785"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 908 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L908)

<a id="gate-be4dbf5e0f36a279"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 740 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L740)

## ld · `::ld_L1_evict_first_L2_cache_hint`

<a id="gate-478984ae5a7e3ff1"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 1301 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1301)

<a id="gate-89f010bfd2265a02"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 1103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1103)

<a id="gate-3114125a334f7397"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 1373 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1373)

<a id="gate-37d28f840a51a573"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1169)

<a id="gate-53a2739c5e20ad3b"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1235)

<a id="gate-02fe9d59f342b932"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 1037 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1037)

## ld · `::ld_L1_evict_first_L2_cache_hint_L2_256B`

<a id="gate-c205a7a2824d4219"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 1337 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1337)

<a id="gate-d678c19e85d2da36"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 1136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1136)

<a id="gate-84ed0d5f4f65487c"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1202)

<a id="gate-07bd871471b604ce"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1268)

<a id="gate-37125456c8fefdc4"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 1070 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1070)

## ld · `::ld_L1_evict_last`

<a id="gate-e514f2c4612dba22"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 1628 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1628)

<a id="gate-377e4452a95eb4e7"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 1460 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1460)

<a id="gate-4f6c21b9ab994c30"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 1696 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1696)

<a id="gate-6a4cffdf10b193cd"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1516 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1516)

<a id="gate-7da531d81de0fe52"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1572 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1572)

<a id="gate-cadec2f47da55f7b"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 1404 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1404)

## ld · `::ld_L1_evict_last_L2_256B`

<a id="gate-d789a98fe95909bc"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 1662 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1662)

<a id="gate-879a262b0e460678"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 1488 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1488)

<a id="gate-1eb8f541b1804c7b"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1544 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1544)

<a id="gate-3536751ab9fd311b"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1600 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1600)

<a id="gate-42b4db9dc3f2312f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 1432 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1432)

## ld · `::ld_L1_evict_last_L2_cache_hint`

<a id="gate-d17b875b3b2cf9a7"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 1993 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1993)

<a id="gate-89f1c1ac398c1d9e"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 1795 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1795)

<a id="gate-45385b68ed74eced"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 2065 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2065)

<a id="gate-c474835fcf2af6ac"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1861 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1861)

<a id="gate-2832cfe1d67f4f01"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1927 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1927)

<a id="gate-49620e06c0fc613a"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 1729 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1729)

## ld · `::ld_L1_evict_last_L2_cache_hint_L2_256B`

<a id="gate-d349dc0b94729c5d"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 2029 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2029)

<a id="gate-debc593ec01258e6"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 1828 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1828)

<a id="gate-b434bf4ae983d455"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1894 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1894)

<a id="gate-b930f69fc30113da"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1960 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1960)

<a id="gate-f3f7fdc07dddc813"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 1762 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L1762)

## ld · `::ld_L1_no_allocate`

<a id="gate-01b3d77877703549"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 2320 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2320)

<a id="gate-a2b66728c191b760"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 2152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2152)

<a id="gate-78c4c2e32e75c703"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 2388 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2388)

<a id="gate-d660a755a01ee993"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 2208 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2208)

<a id="gate-e8e5539bc9b5fc24"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2264 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2264)

<a id="gate-276011c338990d4e"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 2096 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2096)

## ld · `::ld_L1_no_allocate_L2_256B`

<a id="gate-fe4c1b55c576490c"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 2354 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2354)

<a id="gate-3d408693e37af1d0"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 2180 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2180)

<a id="gate-a8e6f405172c3423"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 2236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2236)

<a id="gate-485e25f51dd89c60"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2292 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2292)

<a id="gate-b87a12f2829aa524"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 2124 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2124)

## ld · `::ld_L1_no_allocate_L2_cache_hint`

<a id="gate-55df405e80302023"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 2685 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2685)

<a id="gate-4daaf6c60b62bfd0"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 2487 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2487)

<a id="gate-06db7077c1232fb2"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，`_B256 的字节数` 必须等于 `32`。 [cccl@87686768 第 2757 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2757)

<a id="gate-dba9fc6b1951940f"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 2553 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2553)

<a id="gate-14665e5d5b0c52f4"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2619 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2619)

<a id="gate-3ca208675a8439f5"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 2421 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2421)

## ld · `::ld_L1_no_allocate_L2_cache_hint_L2_256B`

<a id="gate-e5b87ae4fe6bdc89"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 2721 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2721)

<a id="gate-b2f80eef58b88828"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 2520 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2520)

<a id="gate-3be88a7956d0ba24"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 2586 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2586)

<a id="gate-3bead97a907af365"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2652 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2652)

<a id="gate-7d47abd39541f392"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B8 的字节数` 必须等于 `1`。 [cccl@87686768 第 2454 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L2454)

## ld · `::ld_L2_256B`

<a id="gate-657eed0d63b24c1c"></a> 当 `编译分支 __cccl_ptx_isa >= 830` 生效时，`_B128 的字节数` 必须等于 `16`。 [cccl@87686768 第 278 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L278)

<a id="gate-c743c2063c9fcacc"></a> 当 `编译分支 __cccl_ptx_isa >= 740` 生效时，`_B16 的字节数` 必须等于 `2`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/ld.h#L104)

[返回PORTABLE ptx 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
