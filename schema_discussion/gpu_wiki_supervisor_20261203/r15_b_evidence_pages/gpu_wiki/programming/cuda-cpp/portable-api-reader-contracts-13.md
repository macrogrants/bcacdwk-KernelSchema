# PORTABLE · 读具名调用的输入（13）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-8bf32062a4d502"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [release.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L55)

<a id="read-d0bd643fcf7f47"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, local_memory_selector`。 [timed.pass.cpp 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L64)

<a id="read-dbdd5b04cbfa76"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [release.pass.cpp 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L59)

<a id="read-e40d4f15c59aeb"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_block>, shared_memory_selector`。 [timed.pass.cpp 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L68)

<a id="read-f307cf82a3f84f"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, global_memory_selector`。 [release.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L65)

<a id="read-cbace41d2d695d"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, global_memory_selector`。 [timed.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L74)

<a id="read-e8b0ef3a4f647c"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, local_memory_selector`。 [release.pass.cpp 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L56)

<a id="read-cda922ef2de3eb"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, local_memory_selector`。 [timed.pass.cpp 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L65)

<a id="read-29c8030318316c"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, shared_memory_selector`。 [release.pass.cpp 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L60)

<a id="read-a5884544b467c7"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_device>, shared_memory_selector`。 [timed.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L69)

<a id="read-afa905d3b32256"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, global_memory_selector`。 [release.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L66)

<a id="read-1b607d8cdc917c"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, global_memory_selector`。 [timed.pass.cpp 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L75)

<a id="read-da5a9ffb879a7d"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, local_memory_selector`。 [release.pass.cpp 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L57)

<a id="read-28b1ad2ef3aa04"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, local_memory_selector`。 [timed.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L66)

