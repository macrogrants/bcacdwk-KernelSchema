# flashinfer · 按真实参数检查库调用（1）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-b54ab650bc47d"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::CutlassFp4GemmRunner`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L160)

<a id="api-afddf05d4e2ed"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::CutlassFp4GemmRunner`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L254)

<a id="api-b5056834db4f0"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::CutlassFp4GemmRunner`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L153)

<a id="api-b03a37ac46c16"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::dispatchToArch`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L166)

<a id="api-6fbbcc7c778d5"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::dispatchToArch`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L260)

<a id="api-2c845701e0d81"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::dispatchToArch`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L159)

<a id="api-491afbe1c28e6"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L182)

<a id="api-22288caa11158"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L188)

<a id="api-217f20913778b"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L276)

<a id="api-58f577eec1fdf"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L282)

<a id="api-ba3e074f11af3"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L175)

<a id="api-904d07e458d82"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L181)

<a id="api-1e9b468cc6b05"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `reinterpret_cast<T*>(D)`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L188)

<a id="api-ac6490b1ca592"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `reinterpret_cast<T*>(D)`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L282)

<a id="api-e8973ee18dd28"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::gemm`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `reinterpret_cast<T*>(D)`, `A`, `B`, `input_sf`, `weight_sf`, `global_sf`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `workspace`, `workspaceBytes`, `stream`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L181)

<a id="api-b769c89f5a3e8"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getConfigs`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L194)

<a id="api-7805ef7fdd168"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getConfigs`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L288)

<a id="api-a8126cba74b10"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getConfigs`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L187)

<a id="api-12d75bf7dd822"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L254)

<a id="api-d96d00e53fac1"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L274)

<a id="api-0b9588dad97e7"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L349)

<a id="api-d785f28c6dacf"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L369)

<a id="api-13f557efa302b"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L244)

<a id="api-2dfc9b385c77d"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L264)

<a id="api-18456356e77de"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `m`, `n`, `k`, `batch_count`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L274)

<a id="api-a8eff4759391d"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `m`, `n`, `k`, `batch_count`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L369)

<a id="api-07d69d152f493"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSize`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `m`, `n`, `k`, `batch_count`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L264)

<a id="api-c504288f0fb14"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L234)

<a id="api-7ea260d3d6a69"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L238)

<a id="api-11aaf38a7b564"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L241)

<a id="api-582e5e0261410"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L329)

<a id="api-cae1ad74b47e7"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L333)

<a id="api-25f3a4afbbc9e"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L336)

<a id="api-4b4cc1685c3e0"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L224)

<a id="api-5e5271bc8455f"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L228)

<a id="api-46d3d85d203b2"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L231)

<a id="api-f339cb51bc089"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `nullptr`, `nullptr`, `nullptr`, `nullptr`, `nullptr`, `nullptr`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `nullptr`, `0`, `0`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L241)

<a id="api-4149bda4462e2"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `nullptr`, `nullptr`, `nullptr`, `nullptr`, `nullptr`, `nullptr`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `nullptr`, `0`, `0`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L336)

<a id="api-4b136d4ffedb2"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::getWorkspaceSizeImpl`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`；实参 `nullptr`, `nullptr`, `nullptr`, `nullptr`, `nullptr`, `nullptr`, `m`, `n`, `k`, `batch_count`, `gemmConfig`, `nullptr`, `0`, `0`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L231)

<a id="api-bcaab472bfaa6"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::~CutlassFp4GemmRunner`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template.h#L163)

<a id="api-1848be707bfd7"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::~CutlassFp4GemmRunner`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L257)

<a id="api-a9b2e72afe8cb"></a> **`CutlassFp4GemmRunner`**（`::CutlassFp4GemmRunner<T, fp4GemmType>::~CutlassFp4GemmRunner`）。实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配。模板选择 `T`, `fp4GemmType`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm120.h#L156)

<a id="api-7b729d217f95d"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_bfloat16`, `cutlass::uint4b_t`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_AND_ZEROS`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/bf16_int4_gemm_fg_scalebias.cu#L23)

<a id="api-0280f42c8abb5"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_bfloat16`, `cutlass::uint4b_t`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_ONLY`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/bf16_int4_gemm_fg_scaleonly.cu#L23)

