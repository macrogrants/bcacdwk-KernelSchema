# PORTABLE primitives · 复合类型与条件选择（17）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-751ba19dd75e51b"></a> `SimtPolicy`。旧版生成头的源码视图 生效时，`WarpShape::kN` 可被 `MmaSimtPolicy::WarpShape::kColumn` 整除。 [原特化第 l00067 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/simt__policy_8h_source.html#l00067)

<a id="pred-448708110171c8b"></a> `SubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 362 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L362)

<a id="pred-a6eb765ce30828f"></a> `SubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 362 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/subbyte_reference.h#L362)

<a id="pred-402d01e7557647b"></a> `SubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L362)

<a id="pred-dcc80df6e780fff"></a> `SubbyteReference`。旧版生成头的源码视图 生效时，`sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [原特化第 l00301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/subbyte__reference_8h_source.html#l00301)

<a id="pred-e0b7c3facbe7d12"></a> `TensorRef`。旧版生成头的源码视图 生效时，`kRank` 必须大于 `0`。 [原特化第 l00189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tensor__ref_8h_source.html#l00189)

<a id="pred-3b968d8c38b9ea2"></a> `TensorView`。旧版生成头的源码视图 生效时，`kRank` 必须大于 `0`。 [原特化第 l00105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tensor__view_8h_source.html#l00105)

<a id="pred-2ed49f8111048e6"></a> `TestKernel::operator()`。该表达式须保证不抛出异常；判定实参 `cuda::dynamic_shared_memory(config)`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/dynamic_shared_memory.cu#L29)

<a id="pred-eeadf285a4f06a8"></a> `TestbedGemvFp4SFDBase`。编译期类型判定 `sizeof_bits` 必须对 `ElementSFD` 成立。 [原特化第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L170)

<a id="pred-9ee2e51470ef82c"></a> `Transpose`。旧版生成头的源码视图 生效时，`kElementCount` 可被 `TransposeShape::kCount` 整除。 [原特化第 l00050 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00050)

<a id="pred-3002fc46df55515"></a> `TransposePitchLinearThreadMap2DThreadTile`。旧版生成头的源码视图 生效时，`Iterations::kCount` 必须为真。 [原特化第 l00736 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00736)

<a id="pred-b1f62fcbffdcd4d"></a> `TransposePitchLinearThreadMap2DThreadTile`。旧版生成头的源码视图 生效时，`kElementsPerAccess` 必须大于 `1`。 [原特化第 l00730 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00730)

<a id="pred-601e09fd3ab80f3"></a> `TransposePitchLinearThreadMapSimt`。旧版生成头的源码视图 生效时，`Iterations::kCount` 必须为真。 [原特化第 l00453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00453)

<a id="pred-8da7d0d22c0f5d5"></a> `TransposePitchLinearThreadMapSimt`。旧版生成头的源码视图 生效时，`kElementsPerAccess` 必须等于 `1`。 [原特化第 l00447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00447)

<a id="pred-ae901404a5df545"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `((Layouts::rank == rank) && ...)`。 [原特化第 113 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_zip.hpp#L113)

<a id="pred-2276b7ee7707752"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `((Layouts::rank == rank) && ...)`。 [原特化第 113 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/tensor_zip.hpp#L113)

<a id="pred-abacb9c925a90ac"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `((Layouts::rank == rank) && ...)`。 [原特化第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L116)

<a id="pred-3e2c7fb7ffa99bd"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `(is_layout<Layouts>::value && ...)`。 [原特化第 112 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_zip.hpp#L112)

<a id="pred-5edbfd7a6beb33f"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `(is_layout<Layouts>::value && ...)`。 [原特化第 112 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/tensor_zip.hpp#L112)

<a id="pred-559370dcc3dd893"></a> `ZipLayout`。参数包中的元素按折叠运算逐项检查 `(is_layout<Layouts>::value && ...)`。 [原特化第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L115)

<a id="pred-78b9b43fa380ae8"></a> `__concat_completion_signatures_impl::operator()`。条件分支 (!__valid_completion_signatures<_Ap>)，前项的 else 分支，条件分支 (!__valid_completion_signatures<_Bp>)，前项的 else 分支，条件分支 (!__valid_completion_signatures<_Cp>)，前项的 else 分支 生效时，排除以下情形（编译期类型判定 `__valid_completion_signatures` 必须对 `_Dp` 成立）。 [原特化第 272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/completion_signatures.cuh#L272)

<a id="pred-f667e4fb2e66e25"></a> `__iallocator::rebind`。编译分支 __CUDAX_EXECUTION_ANY_ALLOCATOR 生效时，编译期类型判定 `__same_as` 必须对 `_Other, value_type` 成立。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/any_allocator.cuh#L63)

<a id="pred-5e86ee3509fd494"></a> `__join_env_fn::operator()`。编译分支 __CUDAX___EXECUTION_ENV_CUH 生效时，编译期类型判定 `__nothrow_movable` 必须对 `_Env` 成立。 [原特化第 255 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/env.cuh#L255)

<a id="pred-27ac0a1151080c5"></a> `__join_env_fn::operator()`。编译分支 __CUDAX___EXECUTION_ENV_CUH 生效时，编译期类型判定 `__nothrow_movable` 必须对 `_First` 成立。 [原特化第 274 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/env.cuh#L274)

<a id="pred-85cf95ed4a3796f"></a> `__make_hierarchy::operator()`。编译分支 _CUDA___HIERARCHY_HIERARCHY_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK()，条件分支 (__can_stack<_UnitOrDefault, _Levels2...>)，前项的 else 分支，条件分支 (!_Reversed)，前项的 else 分支 生效时，编译期类型判定 `__can_stack` 必须对 `_UnitOrDefault, _Levels2...` 成立。 [原特化第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/hierarchy_dimensions.h#L103)

<a id="pred-3d96f06a1a394d7"></a> `cuda_kernel_desc::configure`。（编译期类型判定 `is_cufunction_or_cukernel` 必须对 `Fun` 成立）或（编译期类型判定 `is_invocable` 必须对 `Fun, Args...` 成立）。 [原特化第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L66)

<a id="pred-8f10410c6321529"></a> `cufile_driver_t::cufile_driver_attribute_range<_Attr> attribute_range`。编译分支 _CCCL_CTK_AT_LEAST(13, 0)，条件分支 (::cuda::std::is_same_v<_AttrEnum, ::CUFileSizeTConfigParameter_t>)，前项的 else 分支 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `_AttrEnum`。 [原特化第 198 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cufile/driver.cuh#L198)

<a id="pred-21bbbb0a004d76c"></a> `cufile_driver_t::set_attribute`。条件分支 (is_open())，前项的 else 分支，条件分支 (::cuda::std::is_same_v<_AttrEnum, ::CUFileSizeTConfigParameter_t>)，前项的 else 分支，条件分支 (::cuda::std::is_same_v<_AttrEnum, ::CUFileBoolConfigParameter_t>)，前项的 else 分支 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `_AttrEnum`。 [原特化第 275 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cufile/driver.cuh#L275)

<a id="pred-8b069c51af85453"></a> `cufile_driver_t::typename _Attr::type attribute`。条件分支 (::cuda::std::is_same_v<_AttrEnum, ::CUFileSizeTConfigParameter_t>)，前项的 else 分支，条件分支 (::cuda::std::is_same_v<_AttrEnum, ::CUFileBoolConfigParameter_t>)，前项的 else 分支，条件分支 (::cuda::std::is_same_v<_AttrEnum, ::CUfileDriverStatusFlags_t> || ::cuda::std::is_same_v<_AttrEnum, ::CUfileFeatureFlags_t>)，前项的 else 分支 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `_AttrEnum`。 [原特化第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cufile/driver.cuh#L150)

<a id="pred-9dc82638120fd15"></a> `divide_assert`。旧版生成头的源码视图 生效时，`Dividend` 可被 `Divisor` 整除。 [原特化第 l00096 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/fast__math_8h_source.html#l00096)

<a id="pred-5e01ea6ce83c162"></a> `dot_section::dot_section`。编译期类型判定 `is_move_assignable` 必须对 `dot_section` 成立。 [原特化第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/dot.cuh#L145)

<a id="pred-5bbc81c2f177581"></a> `dot_section::dot_section`。编译期类型判定 `is_move_constructible` 必须对 `dot_section` 成立。 [原特化第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/dot.cuh#L144)

<a id="pred-37ba83bcd014db8"></a> `get_completion_domain_t::__check_scheduler_domain`。编译分支 __CUDAX_EXECUTION_DOMAIN 生效时，编译期类型判定 `__same_as` 必须对 `Domain, __scheduler_domain_t<_Sch, const _Env&...>` 成立。 [原特化第 301 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/domain.cuh#L301)

<a id="pred-40684d63268f2f2"></a> `get_completion_domain_t::__get_declfn`。编译分支 __CUDAX_EXECUTION_DOMAIN，条件分支 (__callable<__read_query_t, const _Attrs&, const _Env&...>) 生效时，编译期类型判定 `__domain_like` 必须对 `__domain_t` 成立。 [原特化第 328 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/domain.cuh#L328)

<a id="pred-446b076ee41143e"></a> `get_completion_domain_t::__get_declfn`。编译分支 __CUDAX_EXECUTION_DOMAIN，条件分支 (__callable<__read_query_t, const _Attrs&, const _Env&...>)，前项的 else 分支，条件分支 (__callable<get_completion_scheduler_t<_Tag>, const _Attrs&, const _Env&...>)，条件分支 (__callable<__read_query_t, __sch_t, const _Env&...>) 生效时，编译期类型判定 `__domain_like` 必须对 `__domain_t` 成立。 [原特化第 341 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/domain.cuh#L341)

<a id="pred-8fa6fd5af8b7a9e"></a> `get_completion_scheduler_t::__check_domain`。编译分支 __CUDAX_EXECUTION_QUERIES，条件分支 (__callable<get_completion_domain_t<_Tag>, const _Attrs&, const _Env&...>) 生效时，编译期类型判定 `__same_as` 必须对 `__domain_t, __scheduler_domain_t<_Sch, const _Env&...>` 成立。 [原特化第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/queries.cuh#L240)

<a id="pred-2e452f5d2866224"></a> `get_completion_scheduler_t::__read_query_t::operator()`。编译分支 __CUDAX_EXECUTION_QUERIES 生效时，编译期类型判定 `__is_scheduler` 必须对 `decltype(__attrs.query(_GetComplSch{}))` 成立。 [原特化第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/queries.cuh#L167)

<a id="pred-cd73c4bfb9f54a0"></a> `get_completion_scheduler_t::__read_query_t::operator()`。编译分支 __CUDAX_EXECUTION_QUERIES 生效时，编译期类型判定 `__is_scheduler` 必须对 `decltype(__attrs.query(_GetComplSch{}, __env))` 成立。 [原特化第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/queries.cuh#L179)

<a id="pred-6a8058b53bd4d5d"></a> `get_domain_t::operator()`。编译分支 __CUDAX_EXECUTION_DOMAIN 生效时，编译期类型判定 `__domain_like` 必须对 `__domain_t` 成立。 [原特化第 235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/domain.cuh#L235)

<a id="pred-ff240ebdc775a46"></a> `get_domain_t::operator()`。编译分支 __CUDAX_EXECUTION_DOMAIN 生效时，编译期类型判定 `__domain_like` 必须对 `__domain_t` 成立。 [原特化第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/domain.cuh#L250)

<a id="pred-e1859865e3e9c46"></a> `get_stream_t::operator()`。编译分支 _CUDA___STREAM_GET_STREAM_H，编译分支 _CCCL_HAS_CTK() 生效时，该表达式须保证不抛出异常；判定实参 `__env.query(*this)`。 [原特化第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__stream/get_stream.h#L96)

<a id="pred-d868962daeee390"></a> `handle::handle`。条件分支 (f & handle_flags::non_null) 生效时，此特化执行编译期谓词 `f1 & handle_flags::non_null`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/handle.cuh#L107)

<a id="pred-8f603169beb5695"></a> `handle::operator=`。条件分支 (f & handle_flags::non_null) 生效时，此特化执行编译期谓词 `f1 & handle_flags::non_null`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/handle.cuh#L167)

<a id="pred-4d2dc85df562fdb"></a> `hierarchy`。编译分支 _CUDA___HIERARCHY_HIERARCHY_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `__can_stack` 必须对 `_BottomUnit, typename _LevelDescs::level_type...` 成立。 [原特化第 205 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/hierarchy_dimensions.h#L205)

<a id="pred-bb7656f37829bfb"></a> `hierarchy`。编译分支 _CUDA___HIERARCHY_HIERARCHY_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `__is_hierarchy_level` 必须对 `_BottomUnit` 成立。 [原特化第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/hierarchy_dimensions.h#L204)

<a id="pred-fa28887bb0ba3ef"></a> `hierarchy::__levels_range_static`。编译分支 _CUDA___HIERARCHY_HIERARCHY_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `__has_bottom_unit_or_level` 必须对 `_Unit, hierarchy<_BottomUnit, _LevelDescs...>` 成立。 [原特化第 219 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/hierarchy_dimensions.h#L219)

<a id="pred-090c69e6fed007b"></a> `hierarchy::__levels_range_static`。编译分支 _CUDA___HIERARCHY_HIERARCHY_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `__legal_unit_for_level` 必须对 `_Unit, _Level` 成立。 [原特化第 220 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/hierarchy_dimensions.h#L220)

<a id="pred-f4a660c491ad935"></a> `hierarchy::__levels_range_static`。编译分支 _CUDA___HIERARCHY_HIERARCHY_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `has_level` 必须对 `_Level` 成立。 [原特化第 218 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/hierarchy_dimensions.h#L218)

<a id="pred-3d11e250e98e029"></a> `hierarchy::level`。编译分支 _CUDA___HIERARCHY_HIERARCHY_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `has_level` 必须对 `_Level` 成立。 [原特化第 352 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/hierarchy_dimensions.h#L352)

<a id="pred-c7c12f315dbdc5f"></a> `kernel_config`。编译分支 _CUDA___LAUNCH_CONFIGURATION_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC) 生效时，编译期类型判定 `_And` 必须对 `is_base_of<__detail::launch_option, Options>...` 成立。 [原特化第 527 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L527)

<a id="pred-ad85dafcdff6701"></a> `kernel_config`。编译分支 _CUDA___LAUNCH_CONFIGURATION_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC) 生效时，编译期类型判定 `no_duplicate_options` 必须对 `Options...` 成立。 [原特化第 528 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L528)

<a id="pred-6881e1cedb6c3b6"></a> `kernel_ref`。编译分支 _CUDAX___KERNEL_KERNEL_REF 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `_Signature`。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__kernel/kernel_ref.cuh#L47)

<a id="pred-894776195344e93"></a> `kernel_ref<void(_Args...)>`。编译分支 _CUDAX___KERNEL_KERNEL_REF 生效时，参数包中的元素按折叠运算逐项检查 `(true && ... && ::cuda::std::is_trivially_copyable_v<_Args>)`。 [原特化第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__kernel/kernel_ref.cuh#L54)

<a id="pred-d653b481cecf356"></a> `on_t::operator()`。编译分支 __CUDAX_EXECUTION_ON 生效时，编译期类型判定 `__is_scheduler` 必须对 `_Sch` 成立。 [原特化第 181 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/on.cuh#L181)

<a id="pred-79387fb7cb9d0fc"></a> `on_t::operator()`。编译分支 __CUDAX_EXECUTION_ON 生效时，编译期类型判定 `__is_scheduler` 必须对 `_Sch` 成立。 [原特化第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/on.cuh#L190)

<a id="pred-6b8a986881d0932"></a> `packed_scale_t::packed_scale_t`。条件分支 (cutlass::platform::is_floating_point<QuantType>::value || cute::is_same_v<QuantType, cutlass::float_e2m1_t>) 生效时，（（（排除以下情形（要求无符号整数；实际模板参数 `ElementScale`））或（要求浮点类型；实际模板参数 `ElementScale`））或（`ElementScale`、`cutlass::float_e4m3_t` 必须满足“类型相同”））或（`ElementScale`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [原特化第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L193)

<a id="pred-2732e6a483f5167"></a> `packed_scale_t::packed_scale_t`。条件分支 (cutlass::platform::is_floating_point<QuantType>::value || cute::is_same_v<QuantType, cutlass::float_e2m1_t>)，前项的 else 分支，条件分支 (!std::is_unsigned_v<ElementScale>) 生效时，（（`QuantType` 必须满足整型条件）且（要求有符号类型；实际模板参数 `QuantType`））或（`QuantType`、`cutlass::int4b_t` 必须满足“类型相同”）。 [原特化第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L214)

<a id="pred-4a3967aca940c9d"></a> `packed_scale_t::packed_scale_t`。条件分支 (cutlass::platform::is_floating_point<QuantType>::value || cute::is_same_v<QuantType, cutlass::float_e2m1_t>)，前项的 else 分支，条件分支 (!std::is_unsigned_v<ElementScale>)，前项的 else 分支 生效时，（（（`QuantType` 必须满足整型条件）且（要求无符号整数；实际模板参数 `QuantType`））或（`QuantType`、`cutlass::uint4b_t` 必须满足“类型相同”））且（要求无符号整数；实际模板参数 `ElementScale`）。 [原特化第 234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L234)

<a id="pred-e8591280d0d00dc"></a> `repeat_scope::operator->*`。编译期类型判定 `is_invocable` 必须对 `Fun, context_t, size_t` 成立。 [原特化第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/repeat.cuh#L59)

<a id="pred-bedec37f35c3b4a"></a> `sparse_ptr`。排除以下情形（迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`）。 [原特化第 110 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_sparse.hpp#L110)

<a id="pred-849c447172eb27b"></a> `sparse_ptr`。排除以下情形（迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`）。 [原特化第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_sparse.hpp#L110)

<a id="pred-f4926982b9608e3"></a> `stream_adapter::~stream_adapter`。编译期类型判定 `is_move_assignable` 必须对 `stream_adapter` 成立。 [原特化第 160 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/allocators/adapters.cuh#L160)

<a id="pred-8fd3b75b834c4f1"></a> `stream_adapter::~stream_adapter`。编译期类型判定 `is_move_constructible` 必须对 `stream_adapter` 成立。 [原特化第 159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/allocators/adapters.cuh#L159)

<a id="pred-376dc0971d3813e"></a> `uninitialized_buffer`。编译分支 __CUDAX__CONTAINERS_UNINITIALIZED_BUFFER_H 生效时，编译期类型判定 `__contains_execution_space_property` 必须对 `_Properties...` 成立。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__container/uninitialized_buffer.cuh#L63)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
