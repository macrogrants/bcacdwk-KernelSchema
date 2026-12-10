# 归档 Doxygen 中的历史类型与约束（2）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-38dcd96810a71e"></a> `__half2float`。显式转换把元素送入目标表示；缩窄舍入影响参考值和比较 dtype。 [half_8h_source.html，l00250](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/half_8h_source.html#l00250)

<a id="source-a67fb1b942884b"></a> `cudaMemsetAsync`。按字节填充目标区域，核初始化范围及 stream 顺序。 [include_2cutlass_2gemm_2device_2gemm_8h_source.html，l00387](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm_8h_source.html#l00387)

<a id="source-246fc09c72ceb3"></a> `cudaFuncSetAttribute`。功能属性挂在具体 kernel 符号上；对动态共享内存或资源限额须核 attribute 枚举。 [include_2cutlass_2gemm_2device_2gemm_8h_source.html，l00446](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm_8h_source.html#l00446)

<a id="source-f76a66502e2afe"></a> `cudaGetLastError`。launch 返回与随后异步执行错误需分开检查；取错状态和格式化错误文字也是两种调用。 [include_2cutlass_2gemm_2device_2gemm_8h_source.html，l00465](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm_8h_source.html#l00465)

<a id="source-7bb4ae65c5cf8a"></a> `LayoutC = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [include_2cutlass_2gemm_2device_2gemm_8h_source.html，l00548](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm_8h_source.html#l00548)

<a id="source-071d49a9ea7255"></a> `cudaMemsetAsync`。按字节填充目标区域，核初始化范围及 stream 顺序。 [include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html，l00361](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html#l00361)

<a id="source-e4614a1d28d9a6"></a> `cudaFuncSetAttribute`。功能属性挂在具体 kernel 符号上；对动态共享内存或资源限额须核 attribute 枚举。 [include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html，l00420](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html#l00420)

<a id="source-7bfddb627e3727"></a> `cudaGetLastError`。launch 返回与随后异步执行错误需分开检查；取错状态和格式化错误文字也是两种调用。 [include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html，l00439](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html#l00439)

<a id="source-ec75fa308c39b3"></a> `LayoutC = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html，l00533](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html#l00533)

<a id="source-5a6de1e147461c"></a> `cudaGetErrorString`。launch 返回与随后异步执行错误需分开检查；取错状态和格式化错误文字也是两种调用。 [include_2cutlass_2util_2debug_8h_source.html，l00085](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2util_2debug_8h_source.html#l00085)

<a id="source-4b153ed41838f7"></a> `ElementCompute = float`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [linear__combination__clamp_8h_source.html，l00203](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/linear__combination__clamp_8h_source.html#l00203)

<a id="source-a6509cd700c4b6"></a> `ElementCompute = float`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [linear__combination__relu_8h_source.html，l00201](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/linear__combination__relu_8h_source.html#l00201)

<a id="source-350111a459fcf7"></a> `__syncthreads`。参与 CTA 的线程在此会合并建立块内可见性；分支必须满足一致参与。 [mma__pipelined_8h_source.html，l00205](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__pipelined_8h_source.html#l00205)

<a id="source-514538c2ded4a7"></a> `Layout = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__simt__tile__iterator_8h_source.html，l00102](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00102)

<a id="source-bc4d2731784514"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__simt__tile__iterator_8h_source.html，l00305](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00305)

<a id="source-b7ab1ea70e3da0"></a> `__syncthreads`。参与 CTA 的线程在此会合并建立块内可见性；分支必须满足一致参与。 [mma__singlestage_8h_source.html，l00207](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__singlestage_8h_source.html#l00207)

<a id="source-34a1e14c11b002"></a> `Shape = gemm::GemmShape<8, 8, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00072](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00072)

<a id="source-fe18c8d39fab1c"></a> `ElementA = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00074](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00074)

<a id="source-333190104b3126"></a> `LayoutA = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00075](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00075)

<a id="source-cc80bc59edc064"></a> `ElementB = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00078](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00078)

<a id="source-f261d40a929c9b"></a> `LayoutB = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00079](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00079)

<a id="source-f245170f2ca2df"></a> `ElementC = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00082](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00082)

<a id="source-cc713f09964ded"></a> `LayoutC = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00083](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00083)

<a id="source-32e1b3dd8f2822"></a> `LayoutB = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00134](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00134)

<a id="source-5fb433118cf273"></a> `LayoutA = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00185](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00185)

<a id="source-f12ab7ba68575d"></a> `ElementC = float`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00308](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00308)

<a id="source-f212a8678e3483"></a> `Shape = gemm::GemmShape<16, 16, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm70_8h_source.html，l00617](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm70_8h_source.html#l00617)

<a id="source-a2de97fb32b608"></a> `Shape = gemm::GemmShape<16, 8, 8>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00081](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00081)

