# PORTABLE · 内核配置如何取值（102）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-84b6bff56f63f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_fence_barrier_init` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L153)

<a id="rule-47162ee76df25"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive_and_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L215)

<a id="rule-76ba4386ae5f8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive_and_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L111)

<a id="rule-b507dda1d5bec"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive_and_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L111)

<a id="rule-aed73b187ecab"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive_and_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L111)

<a id="rule-732647e5e2715"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive_and_wait` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L111)

<a id="rule-6f42a77654f54"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L219)

<a id="rule-954cd24df6fec"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L115)

<a id="rule-d128e25e0c7fd"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L115)

<a id="rule-bd06dfcd47a0a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L115)

<a id="rule-104ba807e1c2f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。屏障 `synclog_length_named_barrier_arrive` 取 `synclog_length_prefix + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L115)

<a id="rule-ac01e52df21b8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_fence` 取 `20`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L286)

<a id="rule-176eee532cda5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_fence` 取 `20`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L168)

<a id="rule-f76efbabfa43a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_fence` 取 `20`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L168)

<a id="rule-44975f16bb8c1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_fence` 取 `20`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L178)

<a id="rule-3dc13c44adfe1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_fence` 取 `20`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L172)

<a id="rule-8214c2a0a802d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_nan` 取 `21`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L290)

<a id="rule-f395e95421934"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_nan` 取 `21`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L172)

<a id="rule-9b7b594c0d143"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_nan` 取 `21`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L172)

<a id="rule-89e6969074c21"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_nan` 取 `21`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L182)

<a id="rule-0c52115ad22f4"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_nan` 取 `21`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L176)

<a id="rule-201565a5df11b"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait_all` 取 `19`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L282)

<a id="rule-c0b7f604591cc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait_all` 取 `19`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L164)

<a id="rule-3151ef4ff0b3c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait_all` 取 `19`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L164)

<a id="rule-107fd262aae6e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait_all` 取 `19`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L174)

<a id="rule-4997560ca83ac"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait_all` 取 `19`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L168)

<a id="rule-f7eee33d5e47e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait` 取 `18`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L278)

<a id="rule-14e4fc65bcbec"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait` 取 `18`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L160)

<a id="rule-c48dcabcf5e70"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait` 取 `18`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L160)

<a id="rule-b864dcdfd8e5d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait` 取 `18`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L170)

<a id="rule-bdc07912f2577"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_wait` 取 `18`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L164)

<a id="rule-c706e03d00213"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_zfill` 取 `22`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L294)

<a id="rule-c239c291f8681"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_zfill` 取 `22`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L176)

<a id="rule-5670db06909d9"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_zfill` 取 `22`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L176)

<a id="rule-dfa3c2e383b44"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_zfill` 取 `22`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L186)

<a id="rule-b4f039e89b423"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async_zfill` 取 `22`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L180)

<a id="rule-21124df8f6312"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async` 取 `23`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L298)

<a id="rule-52a7da77803d7"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async` 取 `23`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L180)

<a id="rule-0b5dca75145ef"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async` 取 `23`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L180)

<a id="rule-a77616e35a684"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async` 取 `23`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L190)

<a id="rule-6dc7bacb7d23f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_cp_async` 取 `23`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L184)

<a id="rule-2bd219d21c78f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_none` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L202)

<a id="rule-e188d36973178"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_none` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L98)

<a id="rule-c0fef8598ad0d"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_none` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L98)

<a id="rule-a1f75053cbe4f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_none` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L98)

<a id="rule-5b4593fe45242"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_none` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L98)

<a id="rule-e40f85d7114c1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_load` 取 `24`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L302)

<a id="rule-62d390284ec0a"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_load` 取 `24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L184)

<a id="rule-21e2eadcb031f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_load` 取 `24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L184)

<a id="rule-35e0b73e5e221"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_load` 取 `24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L194)

<a id="rule-89ad8c6f9c0a5"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_load` 取 `24`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L188)

<a id="rule-e53ec8ad57e3e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_arrive` 取 `26`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L310)

<a id="rule-e0c9399e0fefc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_arrive` 取 `26`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L192)

<a id="rule-da634b865aaab"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_arrive` 取 `26`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L192)

<a id="rule-246fff5bb73ba"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_arrive` 取 `26`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L202)

<a id="rule-a30f9d594eb5c"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_arrive` 取 `26`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L196)

<a id="rule-62304e2cf6ed0"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_wait` 取 `27`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L314)

<a id="rule-d17cb8b20cff1"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_wait` 取 `27`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L196)

<a id="rule-618a3004ffac6"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_wait` 取 `27`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L196)

<a id="rule-7f630ff9840fc"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_wait` 取 `27`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L206)

<a id="rule-bc1c07733ce41"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store_wait` 取 `27`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L200)

<a id="rule-dba45bad8b52e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store` 取 `25`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L306)

