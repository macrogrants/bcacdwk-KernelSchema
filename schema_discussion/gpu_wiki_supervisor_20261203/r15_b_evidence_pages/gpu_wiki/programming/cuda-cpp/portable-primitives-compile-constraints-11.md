# PORTABLE primitives · 编译时的形状与类型条件（11）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## host_launch_scope · `host_launch_scope::operator->*`

<a id="gate-793cb1943e3800d1"></a> 以下任选一项：（`fun_invocable_task_deps` 必须为真）；（`fun_invocable_task_non_void_deps` 必须为真）。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/host_launch_scope.cuh#L197)

## inner_shape · `ifdef UNITTESTED_FILE`

<a id="gate-d3f407f3767effe7"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(s)`、`box<2>` 必须满足“类型相同”。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/inner_shape.cuh#L97)

<a id="gate-b9e13f8f050cc15f"></a> 当 `编译分支 UNITTESTED_FILE` 生效时，`decltype(s)`、`box<3>` 必须满足“类型相同”。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/inner_shape.cuh#L109)

## int_tuple · `::ceil_div`

<a id="gate-6083af8edcf48399"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cutlass@e8ecfad7 第 330 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L330)

## int_tuple · `::decltype(auto) get`

<a id="gate-2bf4cbce621cca81"></a> `I` 必须等于 `0`。 [cutlass@e8ecfad7 第 56 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L56)

## int_tuple · `::fill_int_tuple_from`

<a id="gate-f5b32fdb7ac572c3"></a> 当 `条件分支 (is_static<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支，条件分支 (is_tuple<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支` 生效时，`tuple_size<remove_cvref_t<decltype(init)>>::value` 必须大于 `0`。 [cutlass@e8ecfad7 第 673 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L673)

## int_tuple · `::inner_product`

<a id="gate-e293d1f4d5d8b6e0"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cutlass@e8ecfad7 第 309 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L309)

## int_tuple · `::make_int_tuple`

<a id="gate-5787479125309a2a"></a> `N` 必须大于 `0`。 [cutlass@e8ecfad7 第 645 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L645)

## int_tuple · `::round_up`

<a id="gate-0a0275d8b9cd84ad"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cutlass@e8ecfad7 第 361 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L361)

## int_tuple · `::shape_div`

<a id="gate-91bab7aa2dff7d30"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，前项的 else 分支，条件分支 (is_tuple<IntTupleB>::value)，前项的 else 分支，条件分支 (is_static<IntTupleA>::value and is_static<IntTupleB>::value)` 生效时，以下任选一项：（`(IntTupleA::value % IntTupleB::value)` 必须等于 `0`）；（`(IntTupleB::value % IntTupleA::value)` 必须等于 `0`）。 [cutlass@e8ecfad7 第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L408)

<a id="gate-4baed28dde188edb"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cutlass@e8ecfad7 第 390 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L390)

## int_tuple · `::test_evenly_divides`

<a id="gate-eabc787af26d2742"></a> 当 `条件分支 (is_static<A>::value && is_static<B>::value)` 生效时，`decltype(result)` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L92)

<a id="gate-448fe4068c94c204"></a> 当 `条件分支 (is_constant<true, decltype(result)>::value)` 生效时，`size(a)` 必须等于 `size(logical_divide(make_layout(shape(a)), b))`。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L96)

## int_tuple · `Sort<seq<Vs...>, seq<Is...>>`

<a id="gate-7b506edc2b72d24e"></a> `sizeof...(Vs)` 必须等于 `sizeof...(Is)`。 [cutlass@e8ecfad7 第 602 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L602)

## int_tuple · `SortByKey<seq<Ks...>, seq<Vs...>, seq<Is...>>`

<a id="gate-aaa3def011e72f99"></a> `sizeof...(Ks)` 必须等于 `sizeof...(Is)`。 [cutlass@e8ecfad7 第 619 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L619)

<a id="gate-25a26a67002dd052"></a> `sizeof...(Ks)` 必须等于 `sizeof...(Vs)`。 [cutlass@e8ecfad7 第 618 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L618)

## integer_sequence · `::tuple_element_t<I, integer_sequence<T, Ints...>> get`

<a id="gate-a2f3ee9ecdff1cd1"></a> `I` 必须小于 `sizeof...(Ints)`。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/integer_sequence.hpp#L172)

## integral.pass · `::test_int_constructor`

