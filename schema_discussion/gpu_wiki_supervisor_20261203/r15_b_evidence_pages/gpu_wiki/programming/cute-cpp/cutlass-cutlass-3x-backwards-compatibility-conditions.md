# CUTLASS · cutlass_3x_backwards_compatibility 的版本化配置

同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。

<a id="row-f25ac5ceff8c92"></a> `A`（CUTLASS 2.x layout tags and CUTLASS 3.0 major modes），2.x Shape `M x K`；3.x Shape/Stride `M x K x L`；CUTLASS 2.x layout `ColumnMajor`；Logical major mode `M major`；Major ordinal `0 (outer)`。 [固定手册第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L293)

<a id="row-2b9908674a3e66"></a> `A`（CUTLASS 2.x layout tags and CUTLASS 3.0 major modes），2.x Shape `M x K`；3.x Shape/Stride `M x K x L`；CUTLASS 2.x layout `RowMajor`；Logical major mode `K major`；Major ordinal `1 (inner)`。 [固定手册第 294 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L294)

<a id="row-7ddee41ffdebd9"></a> `B`（CUTLASS 2.x layout tags and CUTLASS 3.0 major modes），2.x Shape `K x N`；3.x Shape/Stride `N x K x L`；CUTLASS 2.x layout `RowMajor`；Logical major mode `N major`；Major ordinal `0 (outer)`。 [固定手册第 295 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L295)

<a id="row-1df223a3b61a09"></a> `B`（CUTLASS 2.x layout tags and CUTLASS 3.0 major modes），2.x Shape `K x N`；3.x Shape/Stride `N x K x L`；CUTLASS 2.x layout `ColumnMajor`；Logical major mode `K major`；Major ordinal `1 (inner)`。 [固定手册第 296 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L296)

<a id="row-f76618d6654d7e"></a> `C`（CUTLASS 2.x layout tags and CUTLASS 3.0 major modes），2.x Shape `M x N`；3.x Shape/Stride `M x N x L`；CUTLASS 2.x layout `ColumnMajor`；Logical major mode `M major`；Major ordinal `0 (outer)`。 [固定手册第 297 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L297)

<a id="row-65f76394aa1860"></a> `C`（CUTLASS 2.x layout tags and CUTLASS 3.0 major modes），2.x Shape `M x N`；3.x Shape/Stride `M x N x L`；CUTLASS 2.x layout `RowMajor`；Logical major mode `N major`；Major ordinal `1 (inner)`。 [固定手册第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L298)

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
