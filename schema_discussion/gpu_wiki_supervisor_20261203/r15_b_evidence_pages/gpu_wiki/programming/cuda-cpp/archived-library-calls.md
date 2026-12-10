# 归档 CUTLASS 生成头 · CUDA 调用与发射几何

固定仓中 Doxygen 的内嵌源片段自带行号。以下结论取自这个旧版页面；当前同名头或新版本的二进制需独立核对。

<a id="old-2384e8fa6cd15"></a> `BatchedReduction / if !defined(__CUDACC_RTC__)`。被发射的函数为 `batched_reduction_kernel`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block, 0, stream`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [batched__reduction_8h_source.html l00163](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction_8h_source.html#l00163)

<a id="old-14f740dd7b6e8"></a> `Arguments`。`cudaFuncSetAttribute`：为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device_2gemm__batched_8h_source.html l00418](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__batched_8h_source.html#l00418)

<a id="old-f103bab3a94a9"></a> `Arguments`。`cudaFuncSetAttribute`：为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device_2gemm__batched_8h_source.html l00426](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__batched_8h_source.html#l00426)

<a id="old-3058a9f938c10"></a> `Arguments`。被发射的函数为 `cutlass::Kernel`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block, smem_size, stream`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [device_2gemm__batched_8h_source.html l00435](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__batched_8h_source.html#l00435)

<a id="old-d8dc6f89dd372"></a> `Arguments`。`cudaFuncSetAttribute`：为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device_2gemm__splitk__parallel_8h_source.html l00345](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__splitk__parallel_8h_source.html#l00345)

<a id="old-b40124f794d85"></a> `Arguments`。`cudaFuncSetAttribute`：为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device_2gemm__splitk__parallel_8h_source.html l00354](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__splitk__parallel_8h_source.html#l00354)

<a id="old-e8643262f037b"></a> `Arguments`。被发射的函数为 `Kernel`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block, smem_size, stream`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [device_2gemm__splitk__parallel_8h_source.html l00363](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__splitk__parallel_8h_source.html#l00363)

<a id="old-74df81d365363"></a> `Arguments`。被发射的函数为 `Kernel`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block, 0, stream`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [device_2gemm__splitk__parallel_8h_source.html l00378](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2gemm__splitk__parallel_8h_source.html#l00378)

<a id="old-2395e951a38b6"></a> ``。`cudaMemcpy`：API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device_2tensor__compare_8h_source.html l00110](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00110)

<a id="old-10bd51338bfea"></a> ``。被发射的函数为 `kernel::BlockCompareEqual`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [device_2tensor__compare_8h_source.html l00139](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00139)

<a id="old-1249695c21962"></a> ``。`cudaMemcpy`：API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device_2tensor__compare_8h_source.html l00141](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00141)

<a id="old-c1213f7d57f02"></a> ``。`cudaMemcpy`：API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device_2tensor__compare_8h_source.html l00177](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00177)

<a id="old-f69eaaaecc3b8"></a> ``。被发射的函数为 `kernel::BlockCompareRelativelyEqual`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [device_2tensor__compare_8h_source.html l00206](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00206)

<a id="old-60d54c902db88"></a> ``。`cudaMemcpy`：API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device_2tensor__compare_8h_source.html l00215](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__compare_8h_source.html#l00215)

<a id="old-084fc7912d01e"></a> `TensorForEach`。被发射的函数为 `kernel::TensorForEach`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [device_2tensor__foreach_8h_source.html l00064](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__foreach_8h_source.html#l00064)

<a id="old-b5096e3d070ad"></a> `TensorDiagonalForEach`。被发射的函数为 `kernel::TensorDiagonalForEach`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [device_2tensor__foreach_8h_source.html l00084](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__foreach_8h_source.html#l00084)

<a id="old-47e64f5fe6ebe"></a> `BlockForEach`。被发射的函数为 `kernel::BlockForEach`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [device_2tensor__foreach_8h_source.html l00122](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device_2tensor__foreach_8h_source.html#l00122)

<a id="old-bc393e4ee189e"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00061](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00061)

<a id="old-2352a86f30a09"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00073](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00073)

<a id="old-7c0266ce6d66f"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00086](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00086)

<a id="old-7d82c4c7cf396"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00105](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00105)

<a id="old-375b5f02e5b21"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00111](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00111)

<a id="old-8cd27091ac471"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00134](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00134)

<a id="old-eb3014aada329"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00142](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00142)

<a id="old-45872a4a11341"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00153](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00153)

