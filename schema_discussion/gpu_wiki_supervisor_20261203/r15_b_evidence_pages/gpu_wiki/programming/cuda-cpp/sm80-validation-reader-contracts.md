# SM80 · 调用与编译的必要条件

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-b117ce61a28227"></a> `!(ThreadMap::Iterations::kStrided % 2)`。该模板的必要谓词：`ThreadMap::Iterations::kStrided` 可被 `2` 整除。 [regular_tile_access_iterator_tensor_op_sm80.h 第 1213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1213)

<a id="read-a2bc3127a0cd94"></a> `!(ThreadMap::Iterations::kStrided % 2)`。该模板的必要谓词：`ThreadMap::Iterations::kStrided` 可被 `2` 整除。 [regular_tile_access_iterator_tensor_op_sm80.h 第 1213 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1213)

<a id="read-72ef6589b6d74f"></a> `!(ThreadMap::Iterations::kStrided % 2)`。该模板的必要谓词：`ThreadMap::Iterations::kStrided` 可被 `2` 整除。 [regular_tile_access_iterator_tensor_op_sm80.h 第 1213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1213)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
