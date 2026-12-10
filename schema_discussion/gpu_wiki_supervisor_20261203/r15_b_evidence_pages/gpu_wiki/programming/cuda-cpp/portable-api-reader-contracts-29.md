# PORTABLE · 读具名调用的输入（29）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-ab7b8c2b806ca8"></a> `cutlass::Coord`。以模板 rank 描述定维整数坐标。本调用没有显式数据实参。模板选择 `2> dilation = cutlass::Coord<2`。 [convolution.h 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/convolution.h#L157)

<a id="read-c3831b52964f79"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `data(), layout()`。模板选择 `Element, Layout`。 [tensor_ref_planar_complex.h 第 344 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref_planar_complex.h#L344)

<a id="read-a7cbb67b978942"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `data(), layout()`。模板选择 `Element, Layout`。 [tensor_ref_planar_complex.h 第 344 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref_planar_complex.h#L344)

<a id="read-298450617581b8"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `data(), layout()`。模板选择 `Element, Layout`。 [tensor_ref_planar_complex.h 第 344 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref_planar_complex.h#L344)

<a id="read-d351c5cf9ecb7b"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `device_data(), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 319 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L319)

<a id="read-6d109fd07349b4"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `device_data(), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 319 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L319)

<a id="read-14389f514dac3e"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `device_data(), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 319 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L319)

<a id="read-8b10c81156fc33"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `device_data_ptr_offset(imaginary_stride()), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 324 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L324)

<a id="read-827ebd4f0f3217"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `device_data_ptr_offset(imaginary_stride()), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 324 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L324)

<a id="read-a7c658922ffb1c"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `device_data_ptr_offset(imaginary_stride()), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 324 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L324)

<a id="read-fafc51a3e279c9"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `host_data(), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 294 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L294)

<a id="read-90f0f7d429e4b1"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `host_data(), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 294 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L294)

<a id="read-7cb09eaf1779aa"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `host_data(), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 294 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L294)

<a id="read-6f1fa1e13bd485"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `host_data_ptr_offset(imaginary_stride()), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 299 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L299)

<a id="read-784b7335632f02"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `host_data_ptr_offset(imaginary_stride()), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 299 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L299)

<a id="read-0d96421a7db0b2"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `host_data_ptr_offset(imaginary_stride()), layout_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 299 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L299)

<a id="read-905a3d8210051f"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `imaginary_data(), layout()`。模板选择 `Element, Layout`。 [tensor_ref_planar_complex.h 第 350 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref_planar_complex.h#L350)

<a id="read-fe78482c5f791b"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `imaginary_data(), layout()`。模板选择 `Element, Layout`。 [tensor_ref_planar_complex.h 第 350 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref_planar_complex.h#L350)

<a id="read-08aa8cec002c53"></a> `cutlass::TensorRef`。将元素类型和具体 layout 绑定到存储引用。实际传入 `imaginary_data(), layout()`。模板选择 `Element, Layout`。 [tensor_ref_planar_complex.h 第 350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref_planar_complex.h#L350)

<a id="read-886c01becb2305"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `device_data(), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 359 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L359)

<a id="read-94001df9b2c190"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `device_data(), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 359 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L359)

<a id="read-9bb0b90630118c"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `device_data(), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 359 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L359)

<a id="read-79b104f0f9db3f"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `device_data_ptr_offset(imaginary_stride()), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 364 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L364)

<a id="read-e735ff29f770df"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `device_data_ptr_offset(imaginary_stride()), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 364 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L364)

<a id="read-42b6ae223d074b"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `device_data_ptr_offset(imaginary_stride()), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 364 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L364)

<a id="read-7ed947d05f5c3d"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `host_data(), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 339 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L339)

<a id="read-e27a9992c950c5"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `host_data(), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 339 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L339)

<a id="read-0c3fb0bd226ef8"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `host_data(), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 339 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L339)

<a id="read-b63b17c4c4396c"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `host_data_ptr_offset(imaginary_stride()), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 344 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L344)