<a id="gate-e3c4add3566ca062"></a> `Int`、`T` 必须满足“可转换到后者”。 [cccl@87686768 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/constructors/integral.pass.cpp#L25)

## integral_constant · `::safe_div`

<a id="gate-08c092e89228f9dc"></a> `t` 可被 `u` 整除。 [cutlass@e8ecfad7 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/integral_constant.hpp#L397)

## integral_ratio · `::log_2`

<a id="gate-439af4dd68f66f45"></a> `R<a,b>::den` 必须大于 `0`。 [cutlass@e8ecfad7 第 286 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/integral_ratio.hpp#L286)

<a id="gate-8f1595ee86c8aec6"></a> `R<a,b>::num` 必须大于 `0`。 [cutlass@e8ecfad7 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/integral_ratio.hpp#L285)

## integral_ratio · `R`

<a id="gate-1cf2abfe60ed7d9b"></a> `d` 必须不同于 `0`。 [cutlass@e8ecfad7 第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/integral_ratio.hpp#L55)

## interpreted_execution_policy · `interpreted_execution_policy`

<a id="gate-134cf098c2fb2df1"></a> `sizeof...(spec)` 可被 `2` 整除。 [cccl@87686768 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/interpreted_execution_policy.cuh#L48)

## invoke_selective_state_update_mtp · `::invokeSelectiveStateUpdateMTP`

<a id="gate-2c6a13b296486ee4"></a> 当 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_` 生效时，`DIM` 可被 `CTAS_PER_HEAD` 整除。 [flashinfer@0cb2bc9b 第 270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L270)

<a id="gate-666a1e9deb878f06"></a> 当 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_` 生效时，`DIM_PER_CTA` 可被 `kRowsPerPass` 整除。 [flashinfer@0cb2bc9b 第 271 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L271)

<a id="gate-704baf30d36cdda9"></a> 当 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_，编译分支 FLASHINFER_MAMBA_ENABLE_SM100，条件分支 (algorithm == SSUAlgorithm::kHorizontal)` 生效时，`HEADS_PER_GROUP` 可被 `HEADS_PER_CTA` 整除。 [flashinfer@0cb2bc9b 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L185)

<a id="gate-2703a9d3335c5af6"></a> 当 `编译分支 FLASHINFER_MAMBA_INVOKE_SELECTIVE_STATE_UPDATE_MTP_CUH_，条件分支 (PHILOX_ROUNDS > 0)` 生效时，`state_t`、`half` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/invoke_selective_state_update_mtp.cuh#L49)

## ipow.pass · `::test_type`

<a id="gate-8ed54ba5e3ee9583"></a> `decltype(cuda::ipow(B{}`、`E{})), B` 必须满足“类型相同”。 [cccl@87686768 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/ipow.pass.cpp#L28)

## is_specific_arch.pass · `::test`

<a id="gate-9ebbdc288066ad78"></a> `bool`、`decltype(cuda::__is_specific_arch(cuda::arch_id{}))` 必须满足“类型相同”。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/is_specific_arch.pass.cpp#L20)

## isqrt.pass · `::test_type`

<a id="gate-fe8523a95472ae63"></a> `decltype(cuda::isqrt(T{}))`、`T` 必须满足“类型相同”。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/isqrt.pass.cpp#L29)

## iterator_traits.compile.pass · `::test`

<a id="gate-64b377c48a26c109"></a> `typename IterTraits::difference_type 的字节数` 必须大于 `char 的字节数`。 [cccl@87686768 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/iterator_traits.compile.pass.cpp#L156)

<a id="gate-fb6c758256406b7d"></a> `typename IterTraits::difference_type 的字节数` 必须大于 `int 的字节数`。 [cccl@87686768 第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/iterator_traits.compile.pass.cpp#L178)

<a id="gate-3b805a10868317f9"></a> `typename IterTraits::difference_type 的字节数` 必须大于 `short 的字节数`。 [cccl@87686768 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/iterator_traits.compile.pass.cpp#L167)

<a id="gate-1ffc80529226972f"></a> `typename IterTraits::difference_type 的字节数` 最小为 `long long 的字节数`。 [cccl@87686768 第 209 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/iterator_traits.compile.pass.cpp#L209)

<a id="gate-0334ecb4f1b03273"></a> `typename IterTraits::difference_type 的字节数` 最小为 `long 的字节数`。 [cccl@87686768 第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/iterator_traits.compile.pass.cpp#L196)

## just · `::__just_t<just_error_t, set_error_t>::__sndr_base_t<_Ts...>`

<a id="gate-25c77e898fd773f3"></a> 当 `编译分支 __CUDAX_EXECUTION_JUST` 生效时，`sizeof...(_Ts)` 必须等于 `1`。 [cccl@87686768 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/just.cuh#L149)

## just · `::__just_t<just_stopped_t, set_stopped_t>::__sndr_base_t<_Ts...>`

<a id="gate-9ab0a9f864a44eb2"></a> 当 `编译分支 __CUDAX_EXECUTION_JUST` 生效时，`sizeof...(_Ts)` 必须等于 `0`。 [cccl@87686768 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/just.cuh#L156)

## kernel_checkpointing_ssu · `::checkpointing_ssu_kernel`

<a id="gate-16eec06e748ce11e"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`DIM` 可被 `D_SPLIT` 整除。 [flashinfer@0cb2bc9b 第 911 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L911)

<a id="gate-e072a30477a4c6ff"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`D_PER_CTA` 最小为 `32`。 [flashinfer@0cb2bc9b 第 913 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L913)

<a id="gate-b7f4d5e879afcd44"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`MAX_WINDOW` 最大为 `MMA_prop::K_BIG`。 [flashinfer@0cb2bc9b 第 918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L918)

<a id="gate-4473c4e0f16ee4ff"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`NPREDICTED` 最大为 `MAX_WINDOW`。 [flashinfer@0cb2bc9b 第 916 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L916)

## kernel_checkpointing_ssu · `::compute_and_store_output`

<a id="gate-88efc360b66655d9"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，以下任选一项：（`NUM_N_TILES` 必须等于 `1`）；（`NUM_N_TILES` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 587 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L587)

<a id="gate-4495baf047a31b91"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`input_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L507)

## kernel_checkpointing_ssu · `::compute_no_write_output`

<a id="gate-f144e10462f60d2c"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，以下任选一项：（`NUM_N_TILES` 必须等于 `1`）；（`NUM_N_TILES` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 798 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L798)

<a id="gate-6849b73624a0612a"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`input_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 693 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L693)

## kernel_checkpointing_ssu · `::exchange_ntile_state_store_global`

<a id="gate-68cb9a337588f18a"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`state_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L222)

## kernel_checkpointing_ssu · `::replay_state_mma`

<a id="gate-78c9a0e9630bf900"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`DSTATE` 可被 `N_PER_PASS` 整除。 [flashinfer@0cb2bc9b 第 307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L307)

<a id="gate-7e5472daebf6a778"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`D_PER_CTA` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 285 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L285)

<a id="gate-1287ab9c6e068508"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`D_PER_CTA` 最小为 `16`。 [flashinfer@0cb2bc9b 第 286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L286)

<a id="gate-ea45a85fe672263e"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`NUM_N_PASSES` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 402 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L402)

<a id="gate-2874a2ed7a113516"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_` 生效时，`input_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L284)

