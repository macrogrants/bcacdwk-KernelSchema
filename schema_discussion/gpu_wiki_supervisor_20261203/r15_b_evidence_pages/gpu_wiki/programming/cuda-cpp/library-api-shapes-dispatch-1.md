# 接口的参数、形状和实际转调（1）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-b4910342a8bb5f"></a> 入口 `build_summary(jobs,job_times)` 转调 update_summary_entry。静态转调只能确定调用链，不证明一次指定输入实际运行。 [prepare-execution-summary.py，109](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L109)

<a id="source-0fc6bba61ce814"></a> `get_summary_stats(summary,skip_avg)`：该函数显式返回 stats。 [prepare-execution-summary.py，218](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L218)

<a id="source-7c3d88eab56a3e"></a> 入口 `get_summary_heading(summary,walltime)` 转调 get_summary_stats。静态转调只能确定调用链，不证明一次指定输入实际运行。 [prepare-execution-summary.py，250](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L250)

<a id="source-534dfeac1f75c3"></a> 入口 `get_project_heading(project,project_summary)` 转调 get_summary_stats。静态转调只能确定调用链，不证明一次指定输入实际运行。 [prepare-execution-summary.py，259](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L259)

<a id="source-f18461caff1826"></a> 入口 `get_value_line(value,value_summary,tag_summary)` 转调 get_summary_stats。静态转调只能确定调用链，不证明一次指定输入实际运行。 [prepare-execution-summary.py，304](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L304)

<a id="source-5bebb642877138"></a> 入口 `write_project_summary(idx,project,project_summary)` 转调 get_project_summary_body。静态转调只能确定调用链，不证明一次指定输入实际运行。 [prepare-execution-summary.py，339](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L339)

<a id="source-4c204e186d3067"></a> 入口 `write_workflow_summary(workflow,job_times)` 转调 build_summary, get_summary_heading, write_project_summary。静态转调只能确定调用链，不证明一次指定输入实际运行。 [prepare-execution-summary.py，348](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L348)

