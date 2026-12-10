# deepgemm · 按真实参数检查库调用（2）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-8921637c5d3f3"></a> **`DG_HOST_ASSERT`**（`::transform_sf_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `not is_sfa.has_value()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L31)

<a id="api-483a3cfa26320"></a> **`DG_HOST_ASSERT`**（`::transform_sf_pair_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `recipe_a.has_value() != recipe.has_value()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L80)

<a id="api-f036108387b82"></a> **`DG_HOST_ASSERT`**（`::transform_sf_pair_into_required_layout`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `recipe_a.has_value() == recipe_b.has_value()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L79)

<a id="api-37bb50ba3d5c3"></a> **`DG_HOST_ASSERT`**（`Compiler::Compiler`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `not cuda_home.empty()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L45)

<a id="api-8397c72b67bc3"></a> **`DG_HOST_ASSERT`**（`Compiler::Compiler`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `not cuobjdump_path.empty()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L46)

<a id="api-0c1887892f2a8"></a> **`DG_HOST_ASSERT`**（`Compiler::Compiler`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `not library_include_path.empty()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L44)

<a id="api-ef4a078b7b0dd"></a> **`DG_HOST_ASSERT`**（`Compiler::Compiler`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `not library_root_path.empty()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L43)

<a id="api-628d7ddce30d4"></a> **`DG_HOST_ASSERT`**（`Compiler::build`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `runtime != nullptr`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L147)

<a id="api-552ac2dfbc6e7"></a> **`DG_HOST_ASSERT`**（`Compiler::disassemble`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `false and "cuobjdump failed"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L159)

<a id="api-5ef52929cb2d6"></a> **`DG_HOST_ASSERT`**（`Compiler::put`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `out.write(data.data(), data.size())`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L92)

<a id="api-b451a554cdacc"></a> **`DG_HOST_ASSERT`**（`GemmDesc::check_validity`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `a_dtype == torch::kBFloat16 and b_dtype == torch::kBFloat16`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/config.hpp#L41)

<a id="api-6a248d32586d6"></a> **`DG_HOST_ASSERT`**（`GemmDesc::check_validity`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `a_dtype == torch::kFloat8_e4m3fn or a_dtype == kPackedFP4`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/config.hpp#L43)

<a id="api-7e7d4592c4ca1"></a> **`DG_HOST_ASSERT`**（`GemmDesc::check_validity`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `b_dtype == torch::kFloat8_e4m3fn or b_dtype == kPackedFP4`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/config.hpp#L44)

<a id="api-7b7754577bc46"></a> **`DG_HOST_ASSERT`**（`GemmDesc::check_validity`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `cd_dtype == torch::kBFloat16 or cd_dtype == torch::kFloat`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/config.hpp#L46)

<a id="api-c9e048b797a02"></a> **`DG_HOST_ASSERT`**（`GemmDesc::check_validity`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `num_sms % 2 == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/config.hpp#L47)

<a id="api-af93c89a21bf0"></a> **`DG_HOST_ASSERT`**（`KernelRuntime::KernelRuntime`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `exit_code == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/kernel_runtime.hpp#L58)

<a id="api-8750034644fac"></a> **`DG_HOST_ASSERT`**（`KernelRuntime::KernelRuntime`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `not cuda_home.empty()`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/kernel_runtime.hpp#L37)

<a id="api-e3cba2ea2ab33"></a> **`DG_HOST_ASSERT`**（`KernelRuntime::KernelRuntime`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `symbol_names.size() == 1`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/kernel_runtime.hpp#L79)

<a id="api-1cad2ffbc6487"></a> **`DG_HOST_ASSERT`**（`KernelRuntime::check_validity`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `false and "Corrupted JIT cache directory"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/kernel_runtime.hpp#L107)

<a id="api-8d47e9b1d7490"></a> **`DG_HOST_ASSERT`**（`NVCCCompiler::compile`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `false and "NVCC PTX compilation failed"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L240)

