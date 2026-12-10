# CUTLASS · 0x_gemm_tutorial 的版本化配置

同名参数存在于多版手册。下面每项按该版的表头、配置、布局、数据类型或层级解释。相对 Hopper 的倍率限于作者原定义，不作为某个 B300 kernel 的实测速率。

<a id="row-cbebfb6a282444"></a> `NT`（Aside: M-major, N-major, K-major），A Layout `(M,K):(1,ldA)`；A Majorness `M-major`；B Layout `(N,K):(1,ldB)`；B Majorness `N-major`。 [固定手册第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0x_gemm_tutorial.md#L109)

<a id="row-6de553cdd7fdee"></a> `TN`（Aside: M-major, N-major, K-major），A Layout `(M,K):(ldA,1)`；A Majorness `K-major`；B Layout `(N,K):(ldB,1)`；B Majorness `K-major`。 [固定手册第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0x_gemm_tutorial.md#L110)

<a id="row-8e2a1963b94e6d"></a> `NN`（Aside: M-major, N-major, K-major），A Layout `(M,K):(1,ldA)`；A Majorness `M-major`；B Layout `(N,K):(ldB,1)`；B Majorness `K-major`。 [固定手册第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0x_gemm_tutorial.md#L111)

<a id="row-eccb3fe7f70052"></a> `TT`（Aside: M-major, N-major, K-major），A Layout `(M,K):(ldA,1)`；A Majorness `K-major`；B Layout `(N,K):(1,ldB)`；B Majorness `N-major`。 [固定手册第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0x_gemm_tutorial.md#L112)

[返回CUTLASS 专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
