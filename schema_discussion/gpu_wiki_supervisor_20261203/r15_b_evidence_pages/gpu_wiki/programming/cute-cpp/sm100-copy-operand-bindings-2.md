# SM100 copy · 操作数、布局与 tile 的绑定（2）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-38a6325718f17e14"></a> `SM100_TMEM_LOAD_32dp32b32x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3689 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3689-L3690)

<a id="binding-f2933c9cd69fd096"></a> `SM100_TMEM_LOAD_32dp32b4x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3476 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3476-L3477)

<a id="binding-b63838bd695569a9"></a> `SM100_TMEM_LOAD_32dp32b4x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3500 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3500-L3501)

<a id="binding-4b72198809ffc355"></a> `SM100_TMEM_LOAD_32dp32b64x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3734 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3734-L3735)

<a id="binding-4c474d28fadb6161"></a> `SM100_TMEM_LOAD_32dp32b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3803 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3803-L3804)

<a id="binding-4a6f2b98fcf7c051"></a> `SM100_TMEM_LOAD_32dp32b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3524 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3524-L3525)

<a id="binding-a57882ffcbc3bbb2"></a> `SM100_TMEM_LOAD_32dp32b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3551 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L3551-L3552)

<a id="binding-98c31674add2238a"></a> `SM100_TMEM_STORE_16dp128b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4972 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4972-L4973)

<a id="binding-eac3544ae2b099c1"></a> `SM100_TMEM_STORE_16dp128b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5017 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5017-L5018)

<a id="binding-9bbae54029c8902a"></a> `SM100_TMEM_STORE_16dp128b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4756 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4756-L4757)

<a id="binding-f87a284d3bb08cbc"></a> `SM100_TMEM_STORE_16dp128b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4780 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4780-L4781)

<a id="binding-926ee3a9797944f2"></a> `SM100_TMEM_STORE_16dp128b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4804 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4804-L4805)

<a id="binding-8a22d3ec42b3b21a"></a> `SM100_TMEM_STORE_16dp128b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4828 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4828-L4829)

<a id="binding-9b3a295df3bf5843"></a> `SM100_TMEM_STORE_16dp128b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5062 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5062-L5063)

<a id="binding-c9c77ac9f5926dde"></a> `SM100_TMEM_STORE_16dp128b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5131 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5131-L5132)

<a id="binding-c58367168587955a"></a> `SM100_TMEM_STORE_16dp128b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4852 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4852-L4853)

<a id="binding-5e02c37f97df2094"></a> `SM100_TMEM_STORE_16dp128b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4879 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4879-L4880)

<a id="binding-bf4ffb4a9115c6e0"></a> `SM100_TMEM_STORE_16dp128b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5200 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5200-L5201)

<a id="binding-b03d6edeeb110c40"></a> `SM100_TMEM_STORE_16dp128b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5317 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5317-L5318)

<a id="binding-221365d7500cf9d6"></a> `SM100_TMEM_STORE_16dp128b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4906 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4906-L4907)

<a id="binding-6f4f47d651d53579"></a> `SM100_TMEM_STORE_16dp128b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4939 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4939-L4940)

<a id="binding-7bcab71ccd82edce"></a> `SM100_TMEM_STORE_16dp256b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4384 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4384-L4385)

<a id="binding-5196bd6a149197a5"></a> `SM100_TMEM_STORE_16dp256b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4453 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4453-L4454)

<a id="binding-3da016d654eb0c06"></a> `SM100_TMEM_STORE_16dp256b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4126 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4126-L4127)

<a id="binding-1bb1d5fa7a13d5c7"></a> `SM100_TMEM_STORE_16dp256b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4150 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4150-L4151)

<a id="binding-16a71390d4f5e967"></a> `SM100_TMEM_STORE_16dp256b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4174 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4174-L4175)

<a id="binding-3054ff9146cfc312"></a> `SM100_TMEM_STORE_16dp256b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4201 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4201-L4202)

<a id="binding-0a680a9ccedb0a50"></a> `SM100_TMEM_STORE_16dp256b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4522 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4522-L4523)

<a id="binding-a3f29b56ffc03e90"></a> `SM100_TMEM_STORE_16dp256b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4639 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4639-L4640)

<a id="binding-74278ac9e6173d82"></a> `SM100_TMEM_STORE_16dp256b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4228 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4228-L4229)

<a id="binding-f7e7fc6b15b1410e"></a> `SM100_TMEM_STORE_16dp256b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4261 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4261-L4262)

<a id="binding-61bdfa3af3cb3742"></a> `SM100_TMEM_STORE_16dp256b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4294 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4294-L4295)

<a id="binding-233a2ef28078a2a0"></a> `SM100_TMEM_STORE_16dp256b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4339 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L4339-L4340)

<a id="binding-20ba68c9ca23441a"></a> `SM100_TMEM_STORE_16dp32b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6652 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6652-L6653)

<a id="binding-c1a94d67037273e2"></a> `SM100_TMEM_STORE_16dp32b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6769 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6769-L6770)

<a id="binding-e1b7e5b25ea4e22f"></a> `SM100_TMEM_STORE_16dp32b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6358 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6358-L6359)

<a id="binding-9f69b5c66ad0c4f4"></a> `SM100_TMEM_STORE_16dp32b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6391 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6391-L6392)