<a id="api-dcacd02ff27f9"></a> **`DG_HOST_ASSERT`**（`NVCCCompiler::compile`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `false and "NVCC compilation failed"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L228)

<a id="api-dc0484103f72e"></a> **`DG_HOST_ASSERT`**（`NVCCCompiler::compile`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `not std::regex_search(output, std::regex(R"(Local memory used)"))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L246)

<a id="api-b7570de2e7e46"></a> **`DG_HOST_ASSERT`**（`NVCCCompiler::get_nvcc_version`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `(major > 12 or (major == 12 and minor >= 3)) and "NVCC version should be >= 12.3"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L187)

<a id="api-6721fc0abdace"></a> **`DG_HOST_ASSERT`**（`NVCCCompiler::get_nvcc_version`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `return_code == 0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L180)

<a id="api-d1c802d1027c5"></a> **`DG_HOST_ASSERT`**（`NVCCCompiler::get_nvcc_version`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `std::filesystem::exists(nvcc_path)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L175)

<a id="api-b27a2a1838441"></a> **`DG_HOST_ASSERT`**（`NVCCCompiler::get_nvcc_version`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `std::regex_search(output, match, std::regex(R"(release (\d+\.\d+))"))`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L185)

<a id="api-656691fb5f80d"></a> **`DG_HOST_ASSERT`**（`NVRTCCompiler::NVRTCCompiler`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `(major > 12 or (major == 12 and minor >= 3)) and "NVRTC version should be >= 12.3"`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L261)

<a id="api-0628094d563c9"></a> **`DG_HOST_ASSERT`**（`NVRTCCompiler::compile`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `log_size > 1`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L321)

<a id="api-84dda7a21f7d9"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::NVRTCCompiler`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcVersion(&major, &minor)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L259)

<a id="api-f201b07002b7e"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::compile`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcCreateProgram(&program, code.c_str(), "kernel.cu", 0, nullptr, nullptr)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L313)

<a id="api-d7a18085540a3"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::compile`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcDestroyProgram(&program)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L350)

<a id="api-919fa5cfab055"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::compile`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcGetCUBIN(program, cubin_data.data())`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L344)

<a id="api-33cc7ae073a48"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::compile`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcGetCUBINSize(program, &cubin_size)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L342)

<a id="api-0be398df160b8"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::compile`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcGetPTX(program, ptx_data.data())`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L334)

<a id="api-ca918407076b3"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::compile`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcGetPTXSize(program, &ptx_size)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L332)

<a id="api-afb7aa4bd9d8a"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::compile`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcGetProgramLog(program, compilation_log.data())`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L324)