<a id="read-ebf77dc5ae4891"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `host_data_ptr_offset(imaginary_stride()), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 344 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L344)

<a id="read-67361bbe894fef"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `host_data_ptr_offset(imaginary_stride()), layout_, extent_`。模板选择 `Element, Layout`。 [host_tensor_planar_complex.h 第 344 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L344)

<a id="read-dbb5a0acc771cf"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `this->data(), this->layout(), extent_`。模板选择 `Element, Layout`。 [tensor_view_planar_complex.h 第 274 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view_planar_complex.h#L274)

<a id="read-d93d8e6c901d4a"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `this->data(), this->layout(), extent_`。模板选择 `Element, Layout`。 [tensor_view_planar_complex.h 第 274 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view_planar_complex.h#L274)

<a id="read-2891f775b1665c"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `this->data(), this->layout(), extent_`。模板选择 `Element, Layout`。 [tensor_view_planar_complex.h 第 273 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view_planar_complex.h#L273)

<a id="read-0d398159b41e6f"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `this->imaginary_data(), this->layout(), extent_`。模板选择 `Element, Layout`。 [tensor_view_planar_complex.h 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view_planar_complex.h#L280)

<a id="read-59ecf9756e94de"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `this->imaginary_data(), this->layout(), extent_`。模板选择 `Element, Layout`。 [tensor_view_planar_complex.h 第 280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view_planar_complex.h#L280)

<a id="read-d631ba08b96236"></a> `cutlass::TensorView`。将存储表示、布局与可访问边界组合成张量视图。实际传入 `this->imaginary_data(), this->layout(), extent_`。模板选择 `Element, Layout`。 [tensor_view_planar_complex.h 第 279 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view_planar_complex.h#L279)

<a id="read-57f6f0a4775b44"></a> `cutlass::ceil_div`。向上取整的商计算 tile/block 数，最后一块可能不满。实际传入 `seqlen_q_ori*num_heads_q/num_heads_k, 64`。 [dense_decode.h 第 78 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L78)

<a id="read-f1560b864b0640"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `0`。模板选择 `Element> val = cutlass::complex<Element`。 [tensor_fill.h 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L142)

<a id="read-e88c45a0701028"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `0`。模板选择 `Element> val = cutlass::complex<Element`。 [tensor_fill.h 第 142 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L142)

<a id="read-019f3587b83d97"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `arguments->alpha`。模板选择 `ElementCompute> const *`。 [gemm_operation.h 第 828 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation.h#L828)

<a id="read-5c320e50d3ed77"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `arguments->alpha`。模板选择 `ElementCompute> const *`。 [gemm_operation.h 第 1035 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation.h#L1035)

<a id="read-58fab4879bdff0"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `arguments->alpha`。模板选择 `ElementCompute> const *`。 [gemm_operation.h 第 828 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation.h#L828)

<a id="read-f0a6536cf4c0fe"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `arguments->alpha`。模板选择 `ElementCompute> const *`。 [gemm_operation.h 第 1035 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation.h#L1035)

<a id="read-a9b653470e7503"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `arguments->beta`。模板选择 `ElementCompute> const *`。 [gemm_operation.h 第 829 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation.h#L829)

<a id="read-d13c4e4b7cdc6a"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `arguments->beta`。模板选择 `ElementCompute> const *`。 [gemm_operation.h 第 1036 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation.h#L1036)

<a id="read-5c781c4042f776"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `arguments->beta`。模板选择 `ElementCompute> const *`。 [gemm_operation.h 第 829 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation.h#L829)

<a id="read-f2ebfa63ab3fd9"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `arguments->beta`。模板选择 `ElementCompute> const *`。 [gemm_operation.h 第 1036 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation.h#L1036)

<a id="read-b89b996f329134"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::bfloat16_t> *x = reinterpret_cast<cutlass::complex<bfloat16_t> *`。 [util.cu 第 1335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1335)

<a id="read-ccc8c03fe4d522"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::bfloat16_t> *x = reinterpret_cast<cutlass::complex<bfloat16_t> *`。 [util.cu 第 1956 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1956)

<a id="read-4a5f4083d1b421"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::bfloat16_t> *x = reinterpret_cast<cutlass::complex<bfloat16_t> *`。 [util.cu 第 1334 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1334)

<a id="read-c9c3f0a5ded3ad"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::bfloat16_t> *x = reinterpret_cast<cutlass::complex<bfloat16_t> *`。 [util.cu 第 1955 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1955)

<a id="read-9776a5d9f58256"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::bfloat16_t> *x = reinterpret_cast<cutlass::complex<bfloat16_t> *`。 [util.cu 第 1335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1335)

<a id="read-45d2740aca2e02"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::bfloat16_t> *x = reinterpret_cast<cutlass::complex<bfloat16_t> *`。 [util.cu 第 1956 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1956)

<a id="read-2743fff0572074"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1326 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1326)

<a id="read-9ce127b8d8924d"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1676 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1676)

<a id="read-20aac8f93992c6"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1812 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1812)

<a id="read-5f61b97156e672"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1949 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1949)

<a id="read-5d6c9896c56e65"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1325 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1325)

<a id="read-2d0a0ab57437dd"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1675 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1675)

<a id="read-da566565b8a536"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1811 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1811)

<a id="read-8cd3f2464a07ae"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1948 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1948)

<a id="read-54491573ee223d"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1326 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1326)

<a id="read-da17f11ab4cf89"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1676 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1676)

<a id="read-b731f320bea0f1"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1812 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1812)

<a id="read-a7ab511ff40512"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::half_t> *x = reinterpret_cast<cutlass::complex<half_t> *`。 [util.cu 第 1949 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1949)

