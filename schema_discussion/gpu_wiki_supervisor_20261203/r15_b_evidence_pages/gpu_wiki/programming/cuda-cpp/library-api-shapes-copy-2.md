# 接口的参数、形状和实际转调（2）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-61431bf585c9b4"></a> 在本实现 `LayoutA`。绑定 cutlass::layout::RowMajor（剩余模板参数见原行）。 [quickstart.md，665](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L665)

<a id="source-0cfd1c6a9a5d3b"></a> 在本实现 `LayoutB`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，666](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L666)

<a id="source-d11129722249dc"></a> 在本实现 `LayoutC`。绑定 cutlass::layout::ColumnMajor（剩余模板参数见原行）。 [quickstart.md，667](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L667)

<a id="source-2baec0881ff4f4"></a> `get_tensor_ptr(self,tensor_name,kwargs,is_output)`：该函数显式返回 tensor。 [epilogue.py，111](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/epilogue.py#L111)

<a id="source-da6ee591db9693"></a> 入口 `add_layout_node(self,op,kwargs,name)` 转调 LayoutNode。静态转调只能确定调用链，不证明一次指定输入实际运行。 [frontend_base.py，214](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/frontend_base.py#L214)

<a id="source-226c7f431f4f43"></a> `get_non_constant_stride(self,py_tuple)`：该函数显式返回 py_tuple。 [node.py，109](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L109)

<a id="source-1242994370a657"></a> `get_stride_mnl(self)`：该函数显式返回 stride。 [node.py，122](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L122)

<a id="source-32c6ae680c2934"></a> 入口 `add_copy_before(self,layout_node_meta,target)` 转调 self.layout_nodes_worklist.append。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_layout_elimination.py，130](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_layout_elimination.py#L130)

<a id="source-96d79718b540b2"></a> 入口 `add_copy_after(self,layout_node_meta,target)` 转调 self.layout_nodes_worklist.append。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_layout_elimination.py，144](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_layout_elimination.py#L144)

<a id="source-0363fb7f98045c"></a> 入口 `propagate_to_users(self,layout_node_meta,node)` 转调 layout_node_meta.apply_to_user, layout_node_meta.get_inverse_node。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_layout_elimination.py，159](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_layout_elimination.py#L159)

<a id="source-3ecae64c49c896"></a> 入口 `propagate_to_inputs(self,layout_node_meta,node)` 转调 layout_node_meta.apply_to_input, layout_node_meta.get_inverse_node。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_layout_elimination.py，190](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_layout_elimination.py#L190)

<a id="source-434cbcb1b98df6"></a> 入口 `get_all_layout_nodes(self)` 转调 self.dag_ir.node_metas_topological_order, layout_nodes.append。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_layout_elimination.py，69](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_layout_elimination.py#L69)

<a id="source-15731ea0dbe9e7"></a> 入口 `trace(fn,example_tensors)` 转调 EpilogueFunctor, epilogue_functor.trace。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，117](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/epilogue/epilogue.py#L117)

<a id="source-2670087cf627d6"></a> `get_tensor_ptr(self,tensor_name,kwargs,is_output)`：该函数显式返回 tensor。 [epilogue.py，112](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/epilogue.py#L112)

<a id="source-84b94f82bae02e"></a> `get_tensor_ptr(self,tensor_name,kwargs,is_output)`：该函数显式返回 tensor。 [epilogue.py，112](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/epilogue.py#L112)

<a id="source-7a43c3cd83791f"></a> 入口 `add_layout_node(self,op,kwargs,name)` 转调 LayoutNode。静态转调只能确定调用链，不证明一次指定输入实际运行。 [frontend_base.py，224](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L224)

<a id="source-b9fb68dd3f7719"></a> 入口 `add_layout_node(self,op,kwargs,name)` 转调 LayoutNode。静态转调只能确定调用链，不证明一次指定输入实际运行。 [frontend_base.py，224](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L224)

<a id="source-03f38f75fb79e2"></a> `get_non_constant_stride(self,py_tuple)`：该函数显式返回 py_tuple。 [node.py，122](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L122)

<a id="source-5845316a8fc67e"></a> `get_non_constant_stride(self,py_tuple)`：该函数显式返回 py_tuple。 [node.py，122](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L122)

<a id="source-5006c87af6c89e"></a> `get_stride_mnl(self)`：该函数显式返回 stride。 [node.py，135](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L135)

<a id="source-68526bf0c6425a"></a> `get_stride_mnl(self)`：该函数显式返回 stride。 [node.py，135](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L135)

<a id="source-aef87f92fa4f2c"></a> 入口 `trace(fn,example_tensors)` 转调 EpilogueFunctor, epilogue_functor.trace。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，117](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/epilogue/epilogue.py#L117)

<a id="source-78c7ec9584134a"></a> 入口 `trace(fn,example_tensors)` 转调 EpilogueFunctor, epilogue_functor.trace。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，117](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/epilogue/epilogue.py#L117)

<a id="source-2aea5a3311b32f"></a> 入口 `__init__(self,fn,arg_names,configs,key,reset_to_zero,restore_value,pre_hook,post_hook,prune_configs_by,warmup,rep,use_cuda_graph,d` 转调 do_bench_cudagraph。静态转调只能确定调用链，不证明一次指定输入实际运行。 [autotuner.py，21](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/ref/autotuner.py#L21)

<a id="source-420ec5f0e745db"></a> `autotune(configs,key,prune_configs_by,reset_to_zero,restore_value,pre_hook,post_hook,warmup,rep,use_cuda_graph,do_bench,cache_resu`：该函数显式返回 decorator。 [autotuner.py，393](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/ref/autotuner.py#L393)

<a id="source-58204845044f70"></a> 入口 `_load_cuda_backend()` 转调 _get_torch_cuda_major。静态转调只能确定调用链，不证明一次指定输入实际运行。 [__init__.py，28](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/bindings/python/nixl-meta/nixl/__init__.py#L28)

<a id="source-e3fc41f5c0a2a6"></a> `partition_by_name(fns)`：该函数显式返回 ans。 [generate.py，341](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/generate.py#L341)

<a id="source-278f3421698388"></a> `load_checkpoint(path,device)`：该函数显式返回 state_dict。 [eval.py，28](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/training/src/eval.py#L28)

<a id="source-b44144690dc085"></a> `load_checkpoint(path,device)`：该函数显式返回 state_dict。 [eval.py，28](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/training/src/eval.py#L28)

[返回接口的参数、形状和实际转调（2）专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)
