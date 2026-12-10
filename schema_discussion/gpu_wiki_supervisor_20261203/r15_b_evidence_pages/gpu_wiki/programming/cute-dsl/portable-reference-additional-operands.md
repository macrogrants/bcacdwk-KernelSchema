# PORTABLE · 参考实例与测试条件

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-e6551dc2a3eada4"></a> `assert_aliased`。测试断言要求 `a.data_ptr()` 等于 `b.data_ptr()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/testing/fake_compat.py#L88)

<a id="operand-69b8c68de7eaa2c"></a> `test_decode_packed_event_extracts_clock_scope_and_direction`。测试断言要求 `event.clock_lo` 等于 `17`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L41)

<a id="operand-bec7057eaf1df54"></a> `test_decode_packed_event_extracts_clock_scope_and_direction`。测试断言要求 `event.clock_hi_low11` 等于 `9`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L42)

<a id="operand-41e614d5dec67a5"></a> `test_decode_packed_event_extracts_clock_scope_and_direction`。测试断言要求 `event.scope_id` 等于 `5`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L43)

<a id="operand-11101f74b086398"></a> `test_decode_packed_event_extracts_clock_scope_and_direction`。测试断言要求 `event.is_start` 对象是 `True`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L44)

<a id="operand-6e2294a11818bea"></a> `test_decode_ring_events_reconstructs_latest_entries_after_wrap`。测试断言要求 `[event.clock_lo for event in events]` 等于 `[12, 13, 102, 103]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L68)

<a id="operand-7c9a937a2327936"></a> `test_decode_ring_events_reconstructs_latest_entries_after_wrap`。测试断言要求 `[event.logical_index for event in events]` 等于 `[2, 3, 4, 5]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L69)

<a id="operand-ade5a63f12c0e44"></a> `test_decode_ring_events_reconstructs_latest_entries_for_non_power_of_two_capacity`。测试断言要求 `[event.clock_lo for event in events]` 等于 `[102, 202, 203]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L86)

<a id="operand-116fa2a52ee516a"></a> `test_decode_ring_events_reconstructs_latest_entries_for_non_power_of_two_capacity`。测试断言要求 `[event.logical_index for event in events]` 等于 `[2, 3, 4]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L87)

<a id="operand-b34b11f1df9dad5"></a> `test_installed_environment_can_import_cutez_trace_examples`。测试断言要求 `result.returncode` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L250)

<a id="operand-8a738b94c572a20"></a> `test_package_root_defers_examples_import_until_runner_access`。测试断言要求 `result.returncode` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L226)

<a id="operand-4d5b6d4a9028ee9"></a> `test_pair_complete_events_builds_positive_duration_chrome_events`。测试断言要求 `len(paired)` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L99)

<a id="operand-f0c0d451a3ea134"></a> `test_pair_complete_events_builds_positive_duration_chrome_events`。测试断言要求 `paired[0].name` 等于 `'mma'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L100)

<a id="operand-4a17aa0748850bd"></a> `test_pair_complete_events_builds_positive_duration_chrome_events`。测试断言要求 `paired[0].dur` 大于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L101)

<a id="operand-f50e42af3929ffd"></a> `test_pair_complete_events_builds_positive_duration_chrome_events`。测试断言要求 `paired[0].block` 等于 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L102)

<a id="operand-28bf18b304044d3"></a> `test_pair_complete_events_builds_positive_duration_chrome_events`。测试断言要求 `paired[0].warp` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L103)

<a id="operand-02695e03c264933"></a> `test_pair_complete_events_preserves_zero_duration_chrome_events`。测试断言要求 `len(paired)` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L115)

<a id="operand-8bea6fd6bd05f66"></a> `test_pair_complete_events_preserves_zero_duration_chrome_events`。测试断言要求 `paired[0].name` 等于 `'sync'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L116)

<a id="operand-32d3b44a5b54e6b"></a> `test_pair_complete_events_preserves_zero_duration_chrome_events`。测试断言要求 `paired[0].dur` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L117)

<a id="operand-ddbb11c6d8b056d"></a> `test_public_package_exports_include_session_and_runner`。测试断言要求 `hasattr(trace, 'CutezTraceSession')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L186)

<a id="operand-aa0b580e9425d7e"></a> `test_public_package_exports_include_session_and_runner`。测试断言要求 `hasattr(trace, 'trace_json_payload')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L187)

