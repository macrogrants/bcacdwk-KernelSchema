# 接口的参数、形状和实际转调（5）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-aef9f8f9fd8df6"></a> 在本实现 `ThrID`。绑定 Layout（剩余模板参数见原行）。 [0t_mma_atom.md，370](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L370)

<a id="source-cefe5f6c078898"></a> 在本实现 `MathOperator`。绑定 cutlass::arch::OpMultiplyAdd（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，389](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L389)

<a id="source-40b11e8d59005c"></a> 在本实现 `OperatorClass`。绑定 std::conditional_t（剩余模板参数见原行）。 [cutlass_3x_backwards_compatibility.md，393](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cutlass_3x_backwards_compatibility.md#L393)

<a id="source-0f545b698c1320"></a> 在本实现 `CollectiveMainloop`。绑定 cutlass::gemm::collective::CollectiveBuilder（剩余模板参数见原行）。 [gemm_api_3x.md，119](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api_3x.md#L119)

<a id="source-951dc963f48ba7"></a> 在本实现 `Conv2dFpropKernel`。绑定 cutlass::conv::kernel::DefaultConv2dFprop（剩余模板参数见原行）。 [implicit_gemm_convolution.md，177](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/implicit_gemm_convolution.md#L177)

<a id="source-f78004ef835b79"></a> 在本实现 `Conv2dFpropKernel`。绑定 cutlass::conv::kernel::DefaultConv2dFprop（剩余模板参数见原行）。 [implicit_gemm_convolution.md，203](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/implicit_gemm_convolution.md#L203)

<a id="source-4208adbcec3f25"></a> 在本实现 `OperatorClass`。绑定 cutlass::arch::OpClassTensorOp（剩余模板参数见原行）。 [quickstart.md，368](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L368)

<a id="source-1d04ed5ea18fc6"></a> 在本实现 `StageCountType`。绑定 cutlass::gemm::collective::StageCountAuto（剩余模板参数见原行）。 [quickstart.md，371](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L371)

<a id="source-9b13880d26efb9"></a> 在本实现 `CollectiveMainloop`。绑定 cutlass::gemm::collective::CollectiveBuilder（剩余模板参数见原行）。 [quickstart.md，374](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L374)

<a id="source-0bf74862df74f8"></a> 在本实现 `FusionOperation`。绑定 cutlass::epilogue::fusion::LinearCombination（剩余模板参数见原行）。 [quickstart.md，685](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L685)

<a id="source-f318cc1abdeda8"></a> 在本实现 `CollectiveMainloop`。绑定 cutlass::gemm::collective::CollectiveBuilder（剩余模板参数见原行）。 [quickstart.md，710](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L710)

<a id="source-d2bf1203149c37"></a> 在本实现 `CollectiveMainloop`。绑定 cutlass::gemm::collective::CollectiveBuilder（剩余模板参数见原行）。 [quickstart.md，737](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L737)

<a id="source-8630f33ff297ac"></a> 入口 `main()` 转调 run_minimal_test.remote。静态转调只能确定调用链，不证明一次指定输入实际运行。 [run_minimal_tmem.py，56](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/run_minimal_tmem.py#L56)

<a id="source-96f3733d36e7fe"></a> `create_per_node_parquet_files(files,output_dir)`：该函数显式返回 output_dir。 [perf_summary_exporter.py，206](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L206)

<a id="source-9cd7f3837e4382"></a> 入口 `generate_scatter_plot(df,comm_type,coll_type,output_file)` 转调 plt.tight_layout。静态转调只能确定调用链，不证明一次指定输入实际运行。 [perf_summary_exporter.py，221](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L221)

<a id="source-13fb84a7753646"></a> 入口 `generate_combined_scatter_plot(df,comm_type,coll_type,output_file,max_cols)` 转调 plt.tight_layout。静态转调只能确定调用链，不证明一次指定输入实际运行。 [perf_summary_exporter.py，244](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L244)

<a id="source-a90cbc3619fafa"></a> 入口 `generate_histogram(df,comm_type,coll_type,output_file,message_size)` 转调 plt.tight_layout。静态转调只能确定调用链，不证明一次指定输入实际运行。 [perf_summary_exporter.py，280](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L280)

<a id="source-e23ee5b42d7dfc"></a> 入口 `generate_boxplot(df,comm_type,coll_type,output_file,message_size)` 转调 plt.tight_layout。静态转调只能确定调用链，不证明一次指定输入实际运行。 [perf_summary_exporter.py，305](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L305)

<a id="source-e26b300009b010"></a> 入口 `generate_visualizations(df,output_root,comm_type,coll_type)` 转调 summary_dir.mkdir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [perf_summary_exporter.py，447](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L447)

<a id="source-df4473e7032d70"></a> `get_log_files_and_output_dir()`：该函数显式返回 (files, output_dir_name)。 [perf_summary_exporter.py，46](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L46)

<a id="source-65cb657d8ddd68"></a> 入口 `sink(value,sink_buffer)` 转调 cuda.jit。静态转调只能确定调用链，不证明一次指定输入实际运行。 [device_side_benchmark.py，106](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/benchmarks/coop/device_side_benchmark.py#L106)

<a id="source-cb1b90307a1e9b"></a> `get_smid(typingctx)`：该函数显式返回 (sig, codegen)。 [device_side_benchmark.py，17](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/benchmarks/coop/device_side_benchmark.py#L17)

<a id="source-4038670643bb9b"></a> `typeof_struct(val,c)`：该函数显式返回 numba_type。 [_jit.py，152](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L152)

<a id="source-a89723fb06d773"></a> `struct_getitem(struct_val,idx)`：该函数显式返回 error_impl。 [_jit.py，167](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L167)

<a id="source-4c809ae254ad5e"></a> `type_descriptor_to_numba(td)`：该函数显式返回 td。 [_jit.py，327](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L327)

<a id="source-244c945eab1eae"></a> 入口 `_convert_type_descriptor_to_numba(td)` 转调 td.layout_key。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，353](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L353)

<a id="source-6c2e91cf257617"></a> `_numba_type_to_type_descriptor(numba_type)`：该函数显式返回 numba_type。 [_jit.py，416](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L416)

<a id="source-abbc0b1757a9a4"></a> 入口 `_infer_return_type(py_func,input_types)` 转调 numba.cuda.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，433](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L433)

<a id="source-9b5e544a29e006"></a> 入口 `_cached_compile(func,sig,abi_name)` 转调 numba.cuda.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，456](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L456)

<a id="source-bd5feba431e1fd"></a> 入口 `_compile_op_impl(cachable_op,input_types_tuple,output_type)` 转调 numba.cuda.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，472](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L472)

<a id="source-fc4022f54d103e"></a> 入口 `compile_op(op,input_types,output_type)` 转调 _compile_op_impl。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，512](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L512)

<a id="source-4e9b88abac7b41"></a> 入口 `compile(self,input_types,output_type)` 转调 compile_op。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，534](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L534)

<a id="source-a8815f743c750b"></a> `_detect_device_array_globals(func)`：该函数显式返回 state_arrays。 [_jit.py，587](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L587)

<a id="source-1de692a26c85ae"></a> `_detect_device_array_closures(func)`：该函数显式返回 state_arrays。 [_jit.py，608](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L608)

<a id="source-5adebad72fb436"></a> `visit_FunctionDef(self,node)`：该函数显式返回 node。 [_jit.py，659](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L659)

<a id="source-7a6458f419e752"></a> 入口 `_make_struct_type(struct_class_or_name,field_names,field_types)` 转调 cuda_registry.register_global。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，66](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L66)

