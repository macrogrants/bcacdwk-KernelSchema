# PORTABLE · 配置、输入和返回的关系（1）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-c84906aeb88c44"></a> 接口 `multi_param_move_ctor` 在省略对应参数时使用 `int`=`0`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L75)

<a id="body-db1fd34391985d"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(CustomMoveAssign&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/moveconstructible.h#L31)

<a id="body-49c911f3948d7a"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(const_move_assign_and_default_ops&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L138)

<a id="body-f9242b9614a440"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(const_move_assignment&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L93)

<a id="body-ff2a054636ce52"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(const_move_assignment&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L98)

<a id="body-f6e7984b79813c"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(const_move_ctor&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L58)

<a id="body-333495485ce162"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(copy_with_mutable_parameter&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L88)

<a id="body-4243afce2d6d4b"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(cpp03_friendly const&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L52)

<a id="body-1dc461a965268d"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(cv_move_assign_and_default_ops&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L156)

<a id="body-5544ed0c9b7424"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(cv_move_assignment&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L103)

<a id="body-d157e5da7c83c0"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(cv_move_ctor&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L70)

<a id="body-6135e1f1c8276c"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(deleted_assignment_from_const_rvalue&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L165)

<a id="body-c6687429b521f6"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(multi_param_move_ctor&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L76)

<a id="body-e4df80b37bda20"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(not_quite_multi_param_move_ctor&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L82)

<a id="body-48bd56ec5e4b7d"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(volatile_move_assign_and_default_ops&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L146)

<a id="body-fe9c359094af4d"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(volatile_move_assign_and_default_ops&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L147)

<a id="body-fcc21edb536fdc"></a> 接口 `operator=` 在省略对应参数时使用 `operator`=`(volatile_move_ctor&&)`。显式调用值优先。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/type_classification/movable.h#L64)

<a id="body-e11f53acfcde29"></a> 该输入/中间配置 `CUDA_DEVICES` 从 `['cuda:0']` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L60)

<a id="body-bd5d3edd6106b9"></a> 该输入/中间配置 `CUDA_DEVICES` 从 `['cuda:0']` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L29)

<a id="body-bcb8964272277d"></a> 该输入/中间配置 `CUDA_DEVICES` 从 `['cuda:0']` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L27)

<a id="body-20d7994d4404c0"></a> 该输入/中间配置 `_TMA_COLS_PER_STAGE` 从 `_TMA_NUM_CONSUMER_WARPS * _TMA_COL_TILE` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L807)

