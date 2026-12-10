# CUTLASS · implicit_gemm_convolution 的版本化配置

同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。

<a id="row-5c36d759f42760"></a> `8x8x32`（Making use of Tensor Cores），A `int4b_t`；B `int4b_t`；C `int32_t`。 [固定手册第 528 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L528)

<a id="row-edaf5d7dc521da"></a> `8x8x16`（Making use of Tensor Cores），A `int8b_t`；B `int8b_t`；C `int32_t`。 [固定手册第 529 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L529)

<a id="row-ab9788707d33f4"></a> `16x8x8`（Making use of Tensor Cores），A `half`；B `half`；C `half`。 [固定手册第 530 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L530)

<a id="row-7515fd95bab98a"></a> `16x8x8`（Making use of Tensor Cores），A `half`；B `half`；C `float`。 [固定手册第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L531)

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