<a id="binding-ec40643f4469624d"></a> `SM100_TMEM_STORE_16dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6160 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6160-L6161)

<a id="binding-c66d17e40e9d5275"></a> `SM100_TMEM_STORE_16dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6184 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6184-L6185)

<a id="binding-9fb840162e7cc08c"></a> `SM100_TMEM_STORE_16dp32b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6208 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6208-L6209)

<a id="binding-8817ceece67dd7e0"></a> `SM100_TMEM_STORE_16dp32b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6232 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6232-L6233)

<a id="binding-ae85876c5ddff7ca"></a> `SM100_TMEM_STORE_16dp32b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6424 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6424-L6425)

<a id="binding-f325c466a0993329"></a> `SM100_TMEM_STORE_16dp32b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6469 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6469-L6470)

<a id="binding-9965a65771877c67"></a> `SM100_TMEM_STORE_16dp32b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6256 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6256-L6257)

<a id="binding-4b84dd4b1773561c"></a> `SM100_TMEM_STORE_16dp32b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6280 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6280-L6281)

<a id="binding-709b874e8a5926e3"></a> `SM100_TMEM_STORE_16dp32b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6514 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6514-L6515)

<a id="binding-2998a56499d6a077"></a> `SM100_TMEM_STORE_16dp32b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6583 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6583-L6584)

<a id="binding-d62652b2308c75cf"></a> `SM100_TMEM_STORE_16dp32b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6304 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6304-L6305)

<a id="binding-eba22bec2bc2d503"></a> `SM100_TMEM_STORE_16dp32b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6331 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6331-L6332)

<a id="binding-a5b48e0c7aea57d2"></a> `SM100_TMEM_STORE_16dp64b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5926 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5926-L5927)

<a id="binding-d6db48c9aa41e518"></a> `SM100_TMEM_STORE_16dp64b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6043 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6043-L6044)

<a id="binding-0c51da0e73e68184"></a> `SM100_TMEM_STORE_16dp64b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5632 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5632-L5633)

<a id="binding-998035cac1a51547"></a> `SM100_TMEM_STORE_16dp64b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5665 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5665-L5666)

<a id="binding-1e0e730689572881"></a> `SM100_TMEM_STORE_16dp64b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5434 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5434-L5435)

<a id="binding-6ea5be041a309b66"></a> `SM100_TMEM_STORE_16dp64b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5458 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5458-L5459)

<a id="binding-976584ef87d0fe89"></a> `SM100_TMEM_STORE_16dp64b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5482 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5482-L5483)

<a id="binding-741f6593192b5fb8"></a> `SM100_TMEM_STORE_16dp64b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5506 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5506-L5507)

<a id="binding-fd7237ccf8dce146"></a> `SM100_TMEM_STORE_16dp64b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5698 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5698-L5699)

<a id="binding-29666542100f1cfd"></a> `SM100_TMEM_STORE_16dp64b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5743 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5743-L5744)

<a id="binding-2f19a5070ad8daaf"></a> `SM100_TMEM_STORE_16dp64b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5530 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5530-L5531)

<a id="binding-6451e8101cfe784c"></a> `SM100_TMEM_STORE_16dp64b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5554 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5554-L5555)

<a id="binding-221abcb98cad6f0f"></a> `SM100_TMEM_STORE_16dp64b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5788 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5788-L5789)

<a id="binding-64c99bded07e7d85"></a> `SM100_TMEM_STORE_16dp64b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5857 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5857-L5858)

<a id="binding-a2e8c4a8c2fe08c4"></a> `SM100_TMEM_STORE_16dp64b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5578 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5578-L5579)

<a id="binding-8407ec3e94af19f4"></a> `SM100_TMEM_STORE_16dp64b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5605 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L5605-L5606)

<a id="binding-2b45105254cd36d9"></a> `SM100_TMEM_STORE_32dp32b128x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7378 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L7378-L7379)

<a id="binding-f066edd97b89ff7f"></a> `SM100_TMEM_STORE_32dp32b128x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7495 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L7495-L7496)

<a id="binding-b3f6c91bf5a565cd"></a> `SM100_TMEM_STORE_32dp32b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7084 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L7084-L7085)

<a id="binding-ebcd47b75f22a2d2"></a> `SM100_TMEM_STORE_32dp32b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7117 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L7117-L7118)

<a id="binding-e68f3bdd26eb931a"></a> `SM100_TMEM_STORE_32dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6886 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6886-L6887)

<a id="binding-7122ffa07fd23c5f"></a> `SM100_TMEM_STORE_32dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6910 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6910-L6911)

<a id="binding-431bbfaaa169c0fd"></a> `SM100_TMEM_STORE_32dp32b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6934 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6934-L6935)

<a id="binding-d0b82e0eb979a781"></a> `SM100_TMEM_STORE_32dp32b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，6958 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L6958-L6959)

<a id="binding-d1c3554e584c9a27"></a> `SM100_TMEM_STORE_32dp32b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7150 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L7150-L7151)

<a id="binding-ea5f3a0471a5f98e"></a> `SM100_TMEM_STORE_32dp32b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7195 行起](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100.hpp#L7195-L7196)

[返回SM100 copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-175f8a7c1)