<a id="body-81e08d9e612b94"></a> 该输入/中间配置 `implicit_gemm_size` 从 `cutlass_bindings.conv.implicit_gemm_problem_size(conv_kind, arguments.problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/conv2d.py#L301)

<a id="body-51ca73dc41b6b9"></a> 该输入/中间配置 `implicit_gemm_size` 从 `cutlass_bindings.conv.implicit_gemm_problem_size(conv_kind, arguments.problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/conv2d.py#L301)

<a id="body-08016bd46d376f"></a> 该输入/中间配置 `implicit_gemm_size` 从 `cutlass_bindings.conv.implicit_gemm_problem_size(conv_kind, arguments.problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/conv2d.py#L301)

<a id="body-83fa63c6bde20f"></a> 该输入/中间配置 `tensor_A_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_a_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/conv2d.py#L256)

<a id="body-a61c5d8f92fb14"></a> 该输入/中间配置 `tensor_A_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_a_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/conv2d.py#L256)

<a id="body-266fa33d283814"></a> 该输入/中间配置 `tensor_A_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_a_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/conv2d.py#L256)

<a id="body-f3e5cdc2de080e"></a> 该输入/中间配置 `tensor_B_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_b_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/conv2d.py#L259)

<a id="body-383c29a912f41b"></a> 该输入/中间配置 `tensor_B_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_b_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/conv2d.py#L259)

<a id="body-17f2e84aee154a"></a> 该输入/中间配置 `tensor_B_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_b_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/conv2d.py#L259)

<a id="body-f0b0f2cf908f5b"></a> 该输入/中间配置 `tensor_C_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_extent(conv_kind, problem_size).at(3)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/conv2d.py#L263)

<a id="body-9e08f4e90cdbc4"></a> 该输入/中间配置 `tensor_C_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_extent(conv_kind, problem_size).at(3)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/conv2d.py#L263)

<a id="body-7ce9548df55a4c"></a> 该输入/中间配置 `tensor_C_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_extent(conv_kind, problem_size).at(3)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/conv2d.py#L263)

<a id="body-4061046f8ee972"></a> 该输入/中间配置 `tensor_C_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/conv2d.py#L267)

<a id="body-35ee20261e2c29"></a> 该输入/中间配置 `tensor_C_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/conv2d.py#L267)

<a id="body-a237cd24bdbdbb"></a> 该输入/中间配置 `tensor_C_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/conv2d.py#L267)

<a id="body-a4932c15e4be13"></a> 该输入/中间配置 `tensor_D_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/40_cutlass_py/customizable/conv2d.py#L271)

<a id="body-14bae47044f59d"></a> 该输入/中间配置 `tensor_D_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/40_cutlass_py/customizable/conv2d.py#L271)

<a id="body-3d38ec31a2bd65"></a> 该输入/中间配置 `tensor_D_size` 从 `cutlass_bindings.conv.implicit_gemm_tensor_c_size(conv_kind, problem_size)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/40_cutlass_py/customizable/conv2d.py#L271)

<a id="body-210f58e40c3355"></a> 该输入/中间配置 `tensor_size` 从 `int(tensor.shape[1] * tensor.element_size())` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/python/expanded_two_peers.py#L84)

<a id="body-bb63cda9a73c16"></a> 该输入/中间配置 `this._device_id` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_cppgen/__init__.py#L163)

<a id="body-b2a8bcf4a9eaea"></a> 该输入/中间配置 `this._device_id` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_cppgen/__init__.py#L163)

<a id="body-a7a9b6ea2143bc"></a> 该输入/中间配置 `this._device_id` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/__init__.py#L163)

<a id="body-3bc9575d0bb971"></a> 该输入/中间配置 `this._device_id` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/__init__.py#L163)

<a id="body-4ca78993acbc27"></a> 该输入/中间配置 `this._device_id` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/982748aa7356fa838c2ea4994ddcb0b2a4b4cefa/python/cutlass_cppgen/__init__.py#L163)

<a id="body-979fd928e222c6"></a> 该输入/中间配置 `this._device_id` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_cppgen/__init__.py#L163)

<a id="body-fa229325a52ab7"></a> 该输入/中间配置 `this._device_id` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/__init__.py#L163)

<a id="body-b6762ab5d6de0e"></a> 该输入/中间配置 `this._device_id` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/__init__.py#L161)

<a id="body-60882a92d216e6"></a> 该输入/中间配置 `world_size` 从 `torch.cuda.device_count()` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single_ray.py#L123)

<a id="body-c7483e89029b6b"></a> `& at`。返回 `& at` 中的 `idx[Dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L269)

<a id="body-13715cfdf146c7"></a> `& at`。返回 `& at` 中的 `idx[Dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L279)

<a id="body-51df0569af70b7"></a> `& at`。返回 `& at` 中的 `idx[Dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L279)

<a id="body-c30a1a2371751c"></a> `& at`。返回 `& at` 中的 `idx[Dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L289)

<a id="body-7742d9eafbfa1b"></a> `& at`。返回 `& at` 中的 `idx[dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L274)

<a id="body-a352b0d6b4d52c"></a> `& at`。返回 `& at` 中的 `idx[dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L284)

<a id="body-f35f89ae7eef6d"></a> `& at`。返回 `& at` 中的 `idx[dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L284)

<a id="body-b469f10e5b5dbb"></a> `& at`。返回 `& at` 中的 `idx[dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L294)

<a id="body-9dc334e76e9013"></a> `& operator<<`。返回 `& operator<<` 中的 `out << bfloat16_t(x)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/bfloat16.cuh#L211)

<a id="body-f43d73bf81414f"></a> `& operator[]`。返回 `& operator[]` 中的 `idx[dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L252)

<a id="body-fa068f1a3c89f9"></a> `& operator[]`。返回 `& operator[]` 中的 `idx[dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/coord.h#L255)

<a id="body-2a88792c86078e"></a> `& operator[]`。返回 `& operator[]` 中的 `idx[dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L262)

<a id="body-75f9e624b899ca"></a> `& operator[]`。返回 `& operator[]` 中的 `idx[dim]`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/coord.h#L265)

<a id="body-4d58369bc57ef7"></a> `ArtifactManager.__init__`。该输入/中间配置 `self.compiled_cache_device` 从 `{}` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/compiler.py#L162)

<a id="body-217fb1328ff94e"></a> `ArtifactManager.__init__`。该输入/中间配置 `self.compiled_cache_device` 从 `{}` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/compiler.py#L159)

<a id="body-1fffa5fe04b688"></a> `ArtifactManager.__init__`。该输入/中间配置 `self.compiled_cache_device` 从 `{}` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/compiler.py#L162)

<a id="body-c29834063a5c2f"></a> `BatchDecodeMlaWithPagedKVCacheWrapper.run`。该输入/中间配置 `device_arch` 从 `major * 10 + minor` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2175)