<a id="source-934b1925c0fb54"></a> `ElementA = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00083](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00083)

<a id="source-5ae52817695826"></a> `LayoutA = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00084](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00084)

<a id="source-a841cc5b5d36ce"></a> `ElementB = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00087](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00087)

<a id="source-6b7cb6828839b2"></a> `LayoutB = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00088](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00088)

<a id="source-fb65a445a2560e"></a> `ElementC = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00091](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00091)

<a id="source-406b5304da444c"></a> `LayoutC = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00092](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00092)

<a id="source-399008252ecb89"></a> `ElementC = float`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00152](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00152)

<a id="source-63644f9c800e13"></a> `Shape = gemm::GemmShape<8, 8, 16>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00203](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00203)

<a id="source-b60711eaa48bc9"></a> `ElementA = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00205](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00205)

<a id="source-f078e179ab5db6"></a> `ElementB = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00209](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00209)

<a id="source-0422db5bdddaa3"></a> `ElementA = uint8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00261](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00261)

<a id="source-9f8cdb16ce656e"></a> `ElementB = uint8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00321](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00321)

<a id="source-492bfd8c7800d5"></a> `Shape = gemm::GemmShape<8,8,16>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00434](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00434)

<a id="source-312f3843c58512"></a> `Shape = gemm::GemmShape<8,8,32>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l00664](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l00664)

<a id="source-65ac0452a146e5"></a> `Shape = gemm::GemmShape<8,8,128>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__sm75_8h_source.html，l01124](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__sm75_8h_source.html#l01124)

<a id="source-87bf14deb1b746"></a> `InterleavedTileShape = GemmShape<32, 32, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__tensor__op__sm70_8h_source.html，l00110](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__sm70_8h_source.html#l00110)

<a id="source-72029419e15a38"></a> `Layout = cutlass::layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__tensor__op__tile__iterator_8h_source.html，l01830](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l01830)

<a id="source-12bc289dbfce58"></a> `Layout = cutlass::layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [mma__tensor__op__tile__iterator_8h_source.html，l02128](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l02128)

<a id="source-1428b3bc287823"></a> `Layout = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [predicated__tile__access__iterator_8h_source.html，l00520](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00520)