<a id="source-0b6731397c5c50"></a> `update_summary_entry(entry,job,job_times)`：该函数显式返回 entry。 [prepare-execution-summary.py，61](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-results/prepare-execution-summary.py#L61)

<a id="source-60eb9413c43980"></a> 入口 `profile_command(model,model_config)` 转调 cli.command。静态转调只能确定调用链，不证明一次指定输入实际运行。 [main.py，227](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/main.py#L227)

<a id="source-1392564380229b"></a> 入口 `kvcache_command(model,model_config)` 转调 cli.command。静态转调只能确定调用链，不证明一次指定输入实际运行。 [main.py，267](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/main.py#L267)

<a id="source-a7fc97d614a708"></a> 入口 `plan_command(model,model_config,model_configs,format)` 转调 cli.command。静态转调只能确定调用链，不证明一次指定输入实际运行。 [main.py，83](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/kvbench/main.py#L83)

<a id="source-b56bcdfd335fe1"></a> 在本实现 `BlockReduce`。绑定 cub::BlockReduce（剩余模板参数见原行）。 [block_scope.rst，71](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/block_scope.rst#L71)

<a id="source-8c43469bd7ce9d"></a> 在本实现 `BlockReduce`。绑定 cub::BlockReduce（剩余模板参数见原行）。 [developer_overview.rst，111](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer_overview.rst#L111)

<a id="source-822bd501c6c6fd"></a> 入口 `get_epilogue_args(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，101](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L101)

<a id="source-731f2da18689c5"></a> 入口 `get_epilogue_args(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，101](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L101)

<a id="source-2b5a2aa4da8295"></a> 入口 `get_epilogue_args(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，101](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L101)

<a id="source-c79015e78d5147"></a> 入口 `get_epilogue_bias_ldm(layer_info)` 转调 get_epilogue_add_bias_tp。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，118](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L118)

<a id="source-053a1bdd89ac70"></a> 入口 `get_epilogue_bias_ldm(layer_info)` 转调 get_epilogue_add_bias_tp。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，118](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L118)

<a id="source-60b1ab24d61256"></a> 入口 `get_epilogue_bias_ldm(layer_info)` 转调 get_epilogue_add_bias_tp。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，118](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L118)

<a id="source-f61e72cc5eb6b7"></a> 入口 `get_epilogue_tp(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，89](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L89)

<a id="source-a55cfd8e45ddf8"></a> 入口 `get_epilogue_tp(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，89](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L89)

<a id="source-7e1b71fc1a9acb"></a> 入口 `get_epilogue_tp(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，89](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L89)

<a id="source-badca28920fa4e"></a> 入口 `get_epilogue_add_bias_or_not(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，93](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L93)

<a id="source-ca72ba4f8fd39c"></a> 入口 `get_epilogue_add_bias_or_not(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，93](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L93)

<a id="source-143dbe34f1ff1a"></a> 入口 `get_epilogue_add_bias_or_not(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，93](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L93)

<a id="source-315ce00f69ce77"></a> 入口 `get_epilogue_add_bias_tp(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，97](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L97)

<a id="source-e7f7ff12ce4f06"></a> 入口 `get_epilogue_add_bias_tp(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，97](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L97)

<a id="source-25f75eb8188249"></a> 入口 `get_epilogue_add_bias_tp(layer_info)` 转调 get_epilogue_info。静态转调只能确定调用链，不证明一次指定输入实际运行。 [helper.py，97](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L97)

<a id="source-d91bc0a7d362ad"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [blackwell_functionality.md，468](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L468)

<a id="source-f362bfb7b98253"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [blackwell_functionality.md，498](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/blackwell_functionality.md#L498)

<a id="source-d1f0806b71bab8"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [blackwell_functionality.md，577](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L577)

<a id="source-87efac1020100e"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [blackwell_functionality.md，577](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L577)

<a id="source-12e552509a52f4"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [blackwell_functionality.md，577](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L577)

<a id="source-fed47e71a6263a"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [blackwell_functionality.md，607](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L607)

<a id="source-41e264a088c674"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [blackwell_functionality.md，607](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L607)

<a id="source-1d941065f3d22c"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [blackwell_functionality.md，607](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L607)

<a id="source-e4fb69b9110fdb"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::Gemm（剩余模板参数见原行）。 [gemm_api.md，88](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api.md#L88)

<a id="source-c97100fa119dfd"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::Gemm（剩余模板参数见原行）。 [gemm_api.md，88](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api.md#L88)

<a id="source-b47652040792d5"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::DefaultEpilogue（剩余模板参数见原行）。 [gemm_api_3x.md，128](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api_3x.md#L128)

<a id="source-e11792e0de3d37"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::DefaultEpilogue（剩余模板参数见原行）。 [gemm_api_3x.md，128](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L128)

<a id="source-329642e6e0f1bd"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [gemm_api_3x.md，135](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api_3x.md#L135)

<a id="source-f209ab0cd99d8d"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [gemm_api_3x.md，135](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L135)

<a id="source-d56cc827504267"></a> 在本实现 `GemmHandle`。绑定 cutlass::gemm::device::GemmUniversalAdapter（剩余模板参数见原行）。 [gemm_api_3x.md，143](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api_3x.md#L143)

<a id="source-ad05ee05254572"></a> 在本实现 `GemmHandle`。绑定 cutlass::gemm::device::GemmUniversalAdapter（剩余模板参数见原行）。 [gemm_api_3x.md，143](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L143)

<a id="source-71b01a84db5660"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::Gemm（剩余模板参数见原行）。 [quickstart.md，252](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L252)

<a id="source-a78c549ee48380"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::Gemm（剩余模板参数见原行）。 [quickstart.md，252](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L252)

<a id="source-fca9a91d0fabc8"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::DefaultEpilogue（剩余模板参数见原行）。 [quickstart.md，387](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L387)

<a id="source-8565a34c64d646"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::DefaultEpilogue（剩余模板参数见原行）。 [quickstart.md，387](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L387)

<a id="source-266bdf06ca6f6b"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [quickstart.md，392](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L392)

<a id="source-0eb68ec1c58fe6"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [quickstart.md，392](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L392)

<a id="source-409f71c778214b"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::GemmUniversalAdapter（剩余模板参数见原行）。 [quickstart.md，398](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L398)

<a id="source-5b86acd9bc6a61"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::GemmUniversalAdapter（剩余模板参数见原行）。 [quickstart.md，398](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L398)

<a id="source-701f5509b0fd4e"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [quickstart.md，694](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L694)

<a id="source-f598af25bf8748"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [quickstart.md，694](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L694)

<a id="source-b06b5ab2115d3b"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [quickstart.md，723](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L723)

<a id="source-6ff6289065d47c"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [quickstart.md，723](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L723)

<a id="source-cf32e512890c7b"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::Gemm（剩余模板参数见原行）。 [gemm_api.md，90](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api.md#L90)

<a id="source-0b34171d8e74c3"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::DefaultEpilogue（剩余模板参数见原行）。 [gemm_api_3x.md，130](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api_3x.md#L130)

<a id="source-7828335a71d4c0"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [gemm_api_3x.md，137](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api_3x.md#L137)

<a id="source-29c821aa57be7e"></a> 在本实现 `GemmHandle`。绑定 cutlass::gemm::device::GemmUniversalAdapter（剩余模板参数见原行）。 [gemm_api_3x.md，145](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/gemm_api_3x.md#L145)

<a id="source-8b617206cec4e4"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::Gemm（剩余模板参数见原行）。 [quickstart.md，249](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L249)

<a id="source-e37f83c0820892"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::DefaultEpilogue（剩余模板参数见原行）。 [quickstart.md，384](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L384)

<a id="source-5fd0acd85852f0"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [quickstart.md，389](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L389)

<a id="source-99dcd9fc185ed0"></a> 在本实现 `Gemm`。绑定 cutlass::gemm::device::GemmUniversalAdapter（剩余模板参数见原行）。 [quickstart.md，395](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L395)

<a id="source-419bb99440b6c1"></a> 在本实现 `CollectiveEpilogue`。绑定 cutlass::epilogue::collective::CollectiveBuilder（剩余模板参数见原行）。 [quickstart.md，691](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L691)

<a id="source-812d0f6cf9b54c"></a> 在本实现 `GemmKernel`。绑定 cutlass::gemm::kernel::GemmUniversal（剩余模板参数见原行）。 [quickstart.md，720](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/quickstart.md#L720)

<a id="source-f5278f1e3366f8"></a> `summarize_data_per_comm_coll_type(output_root,comm_type,coll_type,output_dir_name)`：该函数显式返回 df。 [perf_summary_exporter.py，356](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L356)

<a id="source-399656c0ff66ed"></a> 入口 `generate_summary(output_root,comm_type,coll_type,output_dir_name)` 转调 summarize_data_per_comm_coll_type。静态转调只能确定调用链，不证明一次指定输入实际运行。 [perf_summary_exporter.py，511](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L511)

<a id="source-05918624998e0b"></a> 入口 `generate_summary_wrapper(args)` 转调 generate_summary。静态转调只能确定调用链，不证明一次指定输入实际运行。 [perf_summary_exporter.py，525](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L525)

<a id="source-0273c57eea149d"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-c9d50c60a6d98e"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'gemm1_out_size', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4863b01a2d2579"></a> 接口字段 `inputs/gemm1_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'gemm1_out_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-067b5b9b33dd40"></a> 接口字段 `inputs/gemm1_alpha` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-283bb0d6f467a6"></a> 接口字段 `inputs/gemm1_beta` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-3b4bf9ca37bdec"></a> 接口字段 `inputs/gemm1_clamp_limit` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-9543ed1871667e"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'hidden_size', 'num_packed_intermediat。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-fcc34bf57ff05a"></a> 接口字段 `inputs/gemm2_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-16155db712d4a0"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-cf577bb7a275e5"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'gemm1_out_size', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-ee070b16e0e51e"></a> 接口字段 `inputs/gemm1_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'gemm1_out_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-c1afb7fbc1cb26"></a> 接口字段 `inputs/gemm1_alpha` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-70e5c20228e3ff"></a> 接口字段 `inputs/gemm1_beta` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-c0313672c1dcf3"></a> 接口字段 `inputs/gemm1_clamp_limit` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-53c788956abfac"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'hidden_size', 'num_packed_intermediat。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-736cf4d41dc0b7"></a> 接口字段 `inputs/gemm2_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

[返回接口的参数、形状和实际转调（1）专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
