# PORTABLE · 输入与测试条件（38）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-037c788eb21bb"></a> `TestAPILogging.test_cuda_graph_compatibility`。分支 `hasattr(torch.cuda, 'CUDAGraph')`。断言要求 `'min=3.000000'` 属于 `replay_stdout`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L615)

<a id="rule-c30bc9d02dd28"></a> `TestAPILogging.test_cuda_graph_compatibility`。分支 `hasattr(torch.cuda, 'CUDAGraph')`。断言要求 `'min=4.000000'` 属于 `replay_stdout`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L616)

<a id="rule-f2c5e8367a2e5"></a> `TestAPILogging.test_cuda_graph_compatibility`。分支 `hasattr(torch.cuda, 'CUDAGraph')`。断言要求 `log_capture.count('[stats deferred to GPU kernel: id=')` 至少为 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L601)

<a id="rule-ff267282c981e"></a> `TestAPILogging.test_cuda_graph_compatibility`。分支 `hasattr(torch.cuda, 'CUDAGraph')`。断言要求 `replay_stdout.count('[flashinfer stats] id=')` 至少为 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L614)

<a id="rule-26a4100b4df85"></a> `TestAPILogging.test_cuda_graph_compatibility`。分支 `hasattr(torch.cuda, 'is_current_stream_capturing')`。断言要求 `has_stats`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L569)

<a id="rule-4a3315cbe4af4"></a> `TestAPILogging.test_decorator_with_and_without_parentheses`。断言要求 `'func1'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L481)

<a id="rule-745cc88c3f246"></a> `TestAPILogging.test_decorator_with_and_without_parentheses`。断言要求 `'func2'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L482)

<a id="rule-c9c2709d6a646"></a> `TestAPILogging.test_decorator_with_and_without_parentheses`。断言要求 `result1` 等于 `11`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L474)

<a id="rule-8740ad3478ef0"></a> `TestAPILogging.test_decorator_with_and_without_parentheses`。断言要求 `result2` 等于 `22`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L475)

<a id="rule-7751555881d49"></a> `TestAPILogging.test_default_parameters`。断言要求 `'Default parameters (not explicitly provided)'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L243)

<a id="rule-aa93c6093c965"></a> `TestAPILogging.test_default_parameters`。断言要求 `'[DEFAULT]'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L244)

<a id="rule-0c0da6b87937d"></a> `TestAPILogging.test_default_parameters`。断言要求 `'mode='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L249)

<a id="rule-46c970dcfff8a"></a> `TestAPILogging.test_default_parameters`。断言要求 `'y='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L247)

<a id="rule-340cbe19f735d"></a> `TestAPILogging.test_default_parameters`。断言要求 `'z='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L248)

<a id="rule-15b04c97a7eb0"></a> `TestAPILogging.test_default_parameters`。断言要求 `result` 等于 `35`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L236)

<a id="rule-783ca062d3892"></a> `TestAPILogging.test_different_data_types`。断言要求 `"'hello'"` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L383)

<a id="rule-7f272d823ef53"></a> `TestAPILogging.test_different_data_types`。断言要求 `'3.14'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L381)

<a id="rule-0960678225c06"></a> `TestAPILogging.test_different_data_types`。断言要求 `'42'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L380)

<a id="rule-44e2c1aeeadc0"></a> `TestAPILogging.test_different_data_types`。断言要求 `'None'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L384)

<a id="rule-c844767cd514e"></a> `TestAPILogging.test_different_data_types`。断言要求 `'True'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L382)

<a id="rule-ca6adb70ea90d"></a> `TestAPILogging.test_enum_logging`。断言要求 `'(value=1)'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L212)

<a id="rule-57c0386469851"></a> `TestAPILogging.test_enum_logging`。断言要求 `'StringEnum.MODE_OPTIMIZED'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L213)

<a id="rule-3f93dae8ae696"></a> `TestAPILogging.test_enum_logging`。断言要求 `'TestEnum.OPTION_B'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L211)

<a id="rule-89ef4e744dda7"></a> `TestAPILogging.test_enum_logging`。断言要求 （`'(value=optimized)'` 属于 `log_contents`） 或 （`"(value='optimized')"` 属于 `log_contents`） 或 （`'(value="optimized")'` 属于 `log_contents`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L214)

<a id="rule-cd28fb5388dd5"></a> `TestAPILogging.test_explicit_vs_default_parameters`。断言要求 `'Keyword input arguments:'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L273)

<a id="rule-19a7b5d6bfdcd"></a> `TestAPILogging.test_explicit_vs_default_parameters`。断言要求 `'z='` 属于 `defaults_found[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L287)