<a id="gate-8153716fcdfd450b"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_，条件分支 (kPhiloxF16)` 生效时，`state_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 458 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L458)

## kernel_checkpointing_ssu_8bit · `::add_init_out_8bit`

<a id="gate-f4ce6d731c823b00"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`D_PER_CTA` 必须等于 `64`。 [flashinfer@0cb2bc9b 第 951 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L951)

<a id="gate-b6dd9100e3933fa6"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`NUM_N_TILES * N_TILE` 必须等于 `D_PER_CTA`。 [flashinfer@0cb2bc9b 第 958 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L958)

<a id="gate-a8f7f8b5a21390f4"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`decltype(size(frag_B))::value` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 981 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L981)

<a id="gate-c9f9eeb827e44a77"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`state_t 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 950 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L950)

## kernel_checkpointing_ssu_8bit · `::checkpointing_ssu_kernel_8bit`

<a id="gate-f2e7dc329764abb0"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`D_PER_CTA` 必须等于 `64`。 [flashinfer@0cb2bc9b 第 1341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1341)

<a id="gate-bc9ac02d411cf3bd"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`MAX_WINDOW` 最大为 `MMA_prop::K_BIG`。 [flashinfer@0cb2bc9b 第 1336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1336)

<a id="gate-6160c358e3009b82"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`NPREDICTED` 最大为 `MAX_WINDOW`。 [flashinfer@0cb2bc9b 第 1335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1335)

<a id="gate-6475ebda4185d1eb"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`state_t 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1333)

## kernel_checkpointing_ssu_8bit · `::compute_no_write_output_8bit`

<a id="gate-e64deeb38cb2b8c8"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`D_PER_CTA` 必须等于 `64`。 [flashinfer@0cb2bc9b 第 1054 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1054)

<a id="gate-52a53023c4304648"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`NUM_N_TILES` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 1151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1151)

<a id="gate-dece68531b8c1777"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`input_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 1052 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1052)

<a id="gate-8eb69008d4a7ab79"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`state_t 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 1053 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L1053)

## kernel_checkpointing_ssu_8bit · `::compute_output_8bit`

