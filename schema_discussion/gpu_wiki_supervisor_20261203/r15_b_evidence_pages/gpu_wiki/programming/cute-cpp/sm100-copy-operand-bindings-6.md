# SM100 copy · 操作数、布局与 tile 的绑定（6）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-b57e1acadcdc318e"></a> `SM100_TMEM_LOAD_16dp256b1x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，644 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L644-L645)

<a id="binding-4ce145af2fceb0ec"></a> `SM100_TMEM_LOAD_16dp256b2x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，668 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L668-L669)

<a id="binding-c97fb8fd183077eb"></a> `SM100_TMEM_LOAD_16dp256b2x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，695 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L695-L696)

<a id="binding-fffc6d49103dd20b"></a> `SM100_TMEM_LOAD_16dp256b32x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1016 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1016-L1017)

<a id="binding-0a1b8a499dd3a19f"></a> `SM100_TMEM_LOAD_16dp256b32x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1133 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1133-L1134)

<a id="binding-72aa4a78d27f943d"></a> `SM100_TMEM_LOAD_16dp256b4x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，722 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L722-L723)

<a id="binding-87de288ae2931bda"></a> `SM100_TMEM_LOAD_16dp256b4x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，755 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L755-L756)

<a id="binding-8f0cca651d689a18"></a> `SM100_TMEM_LOAD_16dp256b8x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，788 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L788-L789)

<a id="binding-1ea2c5283115764c"></a> `SM100_TMEM_LOAD_16dp256b8x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，833 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L833-L834)

<a id="binding-98110604cb57dadf"></a> `SM100_TMEM_LOAD_16dp32b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3146 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3146-L3147)

<a id="binding-9af76bae692ea037"></a> `SM100_TMEM_LOAD_16dp32b128x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3263 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3263-L3264)

<a id="binding-3751b9c12e83a5fb"></a> `SM100_TMEM_LOAD_16dp32b16x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2852 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2852-L2853)

<a id="binding-927adce87de7f7d7"></a> `SM100_TMEM_LOAD_16dp32b16x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2885 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2885-L2886)

<a id="binding-7f0aa545ab3c032a"></a> `SM100_TMEM_LOAD_16dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2654 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2654-L2655)

<a id="binding-50a744c86a3ab3e0"></a> `SM100_TMEM_LOAD_16dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2678 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2678-L2679)

<a id="binding-36a62572d1ec20ed"></a> `SM100_TMEM_LOAD_16dp32b2x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2702 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2702-L2703)

<a id="binding-6165d58bb42d9674"></a> `SM100_TMEM_LOAD_16dp32b2x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2726 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2726-L2727)

<a id="binding-4749cf1ed452320e"></a> `SM100_TMEM_LOAD_16dp32b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2918 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2918-L2919)

<a id="binding-663a695c821f7bb2"></a> `SM100_TMEM_LOAD_16dp32b32x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2963 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2963-L2964)

<a id="binding-9a3c74599d4cd5a2"></a> `SM100_TMEM_LOAD_16dp32b4x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2750 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2750-L2751)

<a id="binding-821e513d7bc483cc"></a> `SM100_TMEM_LOAD_16dp32b4x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2774 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2774-L2775)

<a id="binding-f3a513889beca468"></a> `SM100_TMEM_LOAD_16dp32b64x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3008 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3008-L3009)

<a id="binding-5b37fbc5892ec0e5"></a> `SM100_TMEM_LOAD_16dp32b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3077 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3077-L3078)

<a id="binding-a1da056b663ae0a3"></a> `SM100_TMEM_LOAD_16dp32b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2798 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2798-L2799)

<a id="binding-456f9e91dd24eabf"></a> `SM100_TMEM_LOAD_16dp32b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2825 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2825-L2826)

<a id="binding-6026ceb96eb060d3"></a> `SM100_TMEM_LOAD_16dp64b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2420 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2420-L2421)

<a id="binding-ffdcc3eb5644f866"></a> `SM100_TMEM_LOAD_16dp64b128x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2537 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2537-L2538)

<a id="binding-7a4b4a6c89b83360"></a> `SM100_TMEM_LOAD_16dp64b16x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2126 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2126-L2127)

<a id="binding-5981883b9046c5cd"></a> `SM100_TMEM_LOAD_16dp64b16x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2159 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2159-L2160)

<a id="binding-a3e80ddec609fb8e"></a> `SM100_TMEM_LOAD_16dp64b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1928 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1928-L1929)

<a id="binding-b663681f780fa452"></a> `SM100_TMEM_LOAD_16dp64b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1952 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1952-L1953)

<a id="binding-1ca8d9fda3b49cd8"></a> `SM100_TMEM_LOAD_16dp64b2x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，1976 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L1976-L1977)

<a id="binding-eaf125a9e0fbded0"></a> `SM100_TMEM_LOAD_16dp64b2x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2000 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2000-L2001)

<a id="binding-dd10dc653508d83c"></a> `SM100_TMEM_LOAD_16dp64b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2192 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2192-L2193)

<a id="binding-90bb8246409fbfa0"></a> `SM100_TMEM_LOAD_16dp64b32x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2237 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2237-L2238)

<a id="binding-c3cd9d91c7962728"></a> `SM100_TMEM_LOAD_16dp64b4x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2024 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2024-L2025)

<a id="binding-0730b37967e6e7f9"></a> `SM100_TMEM_LOAD_16dp64b4x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2048 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2048-L2049)

<a id="binding-c2437dab8ebc6721"></a> `SM100_TMEM_LOAD_16dp64b64x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2282 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2282-L2283)

<a id="binding-38cc6fcb53152dc3"></a> `SM100_TMEM_LOAD_16dp64b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2351 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2351-L2352)

