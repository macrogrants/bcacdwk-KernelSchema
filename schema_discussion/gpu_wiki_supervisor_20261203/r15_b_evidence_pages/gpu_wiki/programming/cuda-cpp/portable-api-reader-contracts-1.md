# PORTABLE · 读具名调用的输入（1）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-1c810ba9876ed8"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `LHS, RHS`。 [verbose_assert.h 第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/verbose_assert.h#L252)

<a id="read-89143e0b7a4db3"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `agent->createBackend("UCX", {}, backend_handle), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `agent->registerMem(dlist), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->getLocalMD(md), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->loadRemoteMD(md, remote_name), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `remote_name, src.name`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->checkRemoteMD(src.name, dlist), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->invalidateRemoteMD(src.name), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->checkRemoteMD(src.name, dlist), NIXL_ERR_NOT_FOUND`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->getLocalPartialMD({DRAM_SEG}, md, nullptr), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->checkRemoteMD(src.name, {DRAM_SEG}), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->getLocalPartialMD(valid_descs, md, nullptr), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->checkRemoteMD(src.name, valid_descs.trim()), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->checkRemoteMD(src.name, invalid_descs.trim()), NIXL_ERR_NOT_FOUND`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->getLocalPartialMD(valid_descs, md, &extra_params), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->sendLocalMD(&send_args), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->invalidateLocalMD(&send_args), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->checkRemoteMD(src.name, {DRAM_SEG}), NIXL_ERR_NOT_FOUND`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->fetchRemoteMD(src.name, &fetch_args), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->invalidateLocalMD(&invalidate_args), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->sendLocalPartialMD({DRAM_SEG}, &send_args), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->sendLocalPartialMD(valid_descs, &send_args), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `NIXL_SUCCESS, dst.agent->createBackend(backend_name, {}, backend)`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `NIXL_SUCCESS, src.agent->getLocalMD(meta)`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `NIXL_SUCCESS, dst.agent->loadRemoteMD(meta, remote_name)`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `"agent_0", remote_name`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->fetchRemoteMD(src.name), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->sendLocalMD(), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->invalidateLocalMD(), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->fetchRemoteMD("invalid_agent_name"), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->fetchRemoteMD(src.name, &send_args), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->invalidateLocalMD(nullptr), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->checkRemoteMD(src.name, valid_descs.trim()), NIXL_ERR_NOT_FOUND`。 [metadata_exchange.cpp 第 92 行等 85 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L92)

<a id="read-4e37a2c910a099"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaFuncSetAttribute(coop_copy, cudaFuncAttributeMaxDynamicSharedMemorySize, static_cast<int>(shared_memory_bytes)), cudaSuccess`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `h_result_tensor(i), h_out_tensor(i)`。 [cooperative_copy.cu 第 209 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L209)

<a id="read-d33d733950740b"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaFuncSetAttribute(coop_copy, cudaFuncAttributeMaxDynamicSharedMemorySize, static_cast<int>(shared_memory_bytes)), cudaSuccess`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `h_result_tensor(i), h_out_tensor(i)`。 [cooperative_copy.cu 第 209 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L209)

<a id="read-9bbe4a6e212e65"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaFuncSetAttribute(kernel, cudaFuncAttributeMaxDynamicSharedMemorySize, static_cast<int>(shared_memory_size)), 0`。 [cooperative_gemm_common.hpp 第 438 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L438)

<a id="read-d1b581e92d876e"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaFuncSetAttribute(kernel, cudaFuncAttributeMaxDynamicSharedMemorySize, static_cast<int>(shared_memory_size)), 0`。 [cooperative_gemm_common.hpp 第 438 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L438)

<a id="read-acf9f64f4b27fb"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaFuncSetAttribute(kernel, cudaFuncAttributeMaxDynamicSharedMemorySize, static_cast<int>(shared_memory_size)), 0`。 [cooperative_gemm_common.hpp 第 434 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L434)

<a id="read-2eb1244a8c87c2"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaGetLastError(), cudaSuccess`。 [bfloat16.cu 第 91 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L91)