<a id="source-7fab22bca8fa2b"></a> 入口 `_transform_function_ast(func,state_names)` 转调 compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，675](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L675)

<a id="source-ab290db757f940"></a> `_extract_state(func)`：该函数显式返回 (state_names, state_arrays)。 [_jit.py，745](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L745)

<a id="source-41cfd3d82d93f5"></a> 入口 `_compile_stateful_op(op,input_types,state_arrays,output_type)` 转调 numba.cuda.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，756](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L756)

<a id="source-c3ba1a5884a47d"></a> 入口 `compile(self,input_types,output_type)` 转调 _compile_stateful_op。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_jit.py，871](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L871)

<a id="source-b985c17969529b"></a> 入口 `_codegen_void_ptr_wrapper(context,builder,args,arg_specs,func_device,inner_sig)` 转调 context.compile_subroutine。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_odr_helpers.py，140](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_odr_helpers.py#L140)

<a id="source-c128ec773957b7"></a> 入口 `_create_void_ptr_wrapper(func,name,arg_specs,inner_sig)` 转调 cuda_jit。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_odr_helpers.py，205](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_odr_helpers.py#L205)

<a id="source-c25ae5d59de656"></a> `_get_arrays(d_in_keys,d_out_keys,d_in_values,d_out_values)`：该函数显式返回 (d_in_keys_array, d_out_keys_array, d_in_values_array, d_out_values_array)。 [_sort_common.py，31](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/algorithms/_sort/_sort_common.py#L31)

<a id="source-9b38fc68ff7475"></a> `compose_iterator_states(iterators)`：该函数显式返回 (combined, max_alignment, offsets)。 [_base.py，221](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_base.py#L221)

<a id="source-ed81402182b598"></a> `children(self)`：该函数显式返回 ()。 [_base.py，95](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_base.py#L95)

<a id="source-c31dc2994bd21d"></a> 入口 `_make_input_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_cache_modified.py，111](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_cache_modified.py#L111)

<a id="source-00e20c71973a60"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_cache_modified.py，89](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_cache_modified.py#L89)

<a id="source-e6e1d376360636"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_constant.py，60](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_constant.py#L60)

<a id="source-50d03560505f7a"></a> 入口 `_make_input_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_constant.py，78](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_constant.py#L78)

<a id="source-afd8bfbacbcca6"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_counting.py，60](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_counting.py#L60)

<a id="source-3b48be23b30c42"></a> 入口 `_make_input_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_counting.py，82](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_counting.py#L82)

<a id="source-ccb9d01515870f"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_discard.py，54](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_discard.py#L54)

<a id="source-4bd712cc3c70c9"></a> 入口 `_make_input_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_discard.py，70](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_discard.py#L70)

<a id="source-8e86d0f6404fbd"></a> 入口 `_make_output_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_discard.py，86](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_discard.py#L86)

<a id="source-35a27e2f1eeee0"></a> 入口 `_make_output_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_permutation.py，143](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_permutation.py#L143)

<a id="source-48286315876f8f"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_permutation.py，62](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_permutation.py#L62)

<a id="source-62b8a5945556db"></a> 入口 `_make_input_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_permutation.py，87](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_permutation.py#L87)

<a id="source-ab5fc5a49b9f10"></a> 入口 `_make_output_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_pointer.py，128](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_pointer.py#L128)

<a id="source-0498141c94f1fd"></a> `_clone_with_pointer(self,pointer_value)`：该函数显式返回 clone。 [_pointer.py，168](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_pointer.py#L168)

<a id="source-0a42747c681286"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_pointer.py，62](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_pointer.py#L62)

<a id="source-8b94f98c182c08"></a> 入口 `_make_input_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_pointer.py，96](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_pointer.py#L96)

<a id="source-8893d584cbd0ed"></a> 入口 `_make_output_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_reverse.py，103](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_reverse.py#L103)

<a id="source-1c5a31ed7f8866"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_reverse.py，51](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_reverse.py#L51)

<a id="source-f3c5d2dac4514d"></a> 入口 `_make_input_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_reverse.py，76](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_reverse.py#L76)

<a id="source-eee237b3ab115e"></a> 入口 `_get_compiled_op(self)` 转调 self._transform_op.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_transform.py，102](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_transform.py#L102)

<a id="source-495adf005242cc"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_transform.py，118](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_transform.py#L118)

<a id="source-b4dae15b771ad3"></a> 入口 `_make_input_deref_op(self)` 转调 self._get_compiled_op, compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_transform.py，142](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_transform.py#L142)

<a id="source-d9d9e6314f2d17"></a> 入口 `_make_output_deref_op(self)` 转调 self._get_compiled_op, compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_transform.py，182](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_transform.py#L182)

<a id="source-816153d847383d"></a> 入口 `_make_input_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_zip.py，115](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_zip.py#L115)

<a id="source-c81d78ec6f5758"></a> 入口 `_make_output_deref_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_zip.py，157](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_zip.py#L157)

<a id="source-f777eb663c8e33"></a> 入口 `_make_advance_op(self)` 转调 compile_cpp_to_ltoir。静态转调只能确定调用链，不证明一次指定输入实际运行。 [_zip.py，79](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/iterators/_zip.py#L79)

<a id="source-13bce2a02a7863"></a> `make_op_adapter(op)`：该函数显式返回 op。 [op.py，99](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/op.py#L99)

<a id="source-dfee1b9821b758"></a> `disk_cache(func)`：该函数显式返回 cacher, out。 [_caching.py，25](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/_caching.py#L25)

<a id="source-0995efc70840ad"></a> `emit_evt(self,node)`：该函数显式返回 evt_tmp。 [emitter_base.py，101](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/emitter_base.py#L101)

<a id="source-1ffa08f90631b3"></a> 入口 `emit_dag(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，115](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/emitter_base.py#L115)

<a id="source-6cc32578a53706"></a> 入口 `emit_node(self,node)` 转调 node.subgraph.node_metas_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，150](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/emitter_base.py#L150)

<a id="source-02b8cfaa2fd243"></a> 入口 `emit(self)` 转调 self.dag_ir.node_metas_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，74](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/emitter_base.py#L74)

<a id="source-c5417d887397c0"></a> `emit(self)`：该函数显式返回 (callback_name, callback_decl)。 [sm80_emitter.py，45](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/sm80_emitter.py#L45)

<a id="source-c39cd01854a932"></a> 入口 `__init__(self,operation,graph)` 转调 CollectiveEpilogue。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm90_emitter.py，86](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/sm90_emitter.py#L86)

<a id="source-d807b73069e7cc"></a> 入口 `emit(self)` 转调 self.collective_epilogue.emit。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm90_emitter.py，97](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/backend/sm90_emitter.py#L97)

<a id="source-1778786f92ff96"></a> 入口 `__init__(self,kwargs)` 转调 epilogue_thread_type。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，101](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/epilogue.py#L101)

<a id="source-d08f5f0589dc6f"></a> `add_imm(self,value)`：该函数显式返回 name。 [frontend_base.py，179](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L179)

<a id="source-c99060af4ab1a8"></a> `visit_Constant(self,node)`：该函数显式返回 name。 [python_ast.py，106](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/python_ast.py#L106)

<a id="source-506dcbeeaf78e0"></a> `visit_BinOp(self,node)`：该函数显式返回 name。 [python_ast.py，122](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/python_ast.py#L122)

<a id="source-fc7b09c3528e1a"></a> `visit_Assign(self,node)`：该函数显式返回 target。 [python_ast.py，136](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/python_ast.py#L136)

[返回接口的参数、形状和实际转调（5）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