<a id="api-771b6a5172002"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_bfloat16`, `cutlass::uint4b_t`, `cutlass::WeightOnlyQuantOp::PER_COLUMN_SCALE_ONLY`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/bf16_int4_gemm_per_col.cu#L23)

<a id="api-6fa68edbe178d"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_bfloat16`, `uint8_t`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_AND_ZEROS`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/bf16_int8_gemm_fg_scalebias.cu#L23)

<a id="api-53055b0914016"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_bfloat16`, `uint8_t`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_ONLY`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/bf16_int8_gemm_fg_scaleonly.cu#L23)

<a id="api-fa34658bb8436"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_bfloat16`, `uint8_t`, `cutlass::WeightOnlyQuantOp::PER_COLUMN_SCALE_ONLY`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/bf16_int8_gemm_per_col.cu#L23)

<a id="api-32f6d10d31518"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_fp8_e4m3`, `/*Activation Type*/`, `cutlass::uint4b_t`, `/*Weight Type*/`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_AND_ZEROS`, `half`, `/*Scale and Zero Type*/`, `__nv_bfloat16`, `/*Bias type Type*/`, `__nv_bfloat16`, `/*Output type Type*/`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/e4m3_int4_gemm_fg_scalebias_bf16_out_bf16.cu#L23)

<a id="api-44699fc108bf1"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_fp8_e4m3`, `/*Activation Type*/`, `cutlass::uint4b_t`, `/*Weight Type*/`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_AND_ZEROS`, `half`, `/*Scale and Zero Type*/`, `half`, `/*Bias type Type*/`, `half`, `/*Output type Type*/`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/e4m3_int4_gemm_fg_scalebias_f16_out_f16.cu#L23)

<a id="api-40290d7ca245f"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_fp8_e4m3`, `/*Activation Type*/`, `cutlass::uint4b_t`, `/*Weight Type*/`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_ONLY`, `half`, `/*Scale and Zero Type*/`, `__nv_bfloat16`, `/*Bias type Type*/`, `__nv_bfloat16`, `/*Output type Type*/`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/e4m3_int4_gemm_fg_scaleonly_bf16_out_bf16.cu#L23)

<a id="api-7e02a9cd8f33d"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_fp8_e4m3`, `/*Activation Type*/`, `cutlass::uint4b_t`, `/*Weight Type*/`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_ONLY`, `half`, `/*Scale and Zero Type*/`, `half`, `/*Bias type Type*/`, `half`, `/*Output type Type*/`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/e4m3_int4_gemm_fg_scaleonly_f16_out_f16.cu#L23)

<a id="api-5907e8bdd624e"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `__nv_fp8_e4m3`, `/*Activation Type*/`, `cutlass::uint4b_t`, `/*Weight Type*/`, `cutlass::WeightOnlyQuantOp::PER_COLUMN_SCALE_ONLY`, `half`, `/*Scale and Zero Type*/`, `half`, `/*Bias type Type*/`, `half`, `/*Output type Type*/`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/e4m3_int4_gemm_per_col_f16_out_f16.cu#L23)

<a id="api-d5d668ef48736"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `half`, `cutlass::uint4b_t`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_AND_ZEROS`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fp16_int4_gemm_fg_scalebias.cu#L22)

<a id="api-a2b2abbc94c7d"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `half`, `cutlass::uint4b_t`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_ONLY`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fp16_int4_gemm_fg_scaleonly.cu#L22)

<a id="api-b1f6ab1b03078"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `half`, `cutlass::uint4b_t`, `cutlass::WeightOnlyQuantOp::PER_COLUMN_SCALE_ONLY`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fp16_int4_gemm_per_col.cu#L22)

<a id="api-94b9ac78f668c"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `half`, `uint8_t`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_AND_ZEROS`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fp16_int8_gemm_fg_scalebias.cu#L22)

<a id="api-d2bbff0f3370f"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `half`, `uint8_t`, `cutlass::WeightOnlyQuantOp::FINEGRAINED_SCALE_ONLY`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fp16_int8_gemm_fg_scaleonly.cu#L22)

<a id="api-422a20eb2dec4"></a> **`CutlassFpAIntBGemmRunner`**。为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释。模板选择 `half`, `uint8_t`, `cutlass::WeightOnlyQuantOp::PER_COLUMN_SCALE_ONLY`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fp16_int8_gemm_per_col.cu#L22)

<a id="api-9bdabe669117d"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_bfloat16`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L24)

<a id="api-e34c50720e2a4"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_bfloat16`, `__nv_fp4_e2m1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L57)

<a id="api-4ec8e257d2570"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_bfloat16`, `__nv_fp8_e4m3`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L41)

<a id="api-f0cb48a8f2d81"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_bfloat16`, `cutlass::uint4b_t`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L26)