<a id="operand-60099c6f8ef53f8"></a> `test_public_package_exports_include_session_and_runner`。测试断言要求 `hasattr(trace, 'run_sample_trace')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L188)

<a id="operand-249ed3bf2d35748"></a> `test_public_package_exports_include_session_and_runner`。测试断言要求 `hasattr(trace, 'init_clock')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L189)

<a id="operand-5c3e09a6fdf57d3"></a> `test_public_package_exports_include_session_and_runner`。测试断言要求 `hasattr(trace, 'clock_record')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L190)

<a id="operand-9511465a9089141"></a> `test_public_package_exports_include_session_and_runner`。测试断言要求 `hasattr(trace, 'finanlize_clock')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L191)

<a id="operand-98778c782b682c8"></a> `test_public_package_exports_include_session_and_runner`。测试断言要求 `hasattr(trace, 'SharedStorage')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L192)

<a id="operand-8bfbe85945acc35"></a> `test_region_name_interning_is_stable_and_recoverable`。测试断言要求 `outer` 等于 `outer_again`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L177)

<a id="operand-d358e6c58f98572"></a> `test_region_name_interning_is_stable_and_recoverable`。测试断言要求 `outer` 不等于 `add`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L178)

<a id="operand-ae7a24d808e50a8"></a> `test_region_name_interning_is_stable_and_recoverable`。测试断言要求 `names[outer]` 等于 `'outer'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L179)

<a id="operand-090ffe47017d67c"></a> `test_region_name_interning_is_stable_and_recoverable`。测试断言要求 `names[add]` 等于 `'add'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L180)

<a id="operand-5af6653c4f69f43"></a> `test_run_sample_trace_writes_nonempty_trace_json`。测试断言要求 `trace_path.exists()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L393)

<a id="operand-8e0e8a993e2d85a"></a> `test_run_sample_trace_writes_nonempty_trace_json`。测试断言要求 `payload['displayTimeUnit']` 等于 `'ns'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L396)

<a id="operand-2253a21305812bd"></a> `test_run_sample_trace_writes_nonempty_trace_json`。测试断言要求 `complete`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L397)

<a id="operand-7e55fedccafb09c"></a> `test_run_sample_trace_writes_nonempty_trace_json`。测试断言要求 `{event['name'] for event in complete}`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L398)

<a id="operand-68a2399756c97b7"></a> `test_run_sample_trace_writes_nonempty_trace_json`。测试断言要求 `all((event['dur'] >= 0 for event in complete))`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L399)

<a id="operand-2f257ea1c2e6033"></a> `test_run_sample_trace_writes_nonempty_trace_json`。测试断言要求 `{event['pid'] for event in complete}` 等于 `{0, 1}`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L400)

<a id="operand-862900dea4d589c"></a> `test_session_allocates_one_segment_per_block_warp`。测试断言要求 `session.block_smem_bytes` 等于 `32`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L262)

<a id="operand-13622698175b4eb"></a> `test_session_allocates_one_segment_per_block_warp`。测试断言要求 `session.segment_bytes` 等于 `8`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L263)

<a id="operand-0c630c77a1f9dfe"></a> `test_session_allocates_one_segment_per_block_warp`。测试断言要求 `session.segment_words` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L264)

<a id="operand-1d17c4a7c5a6742"></a> `test_session_allocates_one_segment_per_block_warp`。测试断言要求 `session.block_smem_words` 等于 `4`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L265)

<a id="operand-6fd382ada78c991"></a> `test_session_allocates_one_segment_per_block_warp`。测试断言要求 `session.total_segments` 等于 `8`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L266)

<a id="operand-8e09cfd9036736f"></a> `test_session_allocates_one_segment_per_block_warp`。测试断言要求 `session.buffer_numel` 等于 `8`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L267)

<a id="operand-6deb7022a8664d9"></a> `test_session_decodes_flat_buffer_by_block_and_warp`。测试断言要求 `len(decoded[0, 0])` 等于 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L323)

<a id="operand-ae39bf956bb46fc"></a> `test_session_decodes_flat_buffer_by_block_and_warp`。测试断言要求 `len(decoded[0, 1])` 等于 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L324)

<a id="operand-666b830cce881c5"></a> `test_session_decodes_flat_buffer_by_block_and_warp`。测试断言要求 `decoded[0, 1][0].warp` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L325)

<a id="operand-5853166fe1bc18a"></a> `test_session_initializes_torch_and_cute_buffer_views`。测试断言要求 `session.buffer_tensor.dtype` 等于 `torch.int64`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L279)

<a id="operand-fe24911bde2318d"></a> `test_session_initializes_torch_and_cute_buffer_views`。测试断言要求 `session.buffer_tensor.numel()` 等于 `session.buffer_numel`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L280)

<a id="operand-69517f9ea10b5d7"></a> `test_session_initializes_torch_and_cute_buffer_views`。测试断言要求 `session.buffer` 对象不同于 `None`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L281)

<a id="operand-7fdd822bf806da1"></a> `test_session_reset_buffer_zeroes_owned_tensor`。测试断言要求 `torch.count_nonzero(session.buffer_tensor).item()` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L296)

<a id="operand-7b3877e34d2c654"></a> `test_session_write_trace_json_creates_file`。测试断言要求 `payload['displayTimeUnit']` 等于 `'ns'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L351)