<a id="read-e472d803d3b9fd"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaGetLastError(), cudaSuccess`。 [uint128.cu 第 114 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/uint128.cu#L114)

<a id="read-e563cb292b8a5a"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaGetLastError(), cudaSuccess`。 [bfloat16.cu 第 91 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L91)

<a id="read-8b919fb91dd77c"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaGetLastError(), cudaSuccess`。 [uint128.cu 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/uint128.cu#L109)

<a id="read-bde784e7cb25c0"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `cudaGetLastError(), cudaSuccess`。 [uint128.cu 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L114)

<a id="read-dead108b9f3520"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `rank(layoutR), 2`。 [logical_product.cpp 第 49 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_product.cpp#L49)

<a id="read-f9d23cad34d81b"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `rank(layoutR), 2`。 [logical_product.cpp 第 49 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_product.cpp#L49)

<a id="read-56ebc5bc906fdb"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `rank(layoutR), 2`。 [logical_divide.cpp 第 54 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L54)

<a id="read-e8b06a36b8b291"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `rank(layoutR), 2`。 [logical_divide.cpp 第 52 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L52)

<a id="read-1618bce10e0eaa"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `rank(layoutR), 2`。 [logical_divide.cpp 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L54)

<a id="read-964289bd68e5a5"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, cudaSuccess`。 [array.cu 第 129 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L129)

<a id="read-f20fde0d9958a7"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, cudaSuccess`。 [array.cu 第 129 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L129)

<a id="read-720d9530484a77"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, cudaSuccess`。 [tensor_nhwc.cu 第 137 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L137)

<a id="read-b4677949c2aab3"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, cudaSuccess`。 [predicated_tile_iterator.cu 第 220 行等 9 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L220)

<a id="read-890eb86f567a6c"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, cudaSuccess`。 [tensor_nhwc.cu 第 137 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L137)

<a id="read-34f1976be43f0c"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, cudaSuccess`。 [tensor_nhwc.cu 第 137 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L137)

<a id="read-ca1711201f6032"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `result, cudaSuccess`。 [predicated_tile_iterator.cu 第 220 行等 9 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L220)

<a id="read-792088fc7fb2f7"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `size(coalesce_layout), size(layout)`。 [coalesce.cpp 第 50 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/coalesce.cpp#L50)

<a id="read-43d654ca671ee7"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `size(coalesce_layout), size(layout)`。 [coalesce.cpp 第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/coalesce.cpp#L50)

<a id="read-2ae255cc1151d3"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `status, NIXL_SUCCESS`。 [single_write_test.cu 第 198 行等 13 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L198)

<a id="read-3b2463cf2d77df"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `status, NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `NIXL_SUCCESS, status`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `NIXL_SUCCESS, from.getNotifs(notif_map)`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `NIXL_SUCCESS, to.getNotifs(notif_map)`。 [test_transfer.cpp 第 140 行等 12 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L140)