<a id="rule-da124473801ab"></a> `TestAPILogging.test_explicit_vs_default_parameters`。断言要求 `len(defaults_found)` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L286)

<a id="rule-a36c8fce0157c"></a> `TestAPILogging.test_kwargs_logging`。断言要求 `'Keyword input arguments:'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L532)

<a id="rule-44fb529e17d36"></a> `TestAPILogging.test_kwargs_logging`。断言要求 `'a='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L533)

<a id="rule-88507725f8c5e"></a> `TestAPILogging.test_kwargs_logging`。断言要求 `'b='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L534)

<a id="rule-dd31f33b85c8d"></a> `TestAPILogging.test_kwargs_logging`。断言要求 `'c='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L535)

<a id="rule-3f072fc6cb6cf"></a> `TestAPILogging.test_kwargs_logging`。断言要求 `result` 等于 `6`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L525)

<a id="rule-3d72413e7d114"></a> `TestAPILogging.test_level_0_zero_overhead`。断言要求 `decorated_func(5, 3)` 等于 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L98)

<a id="rule-db100a3808c62"></a> `TestAPILogging.test_level_0_zero_overhead`。断言要求 `decorated_func` 对象是 `original_func`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L97)

<a id="rule-ed774ce23b3d3"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `cache_metadata['items'][0]['shape']` 等于 `[2, 4]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L762)

<a id="rule-a90c1ff1963c1"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `cache_metadata['items'][0]['tensor_key']` 等于 `'arg_1__0'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L761)

<a id="rule-919115cd06180"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `cache_metadata['items'][0]['type']` 等于 `'torch.Tensor'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L760)

<a id="rule-629b2277227d6"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `cache_metadata['type']` 等于 `'tuple'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L759)

<a id="rule-7a3fe47a88b9a"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `dump_dirs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L746)

<a id="rule-e1b5f1e646266"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `isinstance(replay['args'][1], tuple)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L765)

<a id="rule-12da9946410f9"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `n_cleared` 至少为 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L770)