<a id="read-34c083587335a2"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::tfloat32_t> *x = reinterpret_cast<cutlass::complex<tfloat32_t> *`。 [util.cu 第 1349 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1349)

<a id="read-a2fca35742157e"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::tfloat32_t> *x = reinterpret_cast<cutlass::complex<tfloat32_t> *`。 [util.cu 第 1348 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1348)

<a id="read-50c89479f57a78"></a> `cutlass::complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实际传入 `bytes.data()`。模板选择 `cutlass::tfloat32_t> *x = reinterpret_cast<cutlass::complex<tfloat32_t> *`。 [util.cu 第 1349 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1349)

<a id="read-3c0b6ced70e338"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `((problem.m() - 1 + ThreadblockShape::kM) / ThreadblockShape::kM), ((problem.n() - 1 + ThreadblockShape::kN) / ThreadblockShape::kN), 1`。 [rank_2k_grouped_problem_visitor.h 第 285 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L285)

<a id="read-f393350a543734"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `((problem.m() - 1 + ThreadblockShape::kM) / ThreadblockShape::kM), ((problem.n() - 1 + ThreadblockShape::kN) / ThreadblockShape::kN), 1`。 [rank_2k_grouped_problem_visitor.h 第 285 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L285)

<a id="read-c6936de0c59dfe"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `((problem.m() - 1 + ThreadblockShape::kM) / ThreadblockShape::kM), ((problem.n() - 1 + ThreadblockShape::kN) / ThreadblockShape::kN), 1`。 [rank_2k_grouped_problem_visitor.h 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L285)

<a id="read-793ad1b62d492c"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `0, 0, 0`。 [reduce_softmax_final.h 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/reduce_softmax_final.h#L136)

<a id="read-ddf3fd6debb8c2"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `0, 0, 0`。 [reduce_softmax_final.h 第 136 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/reduce_softmax_final.h#L136)

<a id="read-9340d9ff868445"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `0, 0, 0`。 [reduce_softmax_final.h 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/reduce_softmax_final.h#L136)

<a id="read-9413d5f19077aa"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `row, col, 0`。 [rank_2k_grouped_problem_visitor.h 第 366 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L366)

<a id="read-2aa9fab5181e38"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `row, col, 0`。 [rank_2k_grouped_problem_visitor.h 第 366 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L366)

<a id="read-b488b469d258e9"></a> `cutlass::gemm::GemmCoord`。以 M、N、K 顺序保存 GEMM 的三维坐标。实际传入 `row, col, 0`。 [rank_2k_grouped_problem_visitor.h 第 366 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/rank_2k_grouped_problem_visitor.h#L366)

<a id="read-7b8fd1d286f3bc"></a> `dependent_`。此处 `dependent_` 的定义为 `false`。常数只在当前模板、文件和编译条件中有效。 [dependent_false.hpp 第 84 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/dependent_false.hpp#L84)

<a id="read-72b4e147e7b193"></a> `dependent_`。此处 `dependent_` 的定义为 `false`。常数只在当前模板、文件和编译条件中有效。 [dependent_false.hpp 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/dependent_false.hpp#L84)

<a id="read-33625353bcdb0c"></a> `dependent_`。此处 `dependent_` 的定义为 `false`。常数只在当前模板、文件和编译条件中有效。 [dependent_false.hpp 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/dependent_false.hpp#L84)

<a id="read-c079e89554999d"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [trtllm_ar.py 第 529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L529)

<a id="read-4b3b6647c0b10b"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [trtllm_ar.py 第 729 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L729)

<a id="read-865bc99fb40cae"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [test_mnnvl_custom_comm.py 第 120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_mnnvl_custom_comm.py#L120)

<a id="read-1a0534738c6f4a"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [test_mnnvl_custom_comm.py 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_mnnvl_custom_comm.py#L142)

<a id="read-5129cccfa4228d"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [test_mnnvl_custom_comm.py 第 150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_mnnvl_custom_comm.py#L150)

<a id="read-1ee3ef37d6df23"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [test_mnnvl_custom_comm.py 第 152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_mnnvl_custom_comm.py#L152)

<a id="read-c2bb1e8828c39c"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [test_trtllm_allreduce_fusion_group_fp8_quant.py 第 352 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion_group_fp8_quant.py#L352)

<a id="read-6d5a21acad6129"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [cuda_ipc.py 第 250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/cuda_ipc.py#L250)

<a id="read-a739b89077d46a"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=group`。 [cuda_ipc.py 第 275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/cuda_ipc.py#L275)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