<a id="api-8baa190be7a07"></a> **`DG_NVRTC_CHECK`**（`NVRTCCompiler::compile`）。检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块。实参 `nvrtcGetProgramLogSize(program, &log_size)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/compiler.hpp#L318)

<a id="api-9325182364b85"></a> **`TensorOptions`**（`::get_symm_buffer_size_for_mega_moe`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L125)

<a id="api-94e457fddaf69"></a> **`TensorOptions`**（`::get_symm_buffer_size_for_mega_moe`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L129)

<a id="api-fa71f57cabce6"></a> **`TensorOptions`**（`::get_symm_buffer_size_for_mega_moe`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L133)

<a id="api-a633f057f18ce"></a> **`TensorOptions`**（`::get_symm_buffer_size_for_mega_moe`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L137)

<a id="api-31c241e3432f3"></a> **`TensorOptions`**（`::get_symm_buffer_size_for_mega_moe`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L141)

<a id="api-91267afc0713d"></a> **`TensorOptions`**（`::get_symm_buffer_size_for_mega_moe`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L146)

<a id="api-894f64a0f3db1"></a> **`TensorOptions`**（`::get_symm_buffer_size_for_mega_moe`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L150)

<a id="api-b5774f45a615c"></a> **`TensorOptions`**（`::get_symm_buffer_size_for_mega_moe`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/mega.hpp#L155)

<a id="api-278ca8614b9be"></a> **`TensorOptions`**（`::transform_sf_into_required_layout`）。组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用。无显式数据实参。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/apis/layout.hpp#L52)

<a id="api-cd0982cd9ad2a"></a> **`get_best_config`**（`::sm100_bf16_bhd_hdr_bhr`）。根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录。模板选择 `SM100ArchSpec`；实参 `desc`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L384)

<a id="api-c5d8ea6b9433c"></a> **`get_best_config`**（`::sm100_bf16_bhr_hdr_bhd`）。根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录。模板选择 `SM100ArchSpec`；实参 `desc`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L336)

<a id="api-7e6fdae93f838"></a> **`get_best_config`**（`::sm100_bf16_gemm`）。根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录。模板选择 `SM100ArchSpec`；实参 `desc`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L98)

<a id="api-2c1255414226e"></a> **`get_best_config`**（`::sm100_bf16_k_grouped_gemm`）。根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录。模板选择 `SM100ArchSpec`；实参 `desc`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L284)

<a id="api-3a537ddcb00a1"></a> **`get_best_config`**（`::sm100_m_grouped_bf16_gemm_contiguous`）。根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录。模板选择 `SM100ArchSpec`；实参 `desc`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L167)

<a id="api-9932033563ce1"></a> **`get_best_config`**（`::sm100_m_grouped_bf16_gemm_masked`）。根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录。模板选择 `SM100ArchSpec`；实参 `desc`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L222)

<a id="api-47c7ef01fd2fb"></a> **`get_best_config`**（`::sm90_fp8_gemm_1d1d`）。根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录。模板选择 `SM90ArchSpec`；实参 `desc`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L99)

<a id="api-bc44e305a30e3"></a> **`get_best_config`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录。模板选择 `SM90ArchSpec`；实参 `desc`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L182)

<a id="api-3a101db02ca43"></a> **`get_cublaslt_layout`**（`::cublaslt_bhd_hdr_bhr`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `CUDA_R_16BF`, `k`, `n`, `lhs.stride(0)`, `h`, `lhs.stride(1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L145)

<a id="api-ef0903f46322c"></a> **`get_cublaslt_layout`**（`::cublaslt_bhd_hdr_bhr`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `CUDA_R_16BF`, `m`, `k`, `rhs.stride(1)`, `h`, `rhs.stride(0)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L144)

<a id="api-c7c4091f7abb0"></a> **`get_cublaslt_layout`**（`::cublaslt_bhd_hdr_bhr`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `CUDA_R_16BF`, `m`, `n`, `out.stride(0)`, `h`, `out.stride(1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L146)

<a id="api-41b1b2125e1c8"></a> **`get_cublaslt_layout`**（`::cublaslt_bhr_hdr_bhd`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `CUDA_R_16BF`, `k`, `m`, `rhs.stride(1)`, `h`, `rhs.stride(0)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L129)

<a id="api-41327779cbfc0"></a> **`get_cublaslt_layout`**（`::cublaslt_bhr_hdr_bhd`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `CUDA_R_16BF`, `k`, `n`, `lhs.stride(0)`, `h`, `lhs.stride(1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L130)

<a id="api-b54e43e619c6b"></a> **`get_cublaslt_layout`**（`::cublaslt_bhr_hdr_bhd`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `CUDA_R_16BF`, `m`, `n`, `out.stride(0)`, `h`, `out.stride(1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L131)

<a id="api-bdc31cf43960f"></a> **`get_cublaslt_layout`**（`::cublaslt_gemm`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `cuda_type_a`, `k`, `n`, `rhs.stride(0)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L113)

<a id="api-ea530cb614aee"></a> **`get_cublaslt_layout`**（`::cublaslt_gemm`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `cuda_type_a`, `n`, `k`, `rhs.stride(1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L114)

<a id="api-476c028ef3989"></a> **`get_cublaslt_layout`**（`::cublaslt_gemm`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `cuda_type_b`, `k`, `m`, `lhs.stride(0)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L115)