<a id="rule-d32e4c2f5ccba"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `torch.allclose(inputs['arg_0'], torch.full((8,), 7.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L750)

<a id="rule-0e5de8b1a8b78"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `torch.allclose(inputs['arg_1__0'], torch.zeros(2, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L751)

<a id="rule-b257c0f8833db"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `torch.allclose(inputs['arg_1__1'], torch.ones(2, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L752)

<a id="rule-a547b32969269"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `torch.allclose(outputs['result'], torch.full((8,), 7.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L753)

<a id="rule-7336eebc93c9f"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `torch.allclose(replay['args'][1][0], torch.zeros(2, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L766)

<a id="rule-27ecdd8254520"></a> `TestAPILogging.test_level_10_cuda_graph_captures_without_eager_warmup`。断言要求 `torch.allclose(replay['args'][1][1], torch.ones(2, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L767)

<a id="rule-f5b2552bde6b7"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `(capture_dir / 'metadata.jsonl').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L661)

<a id="rule-9426f5becabef"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `dump_dirs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L657)

<a id="rule-7c284239ce448"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `n_cleared` 至少为 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L708)

<a id="rule-715d9a0bcbc11"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins['arg_0'], torch.full((4, 4), 1.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L673)

<a id="rule-c86180074f807"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins['arg_0'], torch.full((4, 4), 10.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L694)

<a id="rule-5b8575c9e14ae"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins['arg_1'], torch.full((4, 4), 2.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L674)

<a id="rule-ad429aad145a6"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins['arg_1'], torch.full((4, 4), 20.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L695)

<a id="rule-db85bc23763c5"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins_snapshot1['arg_0'], torch.full((4, 4), 1.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L676)

<a id="rule-0389be6fc72a7"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins_snapshot1['arg_0'], torch.full((4, 4), 1.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L700)

<a id="rule-6145b8cff34ed"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins_snapshot1['arg_1'], torch.full((4, 4), 2.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L677)

<a id="rule-5fd580284397e"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins_snapshot1['arg_1'], torch.full((4, 4), 2.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L701)

<a id="rule-bc7f0f631e0f3"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins_snapshot2['arg_0'], torch.full((4, 4), 10.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L703)

<a id="rule-9c45ec896005d"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(ins_snapshot2['arg_1'], torch.full((4, 4), 20.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L704)

<a id="rule-d9160d38c1037"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(outs['result'], torch.full((4, 4), 3.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L675)

<a id="rule-4ccb34ab34fc8"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(outs['result'], torch.full((4, 4), 30.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L696)

<a id="rule-531bf6b920281"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(outs_snapshot1['result'], torch.full((4, 4), 3.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L678)

<a id="rule-1ce1ea37eb531"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(outs_snapshot1['result'], torch.full((4, 4), 3.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L702)

<a id="rule-be6aab85c6fcb"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 `torch.allclose(outs_snapshot2['result'], torch.full((4, 4), 30.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L705)

<a id="rule-41b302ea72e12"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 以下条件不成立（`(capture_dir / 'inputs.pt').exists()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L662)

<a id="rule-aa5832dc167e7"></a> `TestAPILogging.test_level_10_cuda_graph_dumps`。断言要求 以下条件不成立（`(capture_dir / 'outputs.pt').exists()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L663)

<a id="rule-a2a743dbaa9fb"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `(snapshot1 / 'inputs.pt').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L804)

<a id="rule-c25edad460d66"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `(snapshot1 / 'outputs.pt').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L805)

<a id="rule-265609a6f9b02"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `(snapshot2 / 'inputs.pt').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L811)

<a id="rule-d878dd4c95f4e"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `(snapshot2 / 'outputs.pt').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L812)

<a id="rule-5aa02ce162884"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `dump_dirs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L799)

<a id="rule-1a15bfa38ccba"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `n_cleared` 至少为 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L831)

<a id="rule-fd1cdf1657ca5"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `torch.allclose(ins_snapshot1['arg_0'], torch.full((4, 4), 1.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L821)

<a id="rule-0255fce400ca0"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `torch.allclose(ins_snapshot1['arg_1'], torch.full((4, 4), 2.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L822)

<a id="rule-7274b51be24d2"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `torch.allclose(ins_snapshot2['arg_0'], torch.full((4, 4), 10.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L824)

<a id="rule-b0dee505642d1"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `torch.allclose(ins_snapshot2['arg_1'], torch.full((4, 4), 20.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L825)

<a id="rule-b000bb0827572"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `torch.allclose(latest_inputs['arg_0'], torch.full((4, 4), 10.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L827)

<a id="rule-edb80c57490a0"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `torch.allclose(latest_outputs['result'], torch.full((4, 4), 30.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L828)

<a id="rule-10636abab0866"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `torch.allclose(outs_snapshot1['result'], torch.full((4, 4), 3.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L823)

<a id="rule-72cae230b8ce9"></a> `TestAPILogging.test_level_10_cuda_graph_flushes_on_replay`。断言要求 `torch.allclose(outs_snapshot2['result'], torch.full((4, 4), 30.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L826)

<a id="rule-65ca69af932bd"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 `(graph1_snapshot / 'inputs.pt').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L877)

<a id="rule-6072756fa3ddd"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 `(graph2_snapshot / 'inputs.pt').exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L887)

<a id="rule-868ed1a94323b"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 `len(dump_dirs)` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L860)

<a id="rule-fd5d2bfc857b9"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 `len(dump_dirs)` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L870)

<a id="rule-a5f46743f07b2"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 `n_cleared` 至少为 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L894)

<a id="rule-dfb17603a63e5"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 `torch.allclose(graph1_inputs['arg_0'], torch.full((4,), 2.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L881)

<a id="rule-7e3708bd8203c"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 `torch.allclose(graph2_inputs['arg_0'], torch.full((4,), 7.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L891)

<a id="rule-b5aefba6aff67"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 以下条件不成立（`(dir1 / 'graph_flushes' / 'flush_0002').exists()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L888)

<a id="rule-2aa0fd9c1dce7"></a> `TestAPILogging.test_level_10_cuda_graph_replay_flushes_only_matching_graph`。断言要求 以下条件不成立（`(dir2 / 'graph_flushes').exists()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L878)

<a id="rule-41942ea4bb358"></a> `TestAPILogging.test_level_1_function_name`。断言要求 `'FlashInfer API Call: test_function'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L119)

<a id="rule-118e9834afcca"></a> `TestAPILogging.test_level_1_function_name`。断言要求 `'Output value'` 不属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L122)

<a id="rule-536f831f5d960"></a> `TestAPILogging.test_level_1_function_name`。断言要求 `'Positional input arguments'` 不属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L121)

<a id="rule-069bce746a439"></a> `TestAPILogging.test_level_1_function_name`。断言要求 `result` 等于 `30`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L113)

<a id="rule-70e8c6b59dc43"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'FlashInfer API Call: test_function'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L146)

<a id="rule-a0a2e7798276b"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'Output value:'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L156)

<a id="rule-5670c0434bca7"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'Positional input arguments'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L149)

<a id="rule-ba6ca917075ea"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'Tensor('` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L151)

<a id="rule-ac923b2a1a7de"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'arg[0]'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L150)

<a id="rule-f4e73c975a104"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'dtype=torch.float32'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L153)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