<a id="gate-264838627b2be8f2"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`D_PER_CTA` 必须等于 `64`。 [flashinfer@0cb2bc9b 第 753 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L753)

<a id="gate-17507a8c571e2606"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`NPREDICTED_PAD_MMA_M * kDGroupsPerWarp` 必须等于 `32`。 [flashinfer@0cb2bc9b 第 897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L897)

<a id="gate-b4defe511aeb99ba"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`NUM_WARPS` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L754)

<a id="gate-b8884db23831a7d3"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`input_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 752 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L752)

## kernel_checkpointing_ssu_8bit · `::convert_layout_acc_Aregs_sm80`

<a id="gate-c251f3683898b9c5"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L178)

<a id="gate-a80120864221760c"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`decltype(rank(get<0>(acc_layout)))::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L180)

<a id="gate-61da92d1397be542"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`decltype(acc_layout 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L174)

<a id="gate-3bee53f2b947e4e2"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`decltype(acc_layout 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L176)

## kernel_checkpointing_ssu_8bit · `::encode_rn_8bit`

<a id="gate-d83d1591e3a5ab2a"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_，条件分支 (std::is_same_v<state_t, int8_t>)，前项的 else 分支` 生效时，`state_t`、`__nv_fp8_e4m3` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 131 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L131)

## kernel_checkpointing_ssu_8bit · `::encode_state_replay_8bit`

<a id="gate-409d56c37c681bbc"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`D_PER_CTA` 必须等于 `64`。 [flashinfer@0cb2bc9b 第 555 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L555)

<a id="gate-b57ca6903a457938"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`M_PER_WARP` 必须等于 `MMA_prop::M`。 [flashinfer@0cb2bc9b 第 560 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L560)

<a id="gate-385b3cb23cd660ed"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`input_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 552 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L552)

<a id="gate-8fe4a035f88e3ec5"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`state_t 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L553)

<a id="gate-208c1cdda7ee0fc4"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_，条件分支 (PHILOX_ROUNDS > 0)，条件分支 (std::is_same_v<state_t, int8_t>)，前项的 else 分支` 生效时，`state_t`、`__nv_fp8_e4m3` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 690 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L690)

## kernel_checkpointing_ssu_8bit · `::quant_max_8bit`

<a id="gate-0d401b1356fe726d"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_，条件分支 (std::is_same_v<state_t, int8_t>)，前项的 else 分支` 生效时，`state_t`、`__nv_fp8_e4m3` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L146)

## kernel_checkpointing_ssu_8bit · `::replay_state_mma_8bit_chain`

<a id="gate-23fd455fff21f2a8"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`D_PER_CTA` 必须等于 `64`。 [flashinfer@0cb2bc9b 第 269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L269)

<a id="gate-78e6d006f3e14625"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`MMA_prop::K_BIG` 必须等于 `16`。 [flashinfer@0cb2bc9b 第 386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L386)

<a id="gate-234ff914068ae7b6"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`M_PER_WARP` 必须等于 `MMA_prop::M`。 [flashinfer@0cb2bc9b 第 274 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L274)

<a id="gate-4971d9fcf49d0ae0"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`NUM_N_PASSES` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 385 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L385)

<a id="gate-1f2567acaf301dc9"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`decltype(size(a_kpair))::value` 必须等于 `8`。 [flashinfer@0cb2bc9b 第 413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L413)

<a id="gate-033ac0d0c2bfa0c6"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`decltype(size(frag_h))::value` 必须等于 `FRAG_SIZE`。 [flashinfer@0cb2bc9b 第 423 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L423)

<a id="gate-691ec69740b84432"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`input_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 266 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L266)

<a id="gate-835cc6166e696c9d"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`state_t 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 267 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L267)

## kernel_checkpointing_ssu_8bit · `::state_byte_of`

<a id="gate-e7bc9e1aa3823edb"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_，条件分支 (std::is_same_v<state_t, int8_t>)，前项的 else 分支` 生效时，`state_t`、`__nv_fp8_e4m3` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 117 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L117)

## kernel_checkpointing_ssu_8bit · `CheckpointingSsuStorage8bit`

<a id="gate-86286929cc53dd61"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_` 生效时，`state_t 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 47 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L47)

## kernel_checkpointing_ssu_common · `::add_D_skip`

