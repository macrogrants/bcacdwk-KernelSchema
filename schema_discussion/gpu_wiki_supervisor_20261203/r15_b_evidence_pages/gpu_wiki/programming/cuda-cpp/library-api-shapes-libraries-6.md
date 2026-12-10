# 接口的参数、形状和实际转调（6）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-5e5018d8cfad07"></a> 入口 `visit_Call(self,node)` 转调 self.layout_fns.keys, self.add_layout_node。静态转调只能确定调用链，不证明一次指定输入实际运行。 [python_ast.py，146](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/frontend/python_ast.py#L146)

<a id="source-e60c5ca05ec157"></a> 入口 `nodes_topological_order(self)` 转调 nx.lexicographical_topological_sort。静态转调只能确定调用链，不证明一次指定输入实际运行。 [dag_ir.py，186](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/dag_ir.py#L186)

<a id="source-ee2c642462a312"></a> 入口 `node_metas_topological_order(self)` 转调 self.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [dag_ir.py，198](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/dag_ir.py#L198)

<a id="source-cfbcddd31728c5"></a> `argument_type(self)`：该函数显式返回 _Argument。 [node.py，65](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L65)

<a id="source-778c3beb6c42f5"></a> `_to_dot(self,graph,name)`：该函数显式返回 dot_graph。 [graph_drawer.py，111](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/graph_drawer.py#L111)

<a id="source-32bf8592365eae"></a> `_get_node_style(self,node)`：该函数显式返回 template。 [graph_drawer.py，65](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/graph_drawer.py#L65)

<a id="source-818791c1169214"></a> `_get_node_label(self,node)`：该函数显式返回 label。 [graph_drawer.py，81](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/graph_drawer.py#L81)

<a id="source-c496a24553196d"></a> 入口 `sm80_set_argument_type(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，114](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_argument_type.py#L114)

<a id="source-85dd945a477e50"></a> 入口 `call(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，62](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_argument_type.py#L62)

<a id="source-fb2bdca0fc0755"></a> 入口 `get_dag_argument_type(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，85](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_argument_type.py#L85)

<a id="source-62f74e0b6a1240"></a> 入口 `call(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_dag_2_tree.py，55](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_dag_2_tree.py#L55)

<a id="source-ce084e2b8ed945"></a> 入口 `call(self)` 转调 self.dag_ir.node_metas_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_get_impl.py，72](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_get_impl.py#L72)

<a id="source-9effaea4070330"></a> 入口 `call(self)` 转调 self.get_all_layout_nodes, self.layout_nodes_worklist.pop。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_layout_elimination.py，54](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_layout_elimination.py#L54)

<a id="source-49403cc6e2a4d2"></a> 入口 `call(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_no_op_elimination.py，49](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_no_op_elimination.py#L49)

<a id="source-d3098d5dac2c7d"></a> 入口 `call(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_shape_type_propagation.py，48](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/pass_shape_type_propagation.py#L48)

<a id="source-8c35cd32502b96"></a> `get_visitor_size(members,ebo)`：该函数显式返回 (offset, max_alignment)。 [smem_size_calculator.py，150](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L150)

<a id="source-b1796eef81a88f"></a> 入口 `get_dag_smem_type(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，188](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/passes/smem_size_calculator.py#L188)

<a id="source-1487e6a632c851"></a> `create_memory_pool(init_pool_size,max_pool_size)`：该函数显式返回 memory_pool。 [memory_manager.py，115](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/memory_manager.py#L115)

<a id="source-28dfd274c2db94"></a> 入口 `__init__(self,init_pool_size,max_pool_size)` 转调 rmm.mr.CudaMemoryResource。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，45](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/memory_manager.py#L45)

<a id="source-a647e1d9241c8c"></a> 入口 `_todevice(host_data)` 转调 cudart.cudaMemcpy。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，71](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/memory_manager.py#L71)

<a id="source-f4e92e27326ebe"></a> `get_activations()`：该函数显式返回 _activations。 [epilogue.py，62](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/epilogue/epilogue.py#L62)

<a id="source-1e7dd6f7912dd9"></a> `emit_evt(self,node)`：该函数显式返回 evt_tmp。 [emitter_base.py，102](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/emitter_base.py#L102)

<a id="source-142e846a15ecee"></a> `emit_evt(self,node)`：该函数显式返回 evt_tmp。 [emitter_base.py，102](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/emitter_base.py#L102)

<a id="source-c42462515f0181"></a> 入口 `emit_dag(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，116](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/emitter_base.py#L116)

<a id="source-fbf190a00c7d9b"></a> 入口 `emit_dag(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，116](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/emitter_base.py#L116)

<a id="source-c8e3e3a2cac6f7"></a> 入口 `emit_node(self,node)` 转调 node.subgraph.node_metas_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，151](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/emitter_base.py#L151)

<a id="source-4d2ae205ce0844"></a> 入口 `emit_node(self,node)` 转调 node.subgraph.node_metas_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，151](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/emitter_base.py#L151)

<a id="source-22ec1e095b969a"></a> 入口 `emit(self)` 转调 self.dag_ir.node_metas_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，75](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/emitter_base.py#L75)

<a id="source-ff683361d4514f"></a> 入口 `emit(self)` 转调 self.dag_ir.node_metas_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [emitter_base.py，75](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/emitter_base.py#L75)

<a id="source-f31ff65779efd8"></a> 入口 `__init__(self,operation,graph)` 转调 Sm100CollectiveEpilogue。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm100_emitter.py，103](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm100_emitter.py#L103)

<a id="source-3b5fb601e1f30b"></a> 入口 `__init__(self,operation,graph)` 转调 Sm100CollectiveEpilogue。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm100_emitter.py，103](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm100_emitter.py#L103)

<a id="source-95438a32571c72"></a> 入口 `emit(self)` 转调 self.collective_epilogue.emit。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm100_emitter.py，115](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm100_emitter.py#L115)

<a id="source-a92d268cc92446"></a> 入口 `emit(self)` 转调 self.collective_epilogue.emit。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm100_emitter.py，115](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm100_emitter.py#L115)

<a id="source-864876a36d4810"></a> `emit(self)`：该函数显式返回 (callback_name, callback_decl)。 [sm80_emitter.py，45](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm80_emitter.py#L45)

<a id="source-61087ed9095b2e"></a> `emit(self)`：该函数显式返回 (callback_name, callback_decl)。 [sm80_emitter.py，45](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm80_emitter.py#L45)

<a id="source-52d73a8bfc326d"></a> 入口 `__init__(self,operation,graph)` 转调 CollectiveEpilogue。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm90_emitter.py，86](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm90_emitter.py#L86)

<a id="source-99a33a66e7cba9"></a> 入口 `__init__(self,operation,graph)` 转调 CollectiveEpilogue。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm90_emitter.py，86](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/backend/sm90_emitter.py#L86)

<a id="source-3668d507d835ac"></a> 入口 `__init__(self,operation,graph)` 转调 CollectiveEpilogue。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm90_emitter.py，86](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm90_emitter.py#L86)

<a id="source-72157d872bf3d4"></a> 入口 `emit(self)` 转调 self.collective_epilogue.emit。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm90_emitter.py，97](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/backend/sm90_emitter.py#L97)

<a id="source-c05e3baf53f067"></a> 入口 `emit(self)` 转调 self.collective_epilogue.emit。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm90_emitter.py，97](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/backend/sm90_emitter.py#L97)

<a id="source-cddb10884b2c61"></a> 入口 `emit(self)` 转调 self.collective_epilogue.emit。静态转调只能确定调用链，不证明一次指定输入实际运行。 [sm90_emitter.py，97](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/backend/sm90_emitter.py#L97)

<a id="source-bbf67ea207618d"></a> 入口 `__init__(self,kwargs)` 转调 epilogue_thread_type。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，102](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/epilogue.py#L102)

<a id="source-483fda1b0a24ba"></a> 入口 `__init__(self,kwargs)` 转调 epilogue_thread_type。静态转调只能确定调用链，不证明一次指定输入实际运行。 [epilogue.py，102](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/epilogue.py#L102)

<a id="source-fd96fbf3641d36"></a> `add_imm(self,value)`：该函数显式返回 name。 [frontend_base.py，188](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L188)

<a id="source-9ec01809609755"></a> `add_imm(self,value)`：该函数显式返回 name。 [frontend_base.py，188](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/frontend/frontend_base.py#L188)

<a id="source-d5082b0a8a23f0"></a> `argument_type(self)`：该函数显式返回 _Argument。 [node.py，95](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/node.py#L95)

<a id="source-1a8da5066b6dcb"></a> `argument_type(self)`：该函数显式返回 _Argument。 [node.py，95](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/node.py#L95)

<a id="source-4386ce036c5bd9"></a> 入口 `sm80_set_argument_type(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，118](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/pass_argument_type.py#L118)

<a id="source-3785eaa9a19bbe"></a> 入口 `sm80_set_argument_type(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，118](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/pass_argument_type.py#L118)

<a id="source-d1d70d336840e2"></a> 入口 `call(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，63](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/pass_argument_type.py#L63)

<a id="source-fadd319f9057b4"></a> 入口 `call(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，63](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/pass_argument_type.py#L63)

<a id="source-c7be2537c71cfd"></a> 入口 `get_dag_argument_type(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，86](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/pass_argument_type.py#L86)

<a id="source-5a4e6020c2a5ed"></a> 入口 `get_dag_argument_type(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_argument_type.py，86](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/pass_argument_type.py#L86)

<a id="source-a444591d0cd4ec"></a> 入口 `call(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_dag_2_tree.py，55](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/pass_dag_2_tree.py#L55)

<a id="source-6de16912274519"></a> 入口 `call(self)` 转调 self.dag_ir.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [pass_dag_2_tree.py，55](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/pass_dag_2_tree.py#L55)

<a id="source-24cdca97440354"></a> `get_visitor_size(members,ebo)`：该函数显式返回 (offset, max_alignment)。 [smem_size_calculator.py，265](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L265)

<a id="source-ebe73dd6defe6d"></a> `get_visitor_size(members,ebo)`：该函数显式返回 (offset, max_alignment)。 [smem_size_calculator.py，265](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L265)

<a id="source-7292081318624f"></a> 入口 `get_dag_smem_type(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，303](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L303)

<a id="source-d45e89578b5bd7"></a> 入口 `get_dag_smem_type(self,node)` 转调 subgraph.nodes_topological_order。静态转调只能确定调用链，不证明一次指定输入实际运行。 [smem_size_calculator.py，303](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/passes/smem_size_calculator.py#L303)

<a id="source-28e0542aa89289"></a> `create_memory_pool(init_pool_size,max_pool_size)`：该函数显式返回 memory_pool。 [memory_manager.py，116](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/memory_manager.py#L116)

<a id="source-a5499f2f13d172"></a> `create_memory_pool(init_pool_size,max_pool_size)`：该函数显式返回 memory_pool。 [memory_manager.py，116](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/memory_manager.py#L116)

<a id="source-18bdbd19785946"></a> 入口 `__init__(self,init_pool_size,max_pool_size)` 转调 rmm.mr.CudaMemoryResource。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，46](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/memory_manager.py#L46)

<a id="source-8c18df735b07d3"></a> 入口 `__init__(self,init_pool_size,max_pool_size)` 转调 rmm.mr.CudaMemoryResource。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，46](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/memory_manager.py#L46)

<a id="source-60acad80317a6f"></a> 入口 `_todevice(host_data)` 转调 cudart.cudaMemcpy。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，72](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/memory_manager.py#L72)

<a id="source-0771ec1b49d5b3"></a> 入口 `_todevice(host_data)` 转调 cudart.cudaMemcpy。静态转调只能确定调用链，不证明一次指定输入实际运行。 [memory_manager.py，72](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/memory_manager.py#L72)

<a id="source-d75fd709547dc7"></a> `get_activations()`：该函数显式返回 _activations。 [epilogue.py，62](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/epilogue/epilogue.py#L62)

<a id="source-6ae3e457bfa979"></a> `get_activations()`：该函数显式返回 _activations。 [epilogue.py，62](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/epilogue/epilogue.py#L62)

<a id="source-cd5f132b2d367a"></a> `extended_name(self)`：该函数显式返回 extended_name。 [conv2d_operation.py，116](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv2d_operation.py#L116)

<a id="source-21511fc8c93186"></a> `extended_name(self)`：该函数显式返回 extended_name。 [conv2d_operation.py，116](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv2d_operation.py#L116)

<a id="source-dc6afcad0606ae"></a> 入口 `configuration_name(self)` 转调 self.tile_description.procedural_name, self.layout_name。静态转调只能确定调用链，不证明一次指定输入实际运行。 [conv2d_operation.py，140](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv2d_operation.py#L140)

<a id="source-ab25e1a5bc2f1b"></a> 入口 `configuration_name(self)` 转调 self.tile_description.procedural_name, self.layout_name。静态转调只能确定调用链，不证明一次指定输入实际运行。 [conv2d_operation.py，140](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv2d_operation.py#L140)

<a id="source-108cbbf400eb7e"></a> `accumulator_type(self)`：该函数显式返回 accum。 [conv2d_operation.py，90](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv2d_operation.py#L90)

<a id="source-e9b4aa6b2e55fd"></a> `accumulator_type(self)`：该函数显式返回 accum。 [conv2d_operation.py，90](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv2d_operation.py#L90)

<a id="source-89d9244944aacd"></a> `extended_name(self)`：该函数显式返回 extended_name。 [conv3d_operation.py，98](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/conv3d_operation.py#L98)

<a id="source-5375ce9ceecc84"></a> `extended_name(self)`：该函数显式返回 extended_name。 [conv3d_operation.py，98](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/conv3d_operation.py#L98)

<a id="source-c1b9a1c0934e28"></a> 入口 `__getattr__(name)` 转调 _COMPILE_ONLY_DEPTH.get。静态转调只能确定调用链，不证明一次指定输入实际运行。 [__init__.py，120](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cache/__init__.py#L120)

<a id="source-e89481557fd116"></a> 入口 `compile_only_mode()` 转调 _state._COMPILE_ONLY_DEPTH.set, CompileOnlyFakeTensorMode, _state._COMPILE_ONLY_DEPTH.reset, _state._COMPILE_ONLY_DEPTH.get。静态转调只能确定调用链，不证明一次指定输入实际运行。 [compile_only.py，156](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cache/compile_only.py#L156)

<a id="source-4c8c75186b808c"></a> 入口 `is_compile_only()` 转调 _state._COMPILE_ONLY_DEPTH.get。静态转调只能确定调用链，不证明一次指定输入实际运行。 [compile_only.py，199](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cache/compile_only.py#L199)

<a id="source-ef25a0109e8c40"></a> `__getattr__(name)`：该函数显式返回 cute_op。 [__init__.py，12](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/__init__.py#L12)

<a id="source-b015ec777cddd1"></a> `_compile_ptx(ptx_path,ptx_content)`：该函数显式返回 cubin_data。 [cute_dsl_ptxas.py，131](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_dsl_ptxas.py#L131)

<a id="source-458e6564b2dd4d"></a> 入口 `_patched_create_tvm_ffi_function(self)` 转调 self._load_cuda_library。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cute_dsl_ptxas.py，220](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_dsl_ptxas.py#L220)

<a id="source-8ac9fb02b47700"></a> `_read_complete_ptx(ptx_path)`：该函数显式返回 content。 [cute_dsl_ptxas.py，76](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_dsl_ptxas.py#L76)

<a id="source-60cb32c87a617f"></a> 入口 `_get_ptx(compiled_func)` 转调 re.compile。静态转调只能确定调用链，不证明一次指定输入实际运行。 [cute_dsl_ptxas.py，83](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_dsl_ptxas.py#L83)

<a id="source-e4a1e202e525f1"></a> 入口 `_get_sm80_configs()` 转调 GemmConfig。静态转调只能确定调用链，不证明一次指定输入实际运行。 [gemm_config.py，76](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L76)

<a id="source-91be3b4b9fed46"></a> 入口 `_ensure_contiguous(t)` 转调 torch.compiler.is_compiling。静态转调只能确定调用链，不证明一次指定输入实际运行。 [linear.py，15](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear.py#L15)

[返回接口的参数、形状和实际转调（6）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