<a id="api-1af229f9c7c99"></a> **`get_cublaslt_layout`**（`::cublaslt_gemm`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `cuda_type_b`, `m`, `k`, `lhs.stride(1)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L116)

<a id="api-e73282c3dbb5c"></a> **`get_cublaslt_layout`**（`::cublaslt_gemm`）。构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容。实参 `cuda_type_d`, `n`, `m`, `out.stride(0)`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L117)

<a id="api-772822676c9ce"></a> **`make_tma_a_desc`**（`::sm100_bf16_gemm`）。为 GEMM 的 A 构造 TMA 描述符，按实际元素、维度和步长解释。实参 `major_a`, `a`, `m`, `k`, `config.storage_config.load_block_m`, `config.layout.block_k`, `static_cast<int>(a.stride(get_non_contiguous_dim(major_a)))`, `1`, `config.storage_config.swizzle_a_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L100)

<a id="api-494a358f636de"></a> **`make_tma_a_desc`**（`::sm100_bf16_k_grouped_gemm`）。为 GEMM 的 A 构造 TMA 描述符，按实际元素、维度和步长解释。实参 `cute::UMMA::Major::MN`, `a`, `m`, `sum_k`, `config.storage_config.load_block_m`, `config.layout.block_k`, `static_cast<int>(a.stride(0))`, `1`, `config.storage_config.swizzle_a_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L287)

<a id="api-27e2f49cea910"></a> **`make_tma_a_desc`**（`::sm100_m_grouped_bf16_gemm_contiguous`）。为 GEMM 的 A 构造 TMA 描述符，按实际元素、维度和步长解释。实参 `major_a`, `a`, `m`, `k`, `config.storage_config.load_block_m`, `config.layout.block_k`, `static_cast<int>(a.stride(get_non_contiguous_dim(major_a)))`, `1`, `config.storage_config.swizzle_a_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L169)

<a id="api-36e1136adbf12"></a> **`make_tma_a_desc`**（`::sm100_m_grouped_bf16_gemm_masked`）。为 GEMM 的 A 构造 TMA 描述符，按实际元素、维度和步长解释。实参 `major_a`, `a`, `m`, `k`, `config.storage_config.load_block_m`, `config.layout.block_k`, `static_cast<int>(a.stride(get_non_contiguous_dim(major_a)))`, `num_groups`, `config.storage_config.swizzle_a_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L224)

<a id="api-c3d8a8278eb31"></a> **`make_tma_a_desc`**（`::sm90_fp8_gemm_1d1d`）。为 GEMM 的 A 构造 TMA 描述符，按实际元素、维度和步长解释。实参 `major_a`, `a`, `m`, `k`, `config.storage_config.load_block_m`, `config.layout.block_k`, `k`, `1`, `config.storage_config.swizzle_a_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L105)

<a id="api-bc76da64404ab"></a> **`make_tma_a_desc`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。为 GEMM 的 A 构造 TMA 描述符，按实际元素、维度和步长解释。实参 `major_a`, `a`, `m`, `first_k`, `config.storage_config.load_block_m`, `config.layout.block_k`, `first_k`, `1`, `config.storage_config.swizzle_a_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L188)

<a id="api-ba54a07372502"></a> **`make_tma_b_desc`**（`::sm100_bf16_gemm`）。为 GEMM 的 B 构造 TMA 描述符，转置需求取决于权重存储。实参 `major_b`, `b`, `n`, `k`, `config.storage_config.load_block_n`, `config.layout.block_k`, `static_cast<int>(b.stride(get_non_contiguous_dim(major_b)))`, `1`, `config.storage_config.swizzle_b_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L105)