<a id="read-ff8dd921555264"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, shared_memory_selector`。 [release.pass.cpp 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/release.pass.cpp#L61)

<a id="read-4288b13f8e0803"></a> `cuda::counting_semaphore`。按最大计数及线程范围管理可用许可；acquire 与 release 配对。本调用没有显式数据实参。模板选择 `cuda::thread_scope_system>, shared_memory_selector`。 [timed.pass.cpp 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/thread/thread.semaphore/timed.pass.cpp#L70)

<a id="read-4fd716a32c0cba"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `block_logits.get_device()`。 [entry.cc 第 227 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L227)

<a id="read-d0b9d7289f4dde"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `input.get_device()`。 [entry.cc 第 19 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L19)

<a id="read-c438666effa5a9"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `input.get_device()`。 [entry.cc 第 55 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L55)

<a id="read-506a3cc215dd29"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `input.get_device()`。 [entry.cc 第 105 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L105)

<a id="read-d1215c3c364b38"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `input.get_device()`。 [entry.cc 第 161 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L161)

<a id="read-b836e8ca6beffb"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `input.get_device()`。 [entry.cc 第 23 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/entry.cc#L23)

<a id="read-cb1067ab0774bd"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `kcache.get_device()`。 [entry.cc 第 26 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L26)

<a id="read-229d6dd9dc137d"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `logits.get_device()`。 [entry.cc 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L141)

<a id="read-f84bd299c9fd01"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `logits.get_device()`。 [entry.cc 第 245 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L245)

<a id="read-39ea3c94e6a63d"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `q_fp8.get_device()`。 [entry.cc 第 117 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L117)

<a id="read-dc516a87a9aa58"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `qflat.get_device()`。 [entry.cc 第 158 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/entry.cc#L158)

<a id="read-a547710a6a5f61"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `qkv.get_device()`。 [entry.cc 第 23 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L23)

<a id="read-8662093ef45b38"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `qkv.get_device()`。 [entry.cc 第 104 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L104)

<a id="read-39e639d96213ce"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `x.get_device()`。 [entry.cc 第 23 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L23)

<a id="read-fa9eab1b8eda7a"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `x.get_device()`。 [entry.cc 第 96 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L96)

<a id="read-9485b8cfd2f463"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。实际传入 `x_scale.get_device()`。 [entry.cc 第 174 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L174)

<a id="read-cb62f9d7f5fceb"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [event.hpp 第 35 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/event.hpp#L35)

<a id="read-0520deabb02d26"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [event.hpp 第 46 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/event.hpp#L46)

<a id="read-07d63a42b37609"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [mha_fwd_kvcache.cpp 第 485 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn_ck/mha_fwd_kvcache.cpp#L485)

<a id="read-af64788acbb079"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [fused_dense_cuda.cu 第 227 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense_cuda.cu#L227)

<a id="read-4224f4b005884d"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [fused_dense_cuda.cu 第 382 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense_cuda.cu#L382)

<a id="read-ee68284fefe914"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [fused_dense_cuda.cu 第 539 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense_cuda.cu#L539)

<a id="read-81043740429161"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [kernel_runtime.hpp 第 141 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/kernel_runtime.hpp#L141)

<a id="read-76055117c61c5e"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [sparse_fwd.h 第 188 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_fwd.h#L188)

<a id="read-562dead03b795d"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [ln_api.cpp 第 214 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L214)

<a id="read-0ed290d178c19b"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [ln_api.cpp 第 415 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L415)

<a id="read-017be7420ebdff"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [ln_api.cpp 第 581 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L581)

<a id="read-0fc30a49105e01"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [ln_api.cpp 第 762 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L762)

<a id="read-5b3a3ecebad559"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [sparse_decode.h 第 414 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L414)

<a id="read-ccf09e4f6e54ad"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [sparse_decode.h 第 437 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L437)

<a id="read-b3a45745309c06"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [sparse_decode.h 第 488 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/sparse_decode.h#L488)

<a id="read-a584db492ddef6"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [dense_decode.h 第 111 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L111)

<a id="read-a97a6d1c648719"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [dense_decode.h 第 173 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L173)

<a id="read-0ab1f07e6a842b"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [dense_decode.h 第 206 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L206)

<a id="read-fec9e6aabb95ca"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [smxx_cublaslt.hpp 第 63 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L63)

<a id="read-22c0a4015e61e2"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 498 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L498)

<a id="read-bd1829e431a9a1"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 738 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L738)

<a id="read-e4477c7743352c"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 801 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L801)

<a id="read-42e47629714bf0"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 1012 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L1012)

<a id="read-d86540f45e16b4"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 1454 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L1454)

<a id="read-14b517b493f355"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 498 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L498)

<a id="read-449767d46eecd6"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 741 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L741)

<a id="read-13e97e42cb4e79"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 804 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L804)

<a id="read-446d56b94d9498"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 1015 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L1015)

<a id="read-7e21e4324c919d"></a> `cuda::getCurrentCUDAStream`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本调用没有显式数据实参。 [flash_api.cpp 第 1457 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L1457)

<a id="read-dbceb5c00a6864"></a> `cuda::make_zip_iterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。实际传入 `::cuda::std::move(outputs)`。 [device_transform.cuh 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_transform.cuh#L129)

<a id="read-a56c4366691005"></a> `cuda::make_zip_iterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。实际传入 `a.begin(), b.begin(), c.begin()`。 [babelstream.cu 第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/transform/babelstream.cu#L157)

<a id="read-212cd7c6dcf514"></a> `cuda::make_zip_iterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。实际传入 `a.end(), b.end(), c.end()`。 [babelstream.cu 第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/transform/babelstream.cu#L158)

<a id="read-66665114ca7b26"></a> `cuda::make_zip_iterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。实际传入 `key_ranks.begin(), key_value_it`。 [catch2_test_device_merge_sort.cu 第 264 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L264)

<a id="read-83a9fa6a4428f0"></a> `cuda::permutation_iterator`。以索引迭代器选择底层元素。实际传入 `baseIter{buffer}, indexIter{offset1}`。 [iter_swap.pass.cpp 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/permutation_iterator/iter_swap.pass.cpp#L28)

<a id="read-253f374e9201fe"></a> `cuda::permutation_iterator`。以索引迭代器选择底层元素。实际传入 `baseIter{buffer}, indexIter{offset2}`。 [iter_swap.pass.cpp 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/permutation_iterator/iter_swap.pass.cpp#L29)

<a id="read-d5b088645d7ab5"></a> `cuda::permutation_iterator`。以索引迭代器选择底层元素。本调用没有显式数据实参。模板选择 `int*, int*`。 [iter_swap.pass.cpp 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/permutation_iterator/iter_swap.pass.cpp#L43)

<a id="read-080984208841ee"></a> `cuda::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `int{max_smem_per_block} / (target_type_size * items_per_thread), 32`。 [util_arch.cuh 第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L153)

<a id="read-e0850642e4a546"></a> `cuda::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `size_range.first, sizeof(AtomicCopyT)`。 [test_device_batch_copy.cu 第 384 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L384)

<a id="read-4787b743f8da4d"></a> `cuda::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `size_range.first, sizeof(AtomicCopyT)`。 [test_device_batch_copy.cu 第 403 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L403)

<a id="read-277ebce5f35d98"></a> `cuda::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `size_range.second, static_cast<RangeSizeT>(sizeof(AtomicCopyT))`。 [test_device_batch_copy.cu 第 386 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L386)

<a id="read-2d1c09d806f34a"></a> `cuda::round_up`。向上对齐到给定粒度后再分配或切块。实际传入 `size_range.second, static_cast<RangeSizeT>(sizeof(AtomicCopyT))`。 [test_device_batch_copy.cu 第 405 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L405)

<a id="read-91efe1b75648f5"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `big_not_lockfree_type>, basic_testers`。 [atomic_std_generic.pass.cpp 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_generic.pass.cpp#L26)

<a id="read-44af77eccece54"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `double>, arithmetic_atomic_testers`。 [atomic_std_float.pass.cpp 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_float.pass.cpp#L21)

<a id="read-b0edd997c069bc"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `float>, arithmetic_atomic_testers`。 [atomic_std_float.pass.cpp 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_float.pass.cpp#L20)

<a id="read-c5ff3eca630f3f"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*>, int*, local_memory_selector`。 [address.pass.cpp 第 166 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L166)

<a id="read-93f0f30502fc04"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*>, int*, local_memory_selector`。 [address.pass.cpp 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L171)

<a id="read-70a70717686f6e"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int*>, int*, shared_memory_selector`。 [address.pass.cpp 第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L178)

<a id="read-65c431801446ac"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `int>`。 [atomic_copyable.pass.cpp 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L74)

<a id="read-18f3072d91b173"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `signed char>, arithmetic_atomic_testers`。 [atomic_std_signed.pass.cpp 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L20)

<a id="read-461c5162b09c37"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `signed int>, arithmetic_atomic_testers`。 [atomic_std_signed.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L22)

<a id="read-c3046afbbe54a8"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `signed long long>, arithmetic_atomic_testers`。 [atomic_std_signed.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L24)

<a id="read-35b9779b5dc059"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `signed long>, arithmetic_atomic_testers`。 [atomic_std_signed.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L23)

<a id="read-5c45b5790c4cb0"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `signed short>, arithmetic_atomic_testers`。 [atomic_std_signed.pass.cpp 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_signed.pass.cpp#L21)

<a id="read-47c57182daf278"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `unsigned char>, bitwise_atomic_testers`。 [atomic_std_unsigned.pass.cpp 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L20)

<a id="read-d5f42e61f9407a"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `unsigned int>, bitwise_atomic_testers`。 [atomic_std_unsigned.pass.cpp 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L22)

<a id="read-cdb46762080ea9"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `unsigned long long>, bitwise_atomic_testers`。 [atomic_std_unsigned.pass.cpp 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L24)

<a id="read-d17da8b9909919"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `unsigned long>, bitwise_atomic_testers`。 [atomic_std_unsigned.pass.cpp 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L23)

<a id="read-db434de394b01f"></a> `cuda::std::atomic`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。本调用没有显式数据实参。模板选择 `unsigned short>, bitwise_atomic_testers`。 [atomic_std_unsigned.pass.cpp 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_unsigned.pass.cpp#L21)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