<a id="api-3181310989b4e"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_bfloat16`, `uint8_t`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L25)

<a id="api-ed408a05fdf68"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp4_e2m1`, `__nv_fp4_e2m1`, `__nv_bfloat16`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L54)

<a id="api-9ef2fca022333"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp4_e2m1`, `__nv_fp4_e2m1`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L53)

<a id="api-2efd78c6f81c0"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp4_e2m1`, `__nv_fp4_e2m1`, `half`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L48)

<a id="api-7b26abf3c4d68"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp4_e2m1`, `__nv_fp4_e2m1`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L47)

<a id="api-48865fca247d8"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `__nv_fp4_e2m1`, `__nv_bfloat16`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L56)

<a id="api-7e4ee16a26e90"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `__nv_fp4_e2m1`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L55)

<a id="api-178f5ce9fff0d"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `__nv_fp4_e2m1`, `half`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L50)

<a id="api-fc07db14ccc33"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `__nv_fp4_e2m1`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L49)

<a id="api-3cafee978cd25"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `__nv_fp8_e4m3`, `__nv_bfloat16`, `__nv_fp8_e4m3`, `__nv_bfloat16`, `true`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L39)

<a id="api-3256ccae91c61"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `__nv_fp8_e4m3`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L38)

<a id="api-71bb57307ff0f"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `__nv_fp8_e4m3`, `half`, `__nv_fp8_e4m3`, `half`, `true`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L35)

<a id="api-932359d534845"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `__nv_fp8_e4m3`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L34)

<a id="api-6ddcb4ce758ff"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `cutlass::uint4b_t`, `__nv_bfloat16`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L42)

<a id="api-e3c4953cd4c22"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `cutlass::uint4b_t`, `__nv_bfloat16`, `__nv_fp8_e4m3`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L43)

<a id="api-95562375852d4"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `__nv_fp8_e4m3`, `cutlass::uint4b_t`, `half`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L36)

<a id="api-56a74c670e650"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `float`, `float`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L21)

<a id="api-3fefef7963917"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `half`, `__nv_fp4_e2m1`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L51)

<a id="api-a069f013e1579"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `half`, `cutlass::uint4b_t`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L31)

<a id="api-925e9fb0fb3dc"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `half`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L29)

<a id="api-7b3f1048447ed"></a> **`CutlassMoeFCRunner`**。为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤。模板选择 `half`, `uint8_t`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_instantiation.cu#L30)

<a id="api-c0d24403de264"></a> **`DG_HOST_ASSERT`**（`Runtime::Runtime`）。在设备分发前检查该 host 谓词；谓词不满足时停止本条候选。实参 `!cubin.empty() &#124;&#124; isPathValid(path_)`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/runtime.cuh#L63)

<a id="api-2c9338b132f03"></a> **`FLASHINFER_CHECK`**（`::Runner::getWorkspaceSizeInBytes`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `configIndex >= 0 && configIndex < static_cast<int64_t>(mPassingConfigs.size())`, `"Invalid MoE config index "`, `configIndex`, `", valid range is [0, "`, `static_cast<int64_t>(mPassingConfigs.size()) - 1`, `"]."`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L705)

<a id="api-119e7448c3494"></a> **`FLASHINFER_CHECK`**（`::Runner::run`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `configIndex >= 0 && configIndex < static_cast<int64_t>(mPassingConfigs.size())`, `"Invalid MoE config index "`, `configIndex`, `", valid range is [0, "`, `static_cast<int64_t>(mPassingConfigs.size()) - 1`, `"]."`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L758)

<a id="api-bba474af64174"></a> **`FLASHINFER_CHECK`**（`::computeSelectedTileN`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `it != supported_tile_nums.end()`, `"computeSelectedTileN expected exact tile "`, `tile_tokens_dim`, `" in supported_tile_nums (size="`, `supported_tile_nums.size()`, `"). Please keep supported_tile_nums as a dense power-of-2 ladder for this launcher."`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L149)

<a id="api-7911cf1b16c38"></a> **`FLASHINFER_CHECK`**（`::run_selective_state_update_mtp`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `state_batch_idx_dtype.code == dst_state_batch_idx_dtype.code && state_batch_idx_dtype.bits == dst_state_batch_idx_dtype.bits`, `"state_batch_indices and dst_state_batch_indices must have the same dtype"`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L491)

<a id="api-e248f9ead3680"></a> **`FLASHINFER_CHECK`**（`::run_selective_state_update_mtp`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `state_batch_idx_dtype.code == intermediate_idx_dtype.code && state_batch_idx_dtype.bits == intermediate_idx_dtype.bits`, `"state_batch_indices and intermediate_state_indices must have the same dtype"`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L484)