<a id="api-86ce0f7aed158"></a> **`make_tma_b_desc`**（`::sm100_bf16_k_grouped_gemm`）。为 GEMM 的 B 构造 TMA 描述符，转置需求取决于权重存储。实参 `cute::UMMA::Major::MN`, `b`, `n`, `sum_k`, `config.storage_config.load_block_n`, `config.layout.block_k`, `static_cast<int>(b.stride(0))`, `1`, `config.storage_config.swizzle_b_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L292)

<a id="api-769f2cb10682a"></a> **`make_tma_b_desc`**（`::sm100_m_grouped_bf16_gemm_contiguous`）。为 GEMM 的 B 构造 TMA 描述符，转置需求取决于权重存储。实参 `major_b`, `b`, `n`, `k`, `config.storage_config.load_block_n`, `config.layout.block_k`, `static_cast<int>(b.stride(get_non_contiguous_dim(major_b)))`, `num_groups`, `config.storage_config.swizzle_b_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L174)

<a id="api-5f053f4e1c1e6"></a> **`make_tma_b_desc`**（`::sm100_m_grouped_bf16_gemm_masked`）。为 GEMM 的 B 构造 TMA 描述符，转置需求取决于权重存储。实参 `major_b`, `b`, `n`, `k`, `config.storage_config.load_block_n`, `config.layout.block_k`, `static_cast<int>(b.stride(get_non_contiguous_dim(major_b)))`, `num_groups`, `config.storage_config.swizzle_b_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L229)

<a id="api-0c7bd542faef0"></a> **`make_tma_b_desc`**（`::sm90_fp8_gemm_1d1d`）。为 GEMM 的 B 构造 TMA 描述符，转置需求取决于权重存储。实参 `major_b`, `b`, `n`, `k`, `config.storage_config.load_block_n`, `config.layout.block_k`, `k`, `1`, `config.storage_config.swizzle_b_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L109)

<a id="api-20b3f44ef2ebd"></a> **`make_tma_b_desc`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。为 GEMM 的 B 构造 TMA 描述符，转置需求取决于权重存储。实参 `major_b`, `b`, `n`, `first_k`, `config.storage_config.load_block_n`, `config.layout.block_k`, `first_k`, `1`, `config.storage_config.swizzle_b_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L192)

<a id="api-b126ccefdc5c4"></a> **`make_tma_cd_desc`**（`::sm100_bf16_gemm`）。为 C/D 输出或加数路径建立 TMA 描述符，其元素和步长可与 A/B 不同。实参 `d`, `m`, `n`, `config.storage_config.store_block_m`, `config.storage_config.store_block_n`, `static_cast<int>(d.stride(-2))`, `1`, `config.storage_config.swizzle_cd_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L110)

<a id="api-98f945404070a"></a> **`make_tma_cd_desc`**（`::sm100_bf16_k_grouped_gemm`）。为 C/D 输出或加数路径建立 TMA 描述符，其元素和步长可与 A/B 不同。实参 `d`, `m`, `n`, `config.storage_config.store_block_m`, `config.storage_config.store_block_n`, `static_cast<int>(d.stride(1))`, `num_groups`, `config.storage_config.swizzle_cd_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L297)

<a id="api-7d6234565ab80"></a> **`make_tma_cd_desc`**（`::sm100_m_grouped_bf16_gemm_contiguous`）。为 C/D 输出或加数路径建立 TMA 描述符，其元素和步长可与 A/B 不同。实参 `d`, `m`, `n`, `config.storage_config.store_block_m`, `config.storage_config.store_block_n`, `static_cast<int>(d.stride(-2))`, `1`, `config.storage_config.swizzle_cd_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L179)

<a id="api-ef422da0f7901"></a> **`make_tma_cd_desc`**（`::sm100_m_grouped_bf16_gemm_masked`）。为 C/D 输出或加数路径建立 TMA 描述符，其元素和步长可与 A/B 不同。实参 `d`, `m`, `n`, `config.storage_config.store_block_m`, `config.storage_config.store_block_n`, `static_cast<int>(d.stride(-2))`, `num_groups`, `config.storage_config.swizzle_cd_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L234)

<a id="api-e6cd1e88f8dca"></a> **`make_tma_cd_desc`**（`::sm90_fp8_gemm_1d1d`）。为 C/D 输出或加数路径建立 TMA 描述符，其元素和步长可与 A/B 不同。实参 `d`, `m`, `n`, `config.storage_config.store_block_m`, `config.storage_config.store_block_n`, `static_cast<int>(d.stride(-2))`, `1`, `0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L117)