<a id="operand-e4d392be0e6a42b"></a> `test_session_write_trace_json_creates_file`。测试断言要求 `payload['traceEvents'][0]['name']` 等于 `'epilogue'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L352)

<a id="operand-015f14ba0f156d4"></a> `test_session_write_trace_json_creates_file`。测试断言要求 `payload['traceEvents'][0]['ts']` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L353)

<a id="operand-96bd7b7bafc5ef3"></a> `test_session_write_trace_json_creates_file`。测试断言要求 `payload['traceEvents'][0]['dur']` 等于 `0.012`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L354)

<a id="operand-28d34f57b1f8913"></a> `test_session_write_trace_json_creates_file`。测试断言要求 `payload['traceEvents'][0]['args']['warp']` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L355)

<a id="operand-5f2d2d64c8ec535"></a> `test_session_write_trace_json_creates_file`。测试断言要求 `payload['traceEvents'][0]['args']['clock_rate_khz']` 等于 `500000`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L356)

<a id="operand-2dad6f8158cfa19"></a> `test_trace_json_payload_emits_chrome_trace_shape`。测试断言要求 `payload['displayTimeUnit']` 等于 `'ns'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L134)

<a id="operand-234479f6b3af2c4"></a> `test_trace_json_payload_emits_chrome_trace_shape`。测试断言要求 `payload['traceEvents'][0]['ph']` 等于 `'X'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L135)

<a id="operand-9f4fa5da3807789"></a> `test_trace_json_payload_emits_chrome_trace_shape`。测试断言要求 `payload['traceEvents'][0]['name']` 等于 `'load'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L136)

<a id="operand-08d829bf4be4ce6"></a> `test_trace_json_payload_scales_times_by_one_thousandth`。测试断言要求 `payload['displayTimeUnit']` 等于 `'ns'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L163)

<a id="operand-2834cb8186d0b77"></a> `test_trace_json_payload_scales_times_by_one_thousandth`。测试断言要求 `payload['traceEvents'][0]['ts']` 等于 `0.0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L164)

<a id="operand-cd82d5239ac2fa9"></a> `test_trace_json_payload_scales_times_by_one_thousandth`。测试断言要求 `payload['traceEvents'][0]['dur']` 等于 `0.5`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L165)

<a id="operand-da4144bc2392e5a"></a> `test_trace_json_payload_scales_times_by_one_thousandth`。测试断言要求 `payload['traceEvents'][1]['ts']` 等于 `1.5`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L166)

<a id="operand-284ec55b6ff50e9"></a> `test_trace_json_payload_scales_times_by_one_thousandth`。测试断言要求 `payload['traceEvents'][1]['dur']` 等于 `1.0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/tests/test_cutez_trace.py#L167)

[返回PORTABLE 专题](../cuda-cpp/launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](../cuda-cpp/launch-and-data-movement-validation-guide.md#category-48e870b2a)
