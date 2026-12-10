# PORTABLE · 算法实参和分发对象（38）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-e49ae6663a15fd0"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_float.pass.cpp#L20)

<a id="operand-bd7c6df342650d7"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_float.pass.cpp#L21)

<a id="operand-3ad4e6483760344"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `big_not_lockfree_type, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_generic.pass.cpp#L26)

<a id="operand-616bac7a523302b"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed char, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_signed.pass.cpp#L20)

<a id="operand-a38002a71389ad5"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed short, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_signed.pass.cpp#L21)

<a id="operand-9a37b4086f3cdef"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed int, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_signed.pass.cpp#L22)

<a id="operand-7097855e7aa90ef"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed long, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_signed.pass.cpp#L23)

<a id="operand-007a1d2e2aad156"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed long long, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_signed.pass.cpp#L24)

<a id="operand-f2257cda690569c"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned char, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_unsigned.pass.cpp#L20)

<a id="operand-92d3187ca6d3348"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned short, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_unsigned.pass.cpp#L21)

<a id="operand-7cbe578fae71b84"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned int, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_unsigned.pass.cpp#L22)

<a id="operand-d71685a1b70397e"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned long, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_unsigned.pass.cpp#L23)

<a id="operand-3fc93484d2b052e"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned long long, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_unsigned.pass.cpp#L24)

<a id="operand-d4b99a5d8d814aa"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_float.pass.cpp#L20)

<a id="operand-177d1ba7eef6209"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_float.pass.cpp#L21)

<a id="operand-7c0928437125957"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `big_not_lockfree_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_generic.pass.cpp#L26)

<a id="operand-de842b9f4cde974"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed char`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L20)

<a id="operand-30f9ecc95175996"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed short`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L21)

<a id="operand-56cb2df7fdb0ee6"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L22)

<a id="operand-ce9d1399a111657"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L23)

<a id="operand-57c46363d3d9034"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `signed long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L24)

<a id="operand-fb3323fade2c71b"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned char`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L20)

<a id="operand-fd6e2573c28971a"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned short`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L21)

<a id="operand-fc2ffd0f6e00c81"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L22)

<a id="operand-b891a3bc948c267"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L23)

<a id="operand-3d85f680f8b55fa"></a> `kernel_invoker`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `unsigned long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L24)

<a id="operand-7f1e8d377f0840f"></a> `la_decode_kernel_big_batch_pretranspose`。计算自然指数。实参 `-cutlass.Float32(decay_scales[i_h]), fastmath=USE_FAST_MATH`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L333)

<a id="operand-9fab7be6e84553f"></a> `la_decode_kernel_big_batch_pretranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `v_src, v_idx % 32, mask=-1, mask_and_clamp=31`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L376)

<a id="operand-ffbc4d148ccfb8f"></a> `la_decode_kernel_small_batch_pretranspose`。计算自然指数。实参 `r_decay_scale, fastmath=USE_FAST_MATH`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L125)

<a id="operand-60a1f3914924467"></a> `la_decode_kernel_small_batch_pretranspose`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `v_src, v_idx % 32, mask=-1, mask_and_clamp=31`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L212)

<a id="operand-df628e05eb76236"></a> `layernorm`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/norm.cu#L253)

<a id="operand-3213806e4f1a047"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1326)

<a id="operand-424d3b6c9ace134"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1326)

<a id="operand-fa72c53c3c0edff"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1335)

<a id="operand-22a2a20a40e1794"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1335)

<a id="operand-deea168fbf9550f"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1349)

<a id="operand-fb18b7527c608e7"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1349)

<a id="operand-d3214e0a2c692bd"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1501)

<a id="operand-73f1416ef70b95f"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1502)

<a id="operand-5df58a735eaf787"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1513)

<a id="operand-96372bae939f446"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1514)

<a id="operand-8d39e049556efee"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1525)

<a id="operand-b19076f59887987"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1536)

<a id="operand-82dfda86049e911"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1547)

<a id="operand-b91a3df9ed77d18"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1325)

<a id="operand-1282b689ec10941"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1325)

<a id="operand-c5a3ac1a2d311db"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1334)

<a id="operand-075e2b88ab03ff1"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1334)

<a id="operand-c32fd33b7f479fc"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1348)

<a id="operand-9aa28e16a3cac63"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1348)

<a id="operand-79e0b0cbbfe3b7e"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1500)

<a id="operand-caec05ff2707057"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1501)

<a id="operand-d67666189c99e25"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1512)

<a id="operand-2951315a3f341be"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1513)

<a id="operand-59881c2da65e2e2"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1524)

<a id="operand-17875773f48a97f"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1535)

<a id="operand-2fe35fc3bf9d0b6"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1546)

<a id="operand-524f2bf2faaef87"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1326)

<a id="operand-4ad781e28075e68"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1326)

<a id="operand-d9eda9731ebc95b"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1335)

<a id="operand-d619a793278fb6e"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1335)

<a id="operand-46d9deea129930d"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1349)

<a id="operand-f610c50ecb98d02"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1349)

<a id="operand-867fa08d25b4ef1"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1501)

<a id="operand-c9351c7c2676bd9"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1502)

<a id="operand-84670401b62e41e"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1513)

<a id="operand-de4ccd604ef2f7d"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1514)

<a id="operand-9993c179045b353"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1525)

<a id="operand-5f6447902ada74b"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1536)

<a id="operand-b00a77130e90290"></a> `lexical_cast`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/util.cu#L1547)

<a id="operand-c8d29df338db089"></a> `load_relaxed_device_non_volatile`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/atomic_codegen/atomic_load_non_volatile.cu#L5)

<a id="operand-dc0b55ab1fd7ccd"></a> `localized_array`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `item.place.mem_create(&item.alloc_handle, item.size)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L268)