<a id="rule-07b1a90d22cc3"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store` 取 `25`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L188)

<a id="rule-920a624f7091f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store` 取 `25`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L188)

<a id="rule-7f5427795c096"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store` 取 `25`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L198)

<a id="rule-43e8d9aaa0f1e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。注意力头配置 `synclog_header_tma_store` 取 `25`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L192)

<a id="rule-5634a54764a33"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_enable_syncthreads` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L205)

<a id="rule-09c1274131549"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_enable_syncthreads` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L101)

<a id="rule-0a71539fc559f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_enable_syncthreads` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L101)

<a id="rule-8bdb8d5dfe602"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_enable_syncthreads` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L101)

<a id="rule-32870b25fe78e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_enable_syncthreads` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L101)

<a id="rule-e311d18d60cc8"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_header_syncthreads` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L206)

<a id="rule-e3e1f362e92d9"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_header_syncthreads` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L102)

<a id="rule-bc1bf7e091d49"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_header_syncthreads` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L102)

<a id="rule-bbd3dcf74a59f"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_header_syncthreads` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L102)

<a id="rule-f78e1d4ac6c38"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_header_syncthreads` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L102)

<a id="rule-a40746e327754"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_length_syncthreads` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/nvrtc_cutlass.cuh#L207)

<a id="rule-f2dc665cc52e0"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_length_syncthreads` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/synclog.hpp#L103)

<a id="rule-01da91e15a0f9"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_length_syncthreads` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/synclog.hpp#L103)

<a id="rule-b5f97aa8beb6e"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_length_syncthreads` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/synclog.hpp#L103)

<a id="rule-d4c9822e14aff"></a> `arch`。分支 `编译分支 defined(CUTLASS_ENABLE_SYNCLOG)`。线程数 `synclog_length_syncthreads` 取 `synclog_length_prefix + 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/synclog.hpp#L103)

<a id="rule-ebde1dc7b2665"></a> `arch_info`。分支 `编译分支 __CUDA_ARCH__`。MMA 组织 `mMajor` 取 `__CUDA_ARCH__ / 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/arch_condition.h#L35)

<a id="rule-fca8ba550bbcc"></a> `arch_info`。分支 `编译分支 __CUDA_ARCH__，前项的 else 分支`。MMA 组织 `mMajor` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/arch_condition.h#L45)

<a id="rule-a30370b440ef3"></a> `arrive_and_wait`。线程布局 `threadcount` 取 `N`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/latch.pass.cpp#L36)

<a id="rule-49b10e93bad46"></a> `async_horiz`。warp 配置 `ROWS_PER_WARP` 取 `warpSize / LANES_PER_ROW`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L52)

<a id="rule-aa9c0843a8704"></a> `atomic_ref`。分支 `编译分支 _CUDA___ATOMIC_ATOMIC_H`。对齐要求 `required_alignment` 取 `sizeof(_Tp)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__atomic/atomic.h#L84)

<a id="rule-8fc96e6732413"></a> `attention_decode_fp8_test_func`。块配置 `cu_blocks` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L362)

<a id="rule-380b2ace5393d"></a> `attention_decode_fp8_test_func`。块配置 `cu_blocks` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L189)

<a id="rule-2cf2e3db3165d"></a> `attention_decode_fp8_test_func`。块配置 `nblocks` 取 `(num_seq_kvcache + num_seq_q + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L338)

<a id="rule-1c80f1a9697b1"></a> `attention_decode_fp8_test_func`。块配置 `nblocks` 取 `(num_seq_kvcache + num_seq_q + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L164)

<a id="rule-f1271e5fe91b8"></a> `attention_decode_fp8_test_func`。缩放项 `kvcache_scale_rows` 取 `block_size * 4 // num_dim_qk`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L340)

<a id="rule-79dca5fb96a4e"></a> `attention_decode_fp8_test_func`。缩放项 `q_scale` 取 `q.float().abs().max(-1)[0] / 10`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L286)

<a id="rule-619323eeb1d4e"></a> `attention_decode_fp8_test_func`。缩放项 `q_scale` 取 `q.float().abs().max(-1)[0] / 10`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L107)

<a id="rule-f75a9134f3b81"></a> `attention_pytorch`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_alibi.py#L90)

<a id="rule-006bc5ba11ffd"></a> `attention_pytorch`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_causal.py#L32)

<a id="rule-ad1ad65e54cad"></a> `attention_pytorch`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/benchmark_flash_attention.py#L48)

<a id="rule-956724fea0cb3"></a> `barrier_arrive`。线程布局 `threadcount` 取 `N`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier.pass.cpp#L68)

<a id="rule-5804979b6e23c"></a> `basic_test_cluster`。线程数 `threadsPerBlock` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L510)

<a id="rule-07a5f33704370"></a> `basic_test_mixed`。块配置 `block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L121)

<a id="rule-4b6022bb0d1a4"></a> `basic_test_multi_dim`。块配置 `block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L75)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
