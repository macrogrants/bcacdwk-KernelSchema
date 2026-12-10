# CUTLASS · 0z_tma_tensors 的版本化配置

同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。

<a id="row-ffc20535fe04c0"></a> `E<>{}`（Basis elements），取值 `1`；String representation `1`。 [固定手册第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0z_tma_tensors.md#L143)

<a id="row-478a13f99eff90"></a> `E<0>{}`（Basis elements），取值 `(1,0,...)`；String representation `1@0`。 [固定手册第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0z_tma_tensors.md#L144)

<a id="row-8dc191f98743bf"></a> `E<1>{}`（Basis elements），取值 `(0,1,0,...)`；String representation `1@1`。 [固定手册第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0z_tma_tensors.md#L145)

<a id="row-de023a0494a8e9"></a> `E<0,0>{}`（Basis elements），取值 `((1,0,...),0,...)`；String representation `1@0@0`。 [固定手册第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0z_tma_tensors.md#L146)

<a id="row-7fea0b4385599a"></a> `E<0,1>{}`（Basis elements），取值 `((0,1,0,...),0,...)`；String representation `1@1@0`。 [固定手册第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0z_tma_tensors.md#L147)

<a id="row-7d671a61e7af4e"></a> `E<1,0>{}`（Basis elements），取值 `(0,(1,0,...),0,...)`；String representation `1@0@1`。 [固定手册第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0z_tma_tensors.md#L148)

<a id="row-2156a65adae0ec"></a> `E<1,1>{}`（Basis elements），取值 `(0,(0,1,0,...),0,...)`；String representation `1@1@1`。 [固定手册第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0z_tma_tensors.md#L149)

<a id="row-4bc9f428a489f5"></a> `E<>{}`（Basis elements），取值 `1`；String representation `1`。 [固定手册第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0z_tma_tensors.md#L143)

<a id="row-dab245ab5655d2"></a> `E<0>{}`（Basis elements），取值 `(1,0,...)`；String representation `1@0`。 [固定手册第 144 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0z_tma_tensors.md#L144)

<a id="row-7d01be24edc528"></a> `E<1>{}`（Basis elements），取值 `(0,1,0,...)`；String representation `1@1`。 [固定手册第 145 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0z_tma_tensors.md#L145)

<a id="row-786b80b7e9c592"></a> `E<0,1>{}`（Basis elements），取值 `((0,1,0,...),0,...)`；String representation `1@1@0`。 [固定手册第 146 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0z_tma_tensors.md#L146)

<a id="row-5c977aac0746df"></a> `E<1,0>{}`（Basis elements），取值 `(0,(1,0,...),0,...)`；String representation `1@0@1`。 [固定手册第 147 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0z_tma_tensors.md#L147)

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
