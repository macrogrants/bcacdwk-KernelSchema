# CUTLASS · gemm_api_3x 的版本化配置

同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。

<a id="row-1e1b17c054ea87"></a> `Device`（CUTLASS GEMM Components），API Class and/or function names `cutlass::gemm::device::GemmUniversalAdapter`。 [固定手册第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L91)

<a id="row-525e3d862e1356"></a> `Kernel`（CUTLASS GEMM Components），API Class and/or function names `cutlass::gemm::kernel::GemmUniversal`。 [固定手册第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L92)

<a id="row-5c7a66103ea67e"></a> `Collective`（CUTLASS GEMM Components），API Class and/or function names `cutlass::gemm::collective::CollectiveMma  /  cutlass::epilogue::collective::DefaultEpilogue  /  cutlass::epilogue::collective::Epilogue         /`。 [固定手册第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L93)

<a id="row-20605ed10a4a33"></a> `Tiled (MMA and Copy)`（CUTLASS GEMM Components），API Class and/or function names `cute::TiledMma and cute::TiledCopy  /  cute::gemm() and cute::copy()`。 [固定手册第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L94)

<a id="row-18daec9e96865e"></a> `Atom`（CUTLASS GEMM Components），API Class and/or function names `cute::Mma_Atom and cute::Copy_Atom`。 [固定手册第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L95)

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