<a id="source-991304a68e1c76"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [predicated__tile__access__iterator_8h_source.html，l00696](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator_8h_source.html#l00696)

<a id="source-8ae9a7d62c8b57"></a> `Layout = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [predicated__tile__access__iterator__2dthreadtile_8h_source.html，l00503](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator__2dthreadtile_8h_source.html#l00503)

<a id="source-8bef7786333bda"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [predicated__tile__access__iterator__2dthreadtile_8h_source.html，l00677](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__access__iterator__2dthreadtile_8h_source.html#l00677)

<a id="source-e41be6a3a7acb4"></a> `Layout = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [predicated__tile__iterator__2dthreadtile_8h_source.html，l00399](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__iterator__2dthreadtile_8h_source.html#l00399)

<a id="source-ba65266b4ab6fc"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [predicated__tile__iterator__2dthreadtile_8h_source.html，l00593](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/predicated__tile__iterator__2dthreadtile_8h_source.html#l00593)

<a id="source-78a53780130e96"></a> `Layout = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [regular__tile__access__iterator__pitch__linear_8h_source.html，l00217](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__pitch__linear_8h_source.html#l00217)

<a id="source-15afec6f2b2734"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [regular__tile__access__iterator__pitch__linear_8h_source.html，l00314](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__access__iterator__pitch__linear_8h_source.html#l00314)

<a id="source-d3c41a57d93528"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [regular__tile__iterator__pitch__linear_8h_source.html，l00252](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__pitch__linear_8h_source.html#l00252)

<a id="source-dfd76daa2023a0"></a> `Layout = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [regular__tile__iterator__pitch__linear_8h_source.html，l00374](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/regular__tile__iterator__pitch__linear_8h_source.html#l00374)

<a id="source-f4b78b4a7a5df2"></a> `__syncwarp`。同步由 mask 指定的 warp lanes；收窄 mask 时须复查各参与 lane。 [semaphore_8h_source.html，l00088](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/semaphore_8h_source.html#l00088)

<a id="source-42cd57d02fdf67"></a> `__syncthreads`。参与 CTA 的线程在此会合并建立块内可见性；分支必须满足一致参与。 [semaphore_8h_source.html，l00093](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/semaphore_8h_source.html#l00093)

<a id="source-55ab5e97f44a2f"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [shared__load__iterator_8h_source.html，l00068](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/shared__load__iterator_8h_source.html#l00068)

<a id="source-dedf3434f3a780"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [tile__iterator__simt_8h_source.html，l00072](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tile__iterator__simt_8h_source.html#l00072)

<a id="source-4cdff85c0d789a"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [tile__iterator__tensor__op_8h_source.html，l00068](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tile__iterator__tensor__op_8h_source.html#l00068)

<a id="source-85a70414c2f7d4"></a> `InterleavedTileShape = gemm::GemmShape<32, 32, 4>`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [tile__iterator__volta__tensor__op_8h_source.html，l00064](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tile__iterator__volta__tensor__op_8h_source.html#l00064)

<a id="source-0f8a7ed0d0e649"></a> `Element = half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [tile__iterator__volta__tensor__op_8h_source.html，l00065](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tile__iterator__volta__tensor__op_8h_source.html#l00065)

<a id="source-3108ce0e0d29e2"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [tile__iterator__volta__tensor__op_8h_source.html，l00066](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tile__iterator__volta__tensor__op_8h_source.html#l00066)

<a id="source-fe22feb5aabd11"></a> `Element = float`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [tile__iterator__volta__tensor__op_8h_source.html，l00248](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tile__iterator__volta__tensor__op_8h_source.html#l00248)

<a id="source-9a53ae91ddd154"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [tile__iterator__wmma__tensor__op_8h_source.html，l00072](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tile__iterator__wmma__tensor__op_8h_source.html#l00072)

<a id="source-89b4f4e1db700e"></a> `cudaGetErrorString`。launch 返回与随后异步执行错误需分开检查；取错状态和格式化错误文字也是两种调用。 [tools_2util_2include_2cutlass_2util_2debug_8h_source.html，l00084](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/tools_2util_2include_2cutlass_2util_2debug_8h_source.html#l00084)

<a id="source-e0b5815c148027"></a> `Layout = layout::ColumnMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [transform_2threadblock_2predicated__tile__iterator_8h_source.html，l00382](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transform_2threadblock_2predicated__tile__iterator_8h_source.html#l00382)

<a id="source-db48780b9f22de"></a> `Layout = layout::RowMajor`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [transform_2threadblock_2predicated__tile__iterator_8h_source.html，l00575](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transform_2threadblock_2predicated__tile__iterator_8h_source.html#l00575)

<a id="source-3583e1d24999ae"></a> `Element = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [transpose_8h_source.html，l00047](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/transpose_8h_source.html#l00047)

<a id="source-c3dbc09ac5c98a"></a> `ElementA = cutlass::half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [wmma__sm70_8h_source.html，l00064](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm70_8h_source.html#l00064)

<a id="source-1ec3effad75ca4"></a> `ElementB = cutlass::half_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [wmma__sm70_8h_source.html，l00066](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm70_8h_source.html#l00066)

<a id="source-e716f0e1517ed6"></a> `ElementA = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [wmma__sm72_8h_source.html，l00061](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00061)

<a id="source-485a6f8834dc74"></a> `ElementB = int8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [wmma__sm72_8h_source.html，l00063](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00063)

<a id="source-4369956ecde6ad"></a> `ElementC = int32_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [wmma__sm72_8h_source.html，l00065](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00065)

<a id="source-c71b81b68ad4aa"></a> `ElementA = uint8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [wmma__sm72_8h_source.html，l00141](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00141)

<a id="source-b43774c69e96ba"></a> `ElementB = uint8_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [wmma__sm72_8h_source.html，l00143](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00143)

<a id="source-bb17db213f6f17"></a> `ElementC = int32_t`。此声明在本模板或测试绑定具体类型、tile 或常数；源码实例化条件限定该值。 [wmma__sm75_8h_source.html，l00065](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm75_8h_source.html#l00065)

[返回归档 Doxygen 中的历史类型与约束（2）专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