<a id="gate-dc8accf8c97d8141"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`input_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 1314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1314)

## kernel_checkpointing_ssu_common · `::add_init_out`

<a id="gate-3ecdd89562250d77"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`state_t 的字节数` 必须不同于 `1`。 [flashinfer@0cb2bc9b 第 1489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1489)

## kernel_checkpointing_ssu_common · `::apply_dA_coeff`

<a id="gate-d6a5d0add72d2204"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，以下任选一项：（同时满足：（`MAX_WINDOW_PAD_MMA_K` 必须等于 `16`）；（`FRAG_A_SIZE` 必须等于 `8`））；（同时满足：（`MAX_WINDOW_PAD_MMA_K` 必须等于 `8`）；（`FRAG_A_SIZE` 必须等于 `4`））。 [flashinfer@0cb2bc9b 第 1151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1151)

## kernel_checkpointing_ssu_common · `::compute_CB_old_2warp`

<a id="gate-716cccdefae79370"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`MAX_WINDOW_PAD_MMA_K` 可被 `N_HALF` 整除。 [flashinfer@0cb2bc9b 第 987 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L987)

<a id="gate-c8b9b72e19f37bc8"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`NPREDICTED_PAD_MMA_M + MAX_WINDOW_PAD_MMA_K` 最大为 `CB_ROW_STRIDE`。 [flashinfer@0cb2bc9b 第 989 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L989)

## kernel_checkpointing_ssu_common · `::compute_CB_scaled_2warp`

<a id="gate-9103ec03ae0b7f38"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`N_HALF` 可被 `MMA_prop::N` 整除。 [flashinfer@0cb2bc9b 第 847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L847)

## kernel_checkpointing_ssu_common · `::compute_dB_scaling`

<a id="gate-38778f816348de1f"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`size(FragB{})` 必须等于 `DB_COEFFS_PER_LANE`。 [flashinfer@0cb2bc9b 第 1122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1122)

## kernel_checkpointing_ssu_common · `::convert_frag`

<a id="gate-c25d78624b3a7a7f"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_，条件分支 (std::is_same_v<src_t, dst_t>)，前项的 else 分支，条件分支 (sizeof(src_t) == sizeof(dst_t))，前项的 else 分支` 生效时，`dst_t 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 1242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1242)

## kernel_checkpointing_ssu_common · `::load_data`

<a id="gate-ac80aa8994ff8fa1"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`DSTATE` 可被 `INPUT_PACK` 整除。 [flashinfer@0cb2bc9b 第 729 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L729)

<a id="gate-ba65f7fb0307a8ef"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`D_PER_CTA` 可被 `INPUT_PACK` 整除。 [flashinfer@0cb2bc9b 第 730 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L730)

<a id="gate-33535332fd5ff669"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`MAX_WINDOW` 最大为 `warpSize`。 [flashinfer@0cb2bc9b 第 797 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L797)

## kernel_checkpointing_ssu_common · `::load_post_pdl_wait_data`

<a id="gate-4357351c0fd31369"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`DSTATE` 可被 `INPUT_PACK` 整除。 [flashinfer@0cb2bc9b 第 662 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L662)

<a id="gate-cf91c9c2639661c6"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`D_PER_CTA` 可被 `INPUT_PACK` 整除。 [flashinfer@0cb2bc9b 第 663 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L663)

## kernel_checkpointing_ssu_common · `::load_pre_pdl_wait_data`

<a id="gate-f2055e1613f5d1e0"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`DSTATE` 可被 `INPUT_PACK` 整除。 [flashinfer@0cb2bc9b 第 529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L529)

<a id="gate-e381f70e3060185f"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`D_PER_CTA` 可被 `INPUT_PACK` 整除。 [flashinfer@0cb2bc9b 第 530 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L530)

<a id="gate-bc91c631054f4989"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`MAX_WINDOW` 最大为 `warpSize`。 [flashinfer@0cb2bc9b 第 608 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L608)

## kernel_checkpointing_ssu_common · `::load_state_cta`

<a id="gate-1217fd25d4b68e1e"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`D_PER_CTA` 可被 `THR_ROWS` 整除。 [flashinfer@0cb2bc9b 第 443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L443)

<a id="gate-2b47f595a4103e4a"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`NUM_WARPS` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 432 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L432)

## kernel_checkpointing_ssu_common · `::load_state_per_warp`

<a id="gate-33d793ef2e468257"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`D_PER_CTA` 可被 `NUM_WARPS` 整除。 [flashinfer@0cb2bc9b 第 404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L404)

<a id="gate-d835380e5e6d3b53"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`NUM_WARPS` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L403)

## kernel_checkpointing_ssu_common · `::load_tile_async`

<a id="gate-3a626b40d400aef4"></a> 当 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_` 生效时，`SMEM_COLS` 可被 `VAL_COLS_PER_THREAD` 整除。 [flashinfer@0cb2bc9b 第 362 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L362)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