<a id="body-16e374b1e482d2"></a> `CHECK_NVRTC`。该输入/中间配置 `(err, logsize)` 从 `nvrtc.nvrtcGetProgramLogSize(prog)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/_nvrtc.py#L15)

<a id="body-20933762af34a1"></a> `CacheModifiedInputIterator._make_advance_op`。返回 `CacheModifiedInputIterator._make_advance_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_cache_modified.py#L104)

<a id="body-b03fe929ea5180"></a> `CacheModifiedInputIterator._make_input_deref_op`。返回 `CacheModifiedInputIterator._make_input_deref_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_cache_modified.py#L129)

<a id="body-bf7ae0d549fd0e"></a> `ChunkDeltaRulePreScanFused.__init__`。该输入/中间配置 `self.acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L103)

<a id="body-8f95d148e03503"></a> `ChunkDeltaRulePreScanFused.__init__`。该输入/中间配置 `self.gk_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L102)

<a id="body-9762f66290b087"></a> `ChunkDeltaRulePreScanFused.__init__`。该输入/中间配置 `self.k_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L99)

<a id="body-ff1cf63a9078f4"></a> `ChunkDeltaRulePreScanFused.__init__`。该输入/中间配置 `self.u_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L101)

<a id="body-21cfd9f29d1d78"></a> `ChunkDeltaRulePreScanFused.__init__`。该输入/中间配置 `self.w_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L100)

<a id="body-d633cd0a3e128c"></a> `Communicator.initialize`。该输入/中间配置 `self._device` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L1070)

<a id="body-801488e1944cc4"></a> `ConstantIterator._make_advance_op`。返回 `ConstantIterator._make_advance_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_constant.py#L71)

<a id="body-670d78c7130f3b"></a> `ConstantIterator._make_input_deref_op`。返回 `ConstantIterator._make_input_deref_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_constant.py#L91)

<a id="body-86798333b5a838"></a> `Conv2dArguments.initialize`。该输入/中间配置 `self.device_workspace` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/conv2d_operation.py#L183)

<a id="body-a8ecfb91b0cdbd"></a> `Conv2dArguments.initialize`。该输入/中间配置 `self.device_workspace` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/conv2d_operation.py#L183)

<a id="body-8ad97e04b1617a"></a> `Conv2dArguments.initialize`。该输入/中间配置 `self.device_workspace` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/conv2d_operation.py#L181)

<a id="body-d3186b200fff93"></a> `CountingIterator._make_advance_op`。返回 `CountingIterator._make_advance_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_counting.py#L75)

<a id="body-c643f35100c3bd"></a> `CountingIterator._make_input_deref_op`。返回 `CountingIterator._make_input_deref_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_counting.py#L95)

<a id="body-57e37b212db59b"></a> `DecodingCGCache`。该输入/中间配置 `device` 从 `None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L609)

<a id="body-1efbd6278aeb95"></a> `DiscardIterator._make_advance_op`。返回 `DiscardIterator._make_advance_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_discard.py#L63)

<a id="body-b316323a8764a8"></a> `DiscardIterator._make_input_deref_op`。返回 `DiscardIterator._make_input_deref_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_discard.py#L79)

<a id="body-2d88d29f9c0661"></a> `DiscardIterator._make_output_deref_op`。返回 `DiscardIterator._make_output_deref_op` 中的 `Op(operator_type=OpKind.STATELESS, name=symbol, ltoir=ltoir, extra_ltoirs=[])`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_discard.py#L95)

<a id="body-76206ef4fdd984"></a> `GatewayMeasurement.request_for`。返回 `GatewayMeasurement.request_for` 中的 `shape_batch_request(self.request, self.batches[index])`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/gateway_measurement.py#L37)

<a id="body-b451536dd5ee94"></a> `GemmArguments2x.initialize`。该输入/中间配置 `device_workspace` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L342)

<a id="body-d85a7365f3489d"></a> `GemmArguments2x.initialize`。该输入/中间配置 `device_workspace` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L342)

<a id="body-ad00f149c6ba7e"></a> `GemmArguments2x.initialize`。该输入/中间配置 `device_workspace` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L339)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