<a id="read-2a731b4d9574b3"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `status, NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `ret, NIXL_SUCCESS`。 [utils.cu 第 77 行等 6 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cu#L77)

<a id="read-ff17e0049c2580"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `status, cutlass::Status::kSuccess`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `global_value.sync_to_host(), 0.1f`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `global_value.sync_to_host(), 1.2f`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `global_value.sync_to_host(), 2.3f`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `global_value.sync_to_host(), 3.4f`。 [cluster_launch.cu 第 230 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L230)

<a id="read-a931052a42c355"></a> `ASSERT_EQ`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `status, cutlass::Status::kSuccess`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `global_value.sync_to_host(), 0.1f`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `global_value.sync_to_host(), 1.2f`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `global_value.sync_to_host(), 2.3f`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `global_value.sync_to_host(), 3.4f`。 [cluster_launch.cu 第 230 行等 8 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L230)

<a id="read-d3ae261a01ab28"></a> `ASSERT_NE`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `backend_handle, nullptr`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->invalidateRemoteMD(src.name), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->loadRemoteMD(md, remote_name), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->checkRemoteMD(src.name, {DRAM_SEG}), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `dst.agent->loadRemoteMD("invalid", remote_name), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->getLocalPartialMD(unregistered_descs, md, nullptr), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->sendLocalPartialMD(unregistered_descs, &send_args), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->sendLocalPartialMD({DRAM_SEG}, nullptr), NIXL_SUCCESS`。 测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `src.agent->sendLocalPartialMD({DRAM_SEG}, &send_args), NIXL_SUCCESS`。 [metadata_exchange.cpp 第 93 行等 17 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/metadata_exchange.cpp#L93)

<a id="read-fd1f86cb39bba8"></a> `ASSERT_NE`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `ptr, nullptr`。 [single_write_test.cu 第 538 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L538)

<a id="read-ae84e3b867ee3e"></a> `ASSERT_TRUE`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `passed`。 [cooperative_gemm_common.hpp 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L166)

<a id="read-2d2044175de98f"></a> `ASSERT_TRUE`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `passed`。 [cooperative_gemm_common.hpp 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L166)

<a id="read-e0f2730c2cb5bb"></a> `ASSERT_TRUE`。测试代码定义布尔、相等或容差断言；通过与否须有对应输入、版本和运行结果。。实际传入 `passed`。 [cooperative_gemm_common.hpp 第 166 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L166)

<a id="read-aa687a08f9819d"></a> `AlignmentA`。此处 `AlignmentA` 的定义为 `128`。常数只在当前模板、文件和编译条件中有效。 [quickstart.md 第 357 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L357)

<a id="read-d7fe0e75a87bd8"></a> `AlignmentA`。此处 `AlignmentA` 的定义为 `128`。常数只在当前模板、文件和编译条件中有效。 [quickstart.md 第 357 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L357)

<a id="read-62ca72b5293b97"></a> `AlignmentA`。此处 `AlignmentA` 的定义为 `128`。常数只在当前模板、文件和编译条件中有效。 [quickstart.md 第 354 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L354)

<a id="read-7df7f884135a33"></a> `AlignmentB`。此处 `AlignmentB` 的定义为 `128`。常数只在当前模板、文件和编译条件中有效。 [quickstart.md 第 362 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L362)

<a id="read-a2dcf9aaab7a13"></a> `AlignmentB`。此处 `AlignmentB` 的定义为 `128`。常数只在当前模板、文件和编译条件中有效。 [quickstart.md 第 362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L362)

<a id="read-2f9caed2540852"></a> `AlignmentB`。此处 `AlignmentB` 的定义为 `128`。常数只在当前模板、文件和编译条件中有效。 [quickstart.md 第 359 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L359)

<a id="read-2b9e945ce63f27"></a> `BLOCK_THREADS`。此处 `BLOCK_THREADS` 的定义为 `1024`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L259)

<a id="read-a10b3741da9318"></a> `BLOCK_THREADS`。此处 `BLOCK_THREADS` 的定义为 `256`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 256 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L256)

<a id="read-2e76b793299cfa"></a> `BLOCK_THREADS`。此处 `BLOCK_THREADS` 的定义为 `512`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 257 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L257)

<a id="read-bcfe513c26f117"></a> `BLOCK_THREADS`。此处 `BLOCK_THREADS` 的定义为 `768`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L258)

<a id="read-2e1bede0b1ad78"></a> `BoxSizeX`。此处 `BoxSizeX` 的定义为 `8`。常数只在当前模板、文件和编译条件中有效。 [make_tma_descriptor.rst 第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/tma/make_tma_descriptor.rst#L222)

<a id="read-1345f109d31d78"></a> `BoxSizeY`。此处 `BoxSizeY` 的定义为 `8`。常数只在当前模板、文件和编译条件中有效。 [make_tma_descriptor.rst 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/tma/make_tma_descriptor.rst#L223)

<a id="read-90a00f1b3c4e4b"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `abs_d, 5.0`。 测试要求两个操作数相等。实际传入 `real_d, 3.0`。 测试要求两个操作数相等。实际传入 `imag_d, 4.0`。 测试要求两个操作数相等。实际传入 `abs_f, 5.0f`。 测试要求两个操作数相等。实际传入 `real_f, 3.0f`。 测试要求两个操作数相等。实际传入 `imag_f, 4.0f`。 测试要求两个操作数相等。实际传入 `abs_tf32, cutlass::tfloat32_t{5.0f}`。 测试要求两个操作数相等。实际传入 `real_tf32, cutlass::tfloat32_t{3.0f}`。 测试要求两个操作数相等。实际传入 `imag_tf32, cutlass::tfloat32_t{4.0f}`。 测试要求两个操作数相等。实际传入 `real_i, 3`。 测试要求两个操作数相等。实际传入 `imag_i, 4`。 测试要求两个操作数相等。实际传入 `imag_d, 0.0`。 测试要求两个操作数相等。实际传入 `imag_f, 0.0f`。 测试要求两个操作数相等。实际传入 `imag_tf32, cutlass::tfloat32_t{0.0f}`。 测试要求两个操作数相等。实际传入 `imag_i, 0`。 测试要求两个操作数相等。实际传入 `x_r, FakeReal::make_FakeReal(42)`。 测试要求两个操作数相等。实际传入 `x_i, FakeReal::make_FakeReal(0)`。 测试要求两个操作数相等。实际传入 `z_r, FakeReal::make_FakeReal(3)`。 测试要求两个操作数相等。实际传入 `z_i, FakeReal::make_FakeReal(4)`。 测试要求两个操作数相等。实际传入 `z_c.x, z_c_expected.x`。 测试要求两个操作数相等。实际传入 `z_c.y, z_c_expected.y`。 测试要求两个操作数相等。实际传入 `z_c, z_c_expected`。 测试要求两个操作数相等。实际传入 `z_c2.x, z_c_expected.x`。 测试要求两个操作数相等。实际传入 `z_c2.y, z_c_expected.y`。 测试要求两个操作数相等。实际传入 `z_c2, z_c_expected`。 测试要求两个操作数相等。实际传入 `real(add_e), real(add_r)`。 测试要求两个操作数相等。实际传入 `imag(add_e), imag(add_r)`。 测试要求两个操作数相等。实际传入 `real(sub_e), real(sub_r)`。 测试要求两个操作数相等。实际传入 `imag(sub_e), imag(sub_r)`。 测试要求两个操作数相等。实际传入 `real(mul_e), real(mul_r)`。 测试要求两个操作数相等。实际传入 `imag(mul_e), imag(mul_r)`。 [complex.cu 第 137 行等 35 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L137)

<a id="read-9545cdb316cca7"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `abs_d, 5.0`。 测试要求两个操作数相等。实际传入 `real_d, 3.0`。 测试要求两个操作数相等。实际传入 `imag_d, 4.0`。 测试要求两个操作数相等。实际传入 `abs_f, 5.0f`。 测试要求两个操作数相等。实际传入 `real_f, 3.0f`。 测试要求两个操作数相等。实际传入 `imag_f, 4.0f`。 测试要求两个操作数相等。实际传入 `abs_tf32, cutlass::tfloat32_t{5.0f}`。 测试要求两个操作数相等。实际传入 `real_tf32, cutlass::tfloat32_t{3.0f}`。 测试要求两个操作数相等。实际传入 `imag_tf32, cutlass::tfloat32_t{4.0f}`。 测试要求两个操作数相等。实际传入 `real_i, 3`。 测试要求两个操作数相等。实际传入 `imag_i, 4`。 测试要求两个操作数相等。实际传入 `imag_d, 0.0`。 测试要求两个操作数相等。实际传入 `imag_f, 0.0f`。 测试要求两个操作数相等。实际传入 `imag_tf32, cutlass::tfloat32_t{0.0f}`。 测试要求两个操作数相等。实际传入 `imag_i, 0`。 测试要求两个操作数相等。实际传入 `x_r, FakeReal::make_FakeReal(42)`。 测试要求两个操作数相等。实际传入 `x_i, FakeReal::make_FakeReal(0)`。 测试要求两个操作数相等。实际传入 `z_r, FakeReal::make_FakeReal(3)`。 测试要求两个操作数相等。实际传入 `z_i, FakeReal::make_FakeReal(4)`。 测试要求两个操作数相等。实际传入 `z_c.x, z_c_expected.x`。 测试要求两个操作数相等。实际传入 `z_c.y, z_c_expected.y`。 测试要求两个操作数相等。实际传入 `z_c, z_c_expected`。 测试要求两个操作数相等。实际传入 `z_c2.x, z_c_expected.x`。 测试要求两个操作数相等。实际传入 `z_c2.y, z_c_expected.y`。 测试要求两个操作数相等。实际传入 `z_c2, z_c_expected`。 测试要求两个操作数相等。实际传入 `real(add_e), real(add_r)`。 测试要求两个操作数相等。实际传入 `imag(add_e), imag(add_r)`。 测试要求两个操作数相等。实际传入 `real(sub_e), real(sub_r)`。 测试要求两个操作数相等。实际传入 `imag(sub_e), imag(sub_r)`。 测试要求两个操作数相等。实际传入 `real(mul_e), real(mul_r)`。 测试要求两个操作数相等。实际传入 `imag(mul_e), imag(mul_r)`。 [complex.cu 第 136 行等 35 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L136)

<a id="read-8e5b374fa3bf66"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `abs_d, 5.0`。 测试要求两个操作数相等。实际传入 `real_d, 3.0`。 测试要求两个操作数相等。实际传入 `imag_d, 4.0`。 测试要求两个操作数相等。实际传入 `abs_f, 5.0f`。 测试要求两个操作数相等。实际传入 `real_f, 3.0f`。 测试要求两个操作数相等。实际传入 `imag_f, 4.0f`。 测试要求两个操作数相等。实际传入 `abs_tf32, cutlass::tfloat32_t{5.0f}`。 测试要求两个操作数相等。实际传入 `real_tf32, cutlass::tfloat32_t{3.0f}`。 测试要求两个操作数相等。实际传入 `imag_tf32, cutlass::tfloat32_t{4.0f}`。 测试要求两个操作数相等。实际传入 `real_i, 3`。 测试要求两个操作数相等。实际传入 `imag_i, 4`。 测试要求两个操作数相等。实际传入 `imag_d, 0.0`。 测试要求两个操作数相等。实际传入 `imag_f, 0.0f`。 测试要求两个操作数相等。实际传入 `imag_tf32, cutlass::tfloat32_t{0.0f}`。 测试要求两个操作数相等。实际传入 `imag_i, 0`。 测试要求两个操作数相等。实际传入 `x_r, FakeReal::make_FakeReal(42)`。 测试要求两个操作数相等。实际传入 `x_i, FakeReal::make_FakeReal(0)`。 测试要求两个操作数相等。实际传入 `z_r, FakeReal::make_FakeReal(3)`。 测试要求两个操作数相等。实际传入 `z_i, FakeReal::make_FakeReal(4)`。 测试要求两个操作数相等。实际传入 `z_c.x, z_c_expected.x`。 测试要求两个操作数相等。实际传入 `z_c.y, z_c_expected.y`。 测试要求两个操作数相等。实际传入 `z_c, z_c_expected`。 测试要求两个操作数相等。实际传入 `z_c2.x, z_c_expected.x`。 测试要求两个操作数相等。实际传入 `z_c2.y, z_c_expected.y`。 测试要求两个操作数相等。实际传入 `z_c2, z_c_expected`。 测试要求两个操作数相等。实际传入 `real(add_e), real(add_r)`。 测试要求两个操作数相等。实际传入 `imag(add_e), imag(add_r)`。 测试要求两个操作数相等。实际传入 `real(sub_e), real(sub_r)`。 测试要求两个操作数相等。实际传入 `imag(sub_e), imag(sub_r)`。 测试要求两个操作数相等。实际传入 `real(mul_e), real(mul_r)`。 测试要求两个操作数相等。实际传入 `imag(mul_e), imag(mul_r)`。 [complex.cu 第 137 行等 35 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L137)

<a id="read-7dcabd485c6950"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `conv_op.can_implement(args), cutlass::Status::kSuccess`。 测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed_conv.hpp 第 448 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L448)

<a id="read-ad54c4ea5343ad"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `conv_op.can_implement(args), cutlass::Status::kSuccess`。 测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed_conv.hpp 第 448 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L448)

<a id="read-8238e7ec926d29"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `conv_op.can_implement(args), cutlass::Status::kSuccess`。 测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed_conv.hpp 第 421 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L421)

<a id="read-9cac944d5bccab"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `lig.getIgnoredCount(), 1`。 测试要求两个操作数相等。实际传入 `agent.createBackend("UCX", {}, backend), NIXL_SUCCESS`。 测试要求两个操作数相等。实际传入 `lig_efa_warn.getIgnoredCount(), 1`。 测试要求两个操作数相等。实际传入 `agent.createBackend(name, {}, backend), NIXL_SUCCESS`。 [hw_warning_test.cpp 第 68 行等 6 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/hw_warning_test.cpp#L68)

<a id="read-e08d418624a473"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `remote_agent_name, getAgentName(i)`。 测试要求两个操作数相等。实际传入 `dst_data, pattern`。 测试要求两个操作数相等。实际传入 `received, patterns[worker_id]`。 [single_write_test.cu 第 250 行等 4 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L250)

<a id="read-d9ce85699dadf6"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_ptr_array_planar_complex.hpp 第 513 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L513)

<a id="read-812d0aad5d35e0"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed_gemm_with_reduction.h 第 483 行等 5 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L483)

<a id="read-00d1837344a86f"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed.h 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/testbed.h#L184)

<a id="read-f6cbc7e2bec719"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [batched_gemv.cu 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L216)

<a id="read-5202584c50edc5"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed.h 第 217 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/testbed.h#L217)

<a id="read-738e62dc19f8ae"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [filter_format_transformer.cu 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L176)

<a id="read-c19c34e1580839"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed_gemm_with_broadcast.h 第 510 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L510)

<a id="read-1c92a44af3adae"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [batched_gemv.cu 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L216)

<a id="read-939c2316578e35"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x.hpp 第 814 行等 4 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L814)

<a id="read-cba8524ee15d95"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_evt.hpp 第 1419 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1419)

<a id="read-038472f8edc715"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [cluster_launch.cu 第 239 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L239)

<a id="read-c05af54e69f35b"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_evt.hpp 第 1427 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1427)

<a id="read-a0454510b1e06b"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [conv2d_with_broadcast_testbed.h 第 344 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_with_broadcast_testbed.h#L344)

<a id="read-7d2c0d8e950d20"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [epilogue_workspace.cu 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/epilogue_workspace.cu#L123)

<a id="read-f1ff6d94186909"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_ptr_array.hpp 第 2112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2112)

<a id="read-e578860ea5cfd1"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_ptr_array.hpp 第 2038 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2038)

<a id="read-b66ff1299c18fa"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x.hpp 第 814 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L814)

<a id="read-e24f86cb666caa"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_tensor_broadcast.hpp 第 417 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L417)

<a id="read-09b08947340164"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed.h 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/testbed.h#L184)

<a id="read-a6a7f0d43b8a10"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed.h 第 321 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L321)

<a id="read-060d5a504ddf4b"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [cluster_launch.cu 第 239 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L239)

<a id="read-d501ccd1a26788"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x.hpp 第 814 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L814)

<a id="read-08b23eee079cb6"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_ptr_array.hpp 第 2114 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2114)

<a id="read-b496ab4d30e793"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed.h 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/testbed.h#L217)

<a id="read-02431d36f623d3"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed_gemm_with_reduction.h 第 483 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L483)

<a id="read-e3decdb85e7dcf"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed_gemm_with_reduction.h 第 483 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L483)

<a id="read-f04506ab69569d"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [epilogue_workspace.cu 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/epilogue_workspace.cu#L123)

<a id="read-8a2075c83329fb"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_ptr_array.hpp 第 2114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2114)

<a id="read-400b698448ee5f"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed_gemm_with_broadcast.h 第 510 行等 5 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L510)

<a id="read-5485eaf9d7b38a"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [filter_format_transformer.cu 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/kernel/filter_format_transformer.cu#L176)

<a id="read-29ec0358008015"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_tensor_broadcast.hpp 第 417 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L417)

<a id="read-b2dcc8f3c6f26a"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [gemm_testbed_3x_planar_complex.hpp 第 459 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L459)

<a id="read-60c840ddaaae07"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [testbed.h 第 321 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L321)

<a id="read-1fde1546b74cd2"></a> `EXPECT_EQ`。测试要求两个操作数相等。实际传入 `result, cudaSuccess`。 [conv3d_with_broadcast_testbed.h 第 358 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L358)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