<a id="api-fa1bfb165e9cf"></a> **`make_tma_cd_desc`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。为 C/D 输出或加数路径建立 TMA 描述符，其元素和步长可与 A/B 不同。实参 `d`, `m`, `n`, `config.storage_config.store_block_m`, `config.storage_config.store_block_n`, `static_cast<int>(d.stride(-2))`, `num_groups`, `config.storage_config.swizzle_cd_mode`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L200)

<a id="api-105b9a069b2d9"></a> **`make_tma_sf_desc`**（`::sm100_fp8_fp4_mega_moe`）。为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局。实参 `cute::UMMA::Major::MN`, `l1_acts_sf`, `config.num_sf_ring_tokens`, `hidden`, `config.sf_block_m`, `kGranK`, `1`, `0`, `0`, `false`, `sf_smem_outer_dim`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_mega_moe.hpp#L148)

<a id="api-8df537d35d915"></a> **`make_tma_sf_desc`**（`::sm100_fp8_fp4_mega_moe`）。为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局。实参 `cute::UMMA::Major::MN`, `l1_weights_sf`, `intermediate_hidden * 2`, `hidden`, `config.block_n`, `kGranK`, `num_experts_per_rank`, `0`, `0`, `false`, `sf_smem_outer_dim`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_mega_moe.hpp#L158)

<a id="api-0aae81237563c"></a> **`make_tma_sf_desc`**（`::sm100_fp8_fp4_mega_moe`）。为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局。实参 `cute::UMMA::Major::MN`, `l2_acts_sf`, `config.num_sf_ring_tokens`, `intermediate_hidden`, `config.sf_block_m`, `kGranK`, `1`, `0`, `0`, `false`, `sf_smem_outer_dim`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_mega_moe.hpp#L176)

<a id="api-87da3299c6269"></a> **`make_tma_sf_desc`**（`::sm100_fp8_fp4_mega_moe`）。为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局。实参 `cute::UMMA::Major::MN`, `l2_weights_sf`, `hidden`, `intermediate_hidden`, `config.block_n`, `kGranK`, `num_experts_per_rank`, `0`, `0`, `false`, `sf_smem_outer_dim`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_mega_moe.hpp#L186)

<a id="api-786d86a4bacd1"></a> **`make_tma_sf_desc`**（`::sm90_fp8_gemm_1d1d`）。为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局。实参 `cute::UMMA::Major::MN`, `sfa`, `m`, `k`, `config.layout.block_m`, `config.layout.block_k`, `1`, `0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L113)

<a id="api-2df9cefbc5049"></a> **`make_tma_sf_desc`**（`::sm90_fp8_gemm_1d1d`）。为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局。实参 `cute::UMMA::Major::MN`, `sfb`, `n`, `k`, `config.layout.block_n`, `config.layout.block_k`, `1`, `0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L115)

<a id="api-078e08bf1399b"></a> **`make_tma_sf_desc`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局。实参 `cute::UMMA::Major::MN`, `sfa`, `m`, `sum_sf_k * 128`, `config.layout.block_m`, `config.layout.block_k`, `1`, `0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L196)

<a id="api-abe802256030a"></a> **`make_tma_sf_desc`**（`::sm90_k_grouped_fp8_gemm_1d1d`）。为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局。实参 `cute::UMMA::Major::MN`, `sfb`, `n`, `sum_sf_k * 128`, `config.layout.block_n`, `config.layout.block_k`, `1`, `0`。 [实际使用处](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm90_fp8_gemm_1d1d.hpp#L198)

[返回deepgemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