<a id="binding-afe6451db2b0eef6"></a> `SM100_TMEM_LOAD_16dp64b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2072 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2072-L2073)

<a id="binding-59ae250bc0e85e83"></a> `SM100_TMEM_LOAD_16dp64b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，2099 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L2099-L2100)

<a id="binding-d08fc83171a8017e"></a> `SM100_TMEM_LOAD_32dp32b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3872 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3872-L3873)

<a id="binding-1226b8057897d447"></a> `SM100_TMEM_LOAD_32dp32b128x_16b`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3989 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3989-L3990)

<a id="binding-02047d0b18a76384"></a> `SM100_TMEM_LOAD_32dp32b16x`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3578 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3578-L3579)

<a id="binding-eb9dcab85574695b"></a> `SM100_TMEM_LOAD_32dp32b16x_16b`。D 结果的寄存器接口采用 16 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3611 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3611-L3612)

<a id="binding-4a131abe6449dcb5"></a> `SM100_TMEM_LOAD_32dp32b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3380 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3380-L3381)

<a id="binding-6cc8cb65eba170b2"></a> `SM100_TMEM_LOAD_32dp32b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3404 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3404-L3405)

<a id="binding-c727d70c7f78552d"></a> `SM100_TMEM_LOAD_32dp32b2x`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3428 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3428-L3429)

<a id="binding-f8a9b9209c2eb053"></a> `SM100_TMEM_LOAD_32dp32b2x_16b`。D 结果的寄存器接口采用 2 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3452 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3452-L3453)

<a id="binding-8158827af9a41889"></a> `SM100_TMEM_LOAD_32dp32b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3644 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3644-L3645)

<a id="binding-e5f5db63b2bc5c9f"></a> `SM100_TMEM_LOAD_32dp32b32x_16b`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3689 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3689-L3690)

<a id="binding-32e9f32c798dfb63"></a> `SM100_TMEM_LOAD_32dp32b4x`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3476 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3476-L3477)

<a id="binding-467179378dc7a200"></a> `SM100_TMEM_LOAD_32dp32b4x_16b`。D 结果的寄存器接口采用 4 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3500 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3500-L3501)

<a id="binding-6434e1dd36009538"></a> `SM100_TMEM_LOAD_32dp32b64x`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3734 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3734-L3735)

<a id="binding-9dd5546ca5e27c5b"></a> `SM100_TMEM_LOAD_32dp32b64x_16b`。D 结果的寄存器接口采用 64 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3803 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3803-L3804)

<a id="binding-ef185b2bfe595313"></a> `SM100_TMEM_LOAD_32dp32b8x`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3524 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3524-L3525)

<a id="binding-eb5d00d3b8683ac8"></a> `SM100_TMEM_LOAD_32dp32b8x_16b`。D 结果的寄存器接口采用 8 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，3551 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L3551-L3552)

<a id="binding-351fd8a1232a4b79"></a> `SM100_TMEM_LOAD_STAT_32dp32b128x`。D 结果的寄存器接口采用 128 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7669 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7669-L7670)

<a id="binding-4087d285895553c4"></a> `SM100_TMEM_LOAD_STAT_32dp32b32x`。D 结果的寄存器接口采用 32 个 `uint32_t`；源端寄存器采用 1 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，7622 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L7622-L7623)

<a id="binding-9062f11ff06bf4d0"></a> `SM100_TMEM_STORE_16dp128b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4972 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4972-L4973)

<a id="binding-637a55ca990b75dc"></a> `SM100_TMEM_STORE_16dp128b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 32 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5017 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5017-L5018)

<a id="binding-b73a0947e173f1ea"></a> `SM100_TMEM_STORE_16dp128b1x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4756 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4756-L4757)

<a id="binding-3830e2929a2a1cd4"></a> `SM100_TMEM_STORE_16dp128b1x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4780 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4780-L4781)

<a id="binding-1e47521b20d2127d"></a> `SM100_TMEM_STORE_16dp128b2x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4804 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4804-L4805)

<a id="binding-a75e4e0467550330"></a> `SM100_TMEM_STORE_16dp128b2x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4828 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4828-L4829)

<a id="binding-a260267d707f4ccd"></a> `SM100_TMEM_STORE_16dp128b32x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5062 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5062-L5063)

<a id="binding-f6220f1880810aca"></a> `SM100_TMEM_STORE_16dp128b32x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5131 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5131-L5132)

<a id="binding-e8c783300a1cf395"></a> `SM100_TMEM_STORE_16dp128b4x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4852 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4852-L4853)

<a id="binding-22c67a2e4e9ac7c3"></a> `SM100_TMEM_STORE_16dp128b4x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 8 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4879 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4879-L4880)

<a id="binding-2f0279a200ce91e1"></a> `SM100_TMEM_STORE_16dp128b64x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5200 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5200-L5201)

<a id="binding-14ca82b6df613db4"></a> `SM100_TMEM_STORE_16dp128b64x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 128 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，5317 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L5317-L5318)

<a id="binding-52d2e5cbd1b0b41b"></a> `SM100_TMEM_STORE_16dp128b8x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4906 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4906-L4907)

<a id="binding-8d96e68a2be8be20"></a> `SM100_TMEM_STORE_16dp128b8x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 16 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4939 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4939-L4940)

<a id="binding-ca0380f72ec3db0a"></a> `SM100_TMEM_STORE_16dp256b16x`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4384 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4384-L4385)

<a id="binding-996528c08d1ed17c"></a> `SM100_TMEM_STORE_16dp256b16x_16b`。D 结果的寄存器接口采用 1 个 `uint32_t`；源端寄存器采用 64 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm100.hpp，4453 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L4453-L4454)

[返回SM100 copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-175f8a7c1)
