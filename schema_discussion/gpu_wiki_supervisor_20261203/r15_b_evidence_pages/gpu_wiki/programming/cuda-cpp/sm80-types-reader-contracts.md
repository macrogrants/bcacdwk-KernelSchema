# SM80 · 专用类型的来源

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-721cda12870aa4"></a> `OpClass = cutlass::arch::OpClassTensorOp`。运算类 `OpClass` 在此特化采用 `arch::OpClassTensorOp`。 [gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu 第 254 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L254)

<a id="read-a8aa984b6e79bd"></a> `OpClass = cutlass::arch::OpClassTensorOp`。运算类 `OpClass` 在此特化采用 `arch::OpClassTensorOp`。 [gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu 第 254 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L254)

[返回SM80 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