<a id="operand-5c4a2c5e5302e6e"></a> `localized_array`。在断言启用情况下检查传入布尔条件。实参 `item.offset + item.size <= vm_total_size_bytes, "Allocation offset out of bounds"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L270)

<a id="operand-3825cef2ddc9354"></a> `localized_array`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuMemMap(base_ptr + item.offset, item.size, 0ULL, item.alloc_handle, 0ULL)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L271)

<a id="operand-4322f49e0282695"></a> `localized_array`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaDeviceCanAccessPeer(&set_access, d, item_dev)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L278)

<a id="operand-88cd150f738880b"></a> `localized_array`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuMemSetAccess(base_ptr + item.offset, item.size, &accessDesc[d], 1ULL)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L288)



<a id="operand-fa28c0b5de86955"></a> `lower_bound`。定位首个不小于目标值的元素。实参 `select_system(system), first, last, value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/binary_search.inl#L286)

<a id="operand-c3e171c55e32e9b"></a> `lower_bound`。定位首个不小于目标值的元素。实参 `select_system(system), first, last, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/binary_search.inl#L299)

<a id="operand-2eb71c0ee3a182b"></a> `lower_bound`。定位首个不小于目标值的元素。实参 `select_system(system1, system2, system3), first, last, values_first, values_last, output`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/binary_search.inl#L405)

<a id="operand-c84ad5389ee5258"></a> `lower_bound`。定位首个不小于目标值的元素。实参 `select_system(system1, system2, system3), first, last, values_first, values_last, output, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/binary_search.inl#L428)

<a id="operand-1ac0cefa31092ee"></a> `machine`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDeviceCount(&ndevices)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L48)

<a id="operand-0bc84db9dbda853"></a> `main`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[float(rank)], dtype=torch.float32, device=device`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/examples/01_basic/01_allreduce.py#L62)

<a id="operand-eec56988319f3cb"></a> `main`。以当前初始值和运算归约输入范围。实参 `data, data, nccl.SUM`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/examples/01_basic/01_allreduce.py#L65)

<a id="operand-b6ab42ed9dc849b"></a> `main`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[float(100 + rank)], dtype=torch.float32, device=device`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/examples/01_basic/02_send_recv.py#L68)





<a id="operand-e841a3325b10a6b"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `fabs(res - ref_res) < 0.0001, "Invalid result"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/09-dot-reduce.cu#L54)

<a id="operand-9d5b000b56a8ea0"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaHostAlloc(&row_offsets, (N + 1) * sizeof(size_t), cudaHostAllocMapped)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_csr.cu#L338)

<a id="operand-48f80cc4481a5f9"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaHostAlloc(&column_indices, nz * sizeof(size_t), cudaHostAllocMapped)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_csr.cu#L339)

<a id="operand-318e443b64962aa"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaHostAlloc(&values, nz * sizeof(double), cudaHostAllocMapped)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/cg_csr.cu#L340)

<a id="operand-bb201552e2c3d98"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `fabs(pi_val - 3.1415) < 0.1, "Invalid result"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/pi.cu#L51)

<a id="operand-f4fcaa0adf1d19d"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `cnt == ref_cnt, "Count mismatch"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/word_count_reduce.cu#L67)

<a id="operand-605f22dbd914ab3"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaMalloc(&dA, PART_SIZE * PART_CNT * sizeof(double))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/allocators/cap_tmp_buffers.cu#L28)

<a id="operand-c5938675f30bcc4"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaFree(dA)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/allocators/cap_tmp_buffers.cu#L55)

<a id="operand-866dd8e7d40911b"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDeviceCount(&device_count)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L22)

<a id="operand-428431cf2f3f22a"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&current_device)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L30)

<a id="operand-7d1619bdf1b7175"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&initial_device)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L116)

<a id="operand-f86985585c68ce2"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&after_activate)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L123)

<a id="operand-d9fa35a52b11ce0"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&initial_device)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L135)

<a id="operand-c6335fcccafb64c"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&new_device)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L143)

<a id="operand-6c47f8866e50e7d"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&restored_device)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L151)

<a id="operand-9955ed9b190de2d"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&new_device)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L158)

<a id="operand-5c6e070698f4718"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&restored_device)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L164)

<a id="operand-966b9975ced9b34"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDevice(&current_device)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L58)

<a id="operand-0b8628c7abc592f"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetCurrent(&initial_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L130)

<a id="operand-e902596cabaa87a"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetCurrent(&current_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L137)

<a id="operand-08ef958a35d0c27"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxFromGreenCtx(&green_driver_ctx, view.g_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L141)

<a id="operand-7f5c33e06185914"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(current_ctx, &current_ctx_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L144)

<a id="operand-bc016be73ccfd4b"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(green_driver_ctx, &green_ctx_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L145)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