<a id="api-e8f3f84a22b58"></a> **`FLASHINFER_CHECK`**（`::run_selective_state_update_stp`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `state_batch_idx_dtype.code == dst_state_batch_idx_dtype.code && state_batch_idx_dtype.bits == dst_state_batch_idx_dtype.bits`, `"state_batch_indices and dst_state_batch_indices must have the same dtype"`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L250)

<a id="api-aff3aace49c8e"></a> **`FLASHINFER_CHECK`**（`FusedMoeLauncher::prepare_moe_common`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `valid_it != valid_cfgs.end()`, `"Invalid MoE tactic "`, `moe_tactic`, `" for tile_N="`, `tile_tokens_dim`, `". Number of valid tactics for this tile is "`, `valid_cfgs.size()`, `". This often indicates a stale or mismatched autotuner cache entry."`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L552)

<a id="api-4ba82b7100bd1"></a> **`FLASHINFER_CHECK`**（`TllmGenFmhaRunner::TllmGenFmhaRunner`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mDtypeK == DATA_TYPE_E4M3 &#124;&#124; mDtypeK == DATA_TYPE_E2M1 &#124;&#124; mDtypeK == DATA_TYPE_FP16 &#124;&#124; mDtypeK == DATA_TYPE_BF16 &#124;&#124; mDtypeK == DATA_TYPE_INT8`, `"Unsupported K data type: " + std::string(toStr(mDtypeK))`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaRunner.cuh#L41)

<a id="api-b2e2debee57f8"></a> **`FLASHINFER_CHECK`**（`TllmGenFmhaRunner::TllmGenFmhaRunner`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mDtypeOut == DATA_TYPE_E4M3 &#124;&#124; mDtypeOut == DATA_TYPE_FP16 &#124;&#124; mDtypeOut == DATA_TYPE_BF16 &#124;&#124; mDtypeOut == DATA_TYPE_E2M1`, `"Unsupported Output data type: " + std::string(toStr(mDtypeOut))`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaRunner.cuh#L48)

<a id="api-4161abef06b84"></a> **`FLASHINFER_CHECK`**（`TrtllmGenGemmRunner::TrtllmGenGemmRunner`）。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mPassingConfigIndices.size() > 0`, `"No valid tactic found for the given options"`, `"mDtypeA: "`, `gemm::trtllm::gen::dtypeToString(mOptions.eltType)`, `"mDtypeC: "`, `gemm::trtllm::gen::dtypeToString(mOptions.outputType)`, `"mTransposeMmaOutput: "`, `mOptions.transposeMmaOutput`, `"mSfLayoutB: "`, `gemm::trtllm::gen::sfLayoutToString(mOptions.sfLayoutB)`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_gemm_runner.cu#L108)

<a id="api-863df1e800188"></a> **`Layout`**（`CustomStride::make_layout`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `Shape`, `CustomStride`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/util/gather_tensor.hpp#L92)

<a id="api-49b932c3529ee"></a> **`Layout`**（`CustomStride::make_layout`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `Shape`, `CustomStride`；实参 `shape`, `stride`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/util/gather_tensor.hpp#L92)

<a id="api-0cab281fa299e"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_bfloat16`, `__nv_bfloat16`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_bf16_bf16.cu#L21)

<a id="api-fa3dd82d6772d"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_bfloat16`, `__nv_fp4_e2m1`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_bf16_fp4.cu#L21)

<a id="api-da03a255458eb"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_bfloat16`, `__nv_fp8_e4m3`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_bf16_fp8.cu#L21)

<a id="api-260cbac92f04f"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_bfloat16`, `cutlass::uint4b_t`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_bf16_uint4.cu#L21)

<a id="api-39c09b721c0c4"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_bfloat16`, `uint8_t`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_bf16_uint8.cu#L21)

<a id="api-534816387e856"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp4_e2m1`, `__nv_fp4_e2m1`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp4_fp4.cu#L23)

<a id="api-ef4c3b88d7d86"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp4_e2m1`, `__nv_fp4_e2m1`, `half`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp4_fp4.cu#L21)

<a id="api-c03f1cb570def"></a> **`MoeGemmRunner`**。为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定。模板选择 `__nv_fp8_e4m3`, `__nv_fp4_e2m1`, `__nv_bfloat16`。 [实际使用处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_kernels_fp8_fp4.cu#L23)

[返回flashinfer 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