<a id="old-15cff0d6f70aa"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00158](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00158)

<a id="old-c846503549eb6"></a> ``。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [device__dump_8h_source.html l00176](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/device__dump_8h_source.html#l00176)

<a id="old-12348e8b560e1"></a> `Epilogue`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [epilogue_8h_source.html l00209](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_8h_source.html#l00209)

<a id="old-168c4b4f7a603"></a> `Epilogue`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [epilogue_8h_source.html l00218](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue_8h_source.html#l00218)

<a id="old-859021b1135c0"></a> `SharedStorage`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [epilogue__base_8h_source.html l00163](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/epilogue__base_8h_source.html#l00163)

<a id="old-70ee0d5804422"></a> `Arguments`。`cudaMemsetAsync`：把逐字节填充排入给定流，跨流使用时需显式依赖。旧行中可辨的调用形态只属于这份头的内嵌版本。 [include_2cutlass_2gemm_2device_2gemm_8h_source.html l00387](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm_8h_source.html#l00387)

<a id="old-ac257d3049e1e"></a> `Arguments`。`cudaFuncSetAttribute`：为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。旧行中可辨的调用形态只属于这份头的内嵌版本。 [include_2cutlass_2gemm_2device_2gemm_8h_source.html l00446](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm_8h_source.html#l00446)

<a id="old-669ce14785287"></a> `Arguments`。`cudaFuncSetAttribute`：为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。旧行中可辨的调用形态只属于这份头的内嵌版本。 [include_2cutlass_2gemm_2device_2gemm_8h_source.html l00454](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm_8h_source.html#l00454)

<a id="old-0e216a4999184"></a> `Arguments`。被发射的函数为 `cutlass::Kernel`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block, smem_size, stream`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [include_2cutlass_2gemm_2device_2gemm_8h_source.html l00463](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm_8h_source.html#l00463)

<a id="old-a72d05bdc44f1"></a> `Arguments`。`cudaMemsetAsync`：把逐字节填充排入给定流，跨流使用时需显式依赖。旧行中可辨的调用形态只属于这份头的内嵌版本。 [include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html l00361](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html#l00361)

<a id="old-6524c803d175b"></a> `Arguments`。`cudaFuncSetAttribute`：为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。旧行中可辨的调用形态只属于这份头的内嵌版本。 [include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html l00420](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html#l00420)

<a id="old-106f2e65a2ef7"></a> `Arguments`。`cudaFuncSetAttribute`：为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。旧行中可辨的调用形态只属于这份头的内嵌版本。 [include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html l00428](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html#l00428)

<a id="old-2a41335c9f2ee"></a> `Arguments`。被发射的函数为 `cutlass::Kernel`，其 grid、block 及显式动态 shared/stream 依次为 `grid, block, smem_size, stream`。省略项沿用该版 CUDA 启动默认，整核执行仍需对应目标的记录。 [include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html l00437](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/include_2cutlass_2gemm_2device_2gemm__complex_8h_source.html#l00437)

<a id="old-3f5f60c2f8c57"></a> `MmaPipelined`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [mma__pipelined_8h_source.html l00205](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__pipelined_8h_source.html#l00205)

<a id="old-bd9cb0f2c7998"></a> `MmaPipelined`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [mma__pipelined_8h_source.html l00257](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__pipelined_8h_source.html#l00257)

<a id="old-024ac2bb9ab30"></a> `MmaSingleStage`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [mma__singlestage_8h_source.html l00207](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__singlestage_8h_source.html#l00207)

<a id="old-52f93fe21c3e9"></a> `MmaSingleStage`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [mma__singlestage_8h_source.html l00235](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__singlestage_8h_source.html#l00235)

<a id="old-258f1e2b48835"></a> `Semaphore`。`__syncwarp`：等待 mask 指定 lane 并为参与线程建立内存序。省略 mask 时用该 API 的默认整 warp 掩码。旧行中可辨的调用形态只属于这份头的内嵌版本。 [semaphore_8h_source.html l00088](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/semaphore_8h_source.html#l00088)

<a id="old-34c6cecc23637"></a> `Semaphore`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [semaphore_8h_source.html l00093](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/semaphore_8h_source.html#l00093)

<a id="old-bfc9d3b91f984"></a> `Semaphore`。`__syncthreads`：CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。旧行中可辨的调用形态只属于这份头的内嵌版本。 [semaphore_8h_source.html l00099](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/semaphore_8h_source.html#l00099)

[返回归档 CUTLASS 生成头 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
