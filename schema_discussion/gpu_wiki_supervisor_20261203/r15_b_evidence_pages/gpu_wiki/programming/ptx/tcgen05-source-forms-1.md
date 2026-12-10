# tcgen05 · 精确指令变体（1）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-tcgen05-alloc-cta-group-1-sync-aligned-shared-cta-b32-487d0f9"></a> **`tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32`**。以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 1 个 CTA；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/tmem_allocator_sm100.hpp#L80)

<a id="form-tcgen05-alloc-cta-group-2-sync-aligned-shared-cta-b32-2aa1d55"></a> **`tcgen05.alloc.cta_group::2.sync.aligned.shared::cta.b32`**。以列为单位申请 TMEM，遵循相应 CTA group 的参与要求。参与组含 2 个 CTA；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/tmem_allocator_sm100.hpp#L139)

<a id="form-tcgen05-commit-cta-group-1-mbarrier-arrive-one-shared-cluster-b64-d7d1992"></a> **`tcgen05.commit.cta_group::1.mbarrier::arrive::one.shared::cluster.b64`**。将 issuing thread 先前的同组异步 tcgen 工作关联到 mbarrier。参与组含 1 个 CTA；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L801)

<a id="form-tcgen05-commit-cta-group-1-mbarrier-arrive-one-shared-cluster-multicast-cluster-b64-5a5cb66"></a> **`tcgen05.commit.cta_group::1.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64`**。将 issuing thread 先前的同组异步 tcgen 工作关联到 mbarrier。参与组含 1 个 CTA；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L835)

<a id="form-tcgen05-commit-cta-group-2-mbarrier-arrive-one-shared-cluster-b64-2f2cb29"></a> **`tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.b64`**。将 issuing thread 先前的同组异步 tcgen 工作关联到 mbarrier。参与组含 2 个 CTA；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L817)

<a id="form-tcgen05-commit-cta-group-2-mbarrier-arrive-one-shared-cluster-multicast-cluster-b64-b719359"></a> **`tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64`**。将 issuing thread 先前的同组异步 tcgen 工作关联到 mbarrier。参与组含 2 个 CTA；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L854)

<a id="form-tcgen05-cp-cta-group-1-128x128b-d013e55"></a> **`tcgen05.cp.cta_group::1.128x128b`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L415)

<a id="form-tcgen05-cp-cta-group-1-128x128b-b8x16-b4x16-p64-1b002a1"></a> **`tcgen05.cp.cta_group::1.128x128b.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L556)

<a id="form-tcgen05-cp-cta-group-1-128x128b-b8x16-b6x16-p32-6bcb493"></a> **`tcgen05.cp.cta_group::1.128x128b.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L322)

<a id="form-tcgen05-cp-cta-group-1-128x256b-5c298dc"></a> **`tcgen05.cp.cta_group::1.128x256b`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L378)

<a id="form-tcgen05-cp-cta-group-1-128x256b-b8x16-b4x16-p64-9fbc682"></a> **`tcgen05.cp.cta_group::1.128x256b.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L482)

<a id="form-tcgen05-cp-cta-group-1-128x256b-b8x16-b6x16-p32-a90a4d6"></a> **`tcgen05.cp.cta_group::1.128x256b.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L248)

<a id="form-tcgen05-cp-cta-group-1-32x128b-warpx4-69ce103"></a> **`tcgen05.cp.cta_group::1.32x128b.warpx4`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L491)

<a id="form-tcgen05-cp-cta-group-1-32x128b-warpx4-b8x16-b4x16-p64-a6b3a95"></a> **`tcgen05.cp.cta_group::1.32x128b.warpx4.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L679)

<a id="form-tcgen05-cp-cta-group-1-32x128b-warpx4-b8x16-b6x16-p32-7982f0c"></a> **`tcgen05.cp.cta_group::1.32x128b.warpx4.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L445)

<a id="form-tcgen05-cp-cta-group-1-4x256b-2724989"></a> **`tcgen05.cp.cta_group::1.4x256b`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L453)

<a id="form-tcgen05-cp-cta-group-1-4x256b-b8x16-b4x16-p64-7c114ef"></a> **`tcgen05.cp.cta_group::1.4x256b.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L519)

<a id="form-tcgen05-cp-cta-group-1-4x256b-b8x16-b6x16-p32-9097e5d"></a> **`tcgen05.cp.cta_group::1.4x256b.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L285)

<a id="form-tcgen05-cp-cta-group-1-64x128b-warpx2-01-23-c3f9606"></a> **`tcgen05.cp.cta_group::1.64x128b.warpx2::01_23`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L569)

<a id="form-tcgen05-cp-cta-group-1-64x128b-warpx2-01-23-b8x16-b4x16-p64-dd443f8"></a> **`tcgen05.cp.cta_group::1.64x128b.warpx2::01_23.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L636)

<a id="form-tcgen05-cp-cta-group-1-64x128b-warpx2-01-23-b8x16-b6x16-p32-e619df3"></a> **`tcgen05.cp.cta_group::1.64x128b.warpx2::01_23.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L402)

<a id="form-tcgen05-cp-cta-group-1-64x128b-warpx2-02-13-832f7ef"></a> **`tcgen05.cp.cta_group::1.64x128b.warpx2::02_13`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L529)

<a id="form-tcgen05-cp-cta-group-1-64x128b-warpx2-02-13-b8x16-b4x16-p64-00abdd7"></a> **`tcgen05.cp.cta_group::1.64x128b.warpx2::02_13.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L593)

<a id="form-tcgen05-cp-cta-group-1-64x128b-warpx2-02-13-b8x16-b6x16-p32-ce73b16"></a> **`tcgen05.cp.cta_group::1.64x128b.warpx2::02_13.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 1 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L359)

<a id="form-tcgen05-cp-cta-group-2-128x128b-61874e2"></a> **`tcgen05.cp.cta_group::2.128x128b`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L433)

<a id="form-tcgen05-cp-cta-group-2-128x128b-b8x16-b4x16-p64-e2f3a12"></a> **`tcgen05.cp.cta_group::2.128x128b.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L560)

<a id="form-tcgen05-cp-cta-group-2-128x128b-b8x16-b6x16-p32-139fdd4"></a> **`tcgen05.cp.cta_group::2.128x128b.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L326)

<a id="form-tcgen05-cp-cta-group-2-128x256b-798a5fa"></a> **`tcgen05.cp.cta_group::2.128x256b`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L397)

<a id="form-tcgen05-cp-cta-group-2-128x256b-b8x16-b4x16-p64-595ca4c"></a> **`tcgen05.cp.cta_group::2.128x256b.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L486)

<a id="form-tcgen05-cp-cta-group-2-128x256b-b8x16-b6x16-p32-9f6a270"></a> **`tcgen05.cp.cta_group::2.128x256b.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L252)

<a id="form-tcgen05-cp-cta-group-2-32x128b-warpx4-9c9ea4a"></a> **`tcgen05.cp.cta_group::2.32x128b.warpx4`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L510)

<a id="form-tcgen05-cp-cta-group-2-32x128b-warpx4-b8x16-b4x16-p64-9b15672"></a> **`tcgen05.cp.cta_group::2.32x128b.warpx4.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L683)

<a id="form-tcgen05-cp-cta-group-2-32x128b-warpx4-b8x16-b6x16-p32-7544a1a"></a> **`tcgen05.cp.cta_group::2.32x128b.warpx4.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L449)

<a id="form-tcgen05-cp-cta-group-2-4x256b-5c27799"></a> **`tcgen05.cp.cta_group::2.4x256b`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L472)

<a id="form-tcgen05-cp-cta-group-2-4x256b-b8x16-b4x16-p64-33c9082"></a> **`tcgen05.cp.cta_group::2.4x256b.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L523)

<a id="form-tcgen05-cp-cta-group-2-4x256b-b8x16-b6x16-p32-eba4726"></a> **`tcgen05.cp.cta_group::2.4x256b.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L289)

<a id="form-tcgen05-cp-cta-group-2-64x128b-warpx2-01-23-b303a50"></a> **`tcgen05.cp.cta_group::2.64x128b.warpx2::01_23`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L590)

<a id="form-tcgen05-cp-cta-group-2-64x128b-warpx2-01-23-b8x16-b4x16-p64-75c7649"></a> **`tcgen05.cp.cta_group::2.64x128b.warpx2::01_23.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L643)

<a id="form-tcgen05-cp-cta-group-2-64x128b-warpx2-01-23-b8x16-b6x16-p32-539b59c"></a> **`tcgen05.cp.cta_group::2.64x128b.warpx2::01_23.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L409)

<a id="form-tcgen05-cp-cta-group-2-64x128b-warpx2-02-13-e89cfa5"></a> **`tcgen05.cp.cta_group::2.64x128b.warpx2::02_13`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L548)

<a id="form-tcgen05-cp-cta-group-2-64x128b-warpx2-02-13-b8x16-b4x16-p64-2acc7b4"></a> **`tcgen05.cp.cta_group::2.64x128b.warpx2::02_13.b8x16.b4x16_p64`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L600)

<a id="form-tcgen05-cp-cta-group-2-64x128b-warpx2-02-13-b8x16-b6x16-p32-27a90d3"></a> **`tcgen05.cp.cta_group::2.64x128b.warpx2::02_13.b8x16.b6x16_p32`**。用共享内存描述符向 TMEM 复制。参与组含 2 个 CTA；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h#L366)

<a id="form-tcgen05-dealloc-cta-group-1-sync-aligned-b32-1b7a5f0"></a> **`tcgen05.dealloc.cta_group::1.sync.aligned.b32`**。按申请时的地址、列数及参与协议归还 TMEM。参与组含 1 个 CTA；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/tmem_allocator_sm100.hpp#L94)

<a id="form-tcgen05-dealloc-cta-group-2-sync-aligned-b32-0d2fcfe"></a> **`tcgen05.dealloc.cta_group::2.sync.aligned.b32`**。按申请时的地址、列数及参与协议归还 TMEM。参与组含 2 个 CTA；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/tmem_allocator_sm100.hpp#L163)

<a id="form-tcgen05-fence-after-thread-sync-4ca7f58"></a> **`tcgen05.fence::after_thread_sync`**。第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 [定版拼写位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L173)

<a id="form-tcgen05-fence-before-thread-sync-293fd8c"></a> **`tcgen05.fence::before_thread_sync`**。第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 [定版拼写位置](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm100/intrinsics.cuh#L168)

<a id="form-tcgen05-ld-eac658a"></a> **`tcgen05.ld`**。按 warp 所选访问形状将 TMEM 读入寄存器。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/common.cuh#L96)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x128-f32-max-0b604b5"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x128.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L11288)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x128-f32-max-abs-4ce6f18"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x128.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10969)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x128-f32-min-30ebc91"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x128.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L11146)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x128-f32-min-abs-ec047d9"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x128.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10827)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x128-s32-max-855b9d6"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x128.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10650)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x128-s32-min-699a9a4"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x128.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10508)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x128-u32-max-2f59632"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x128.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10331)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x128-u32-min-4a275b5"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x128.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 128；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L10189)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x16-f32-max-2449581"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x16.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8921)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x16-f32-max-abs-1655ad2"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x16.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8838)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x16-f32-min-a49a502"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x16.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8897)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x16-f32-min-abs-59c4d44"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x16.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8814)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x16-s32-max-9730d60"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x16.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8755)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x16-s32-min-175259f"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x16.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8731)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x16-u32-max-e9badae"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x16.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8672)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x16-u32-min-19b567a"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x16.u32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 16；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8648)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x2-f32-max-9152227"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x2.f32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8150)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x2-f32-max-abs-5a1965f"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x2.f32.max.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8101)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x2-f32-min-437f2c3"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x2.f32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8143)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x2-f32-min-abs-62c6365"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x2.f32.min.abs`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8094)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x2-s32-max-28eeaae"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x2.s32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8052)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x2-s32-min-2754aaf"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x2.s32.min`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8045)

<a id="form-tcgen05-ld-red-sync-aligned-16x32bx2-x2-u32-max-6a7e6e0"></a> **`tcgen05.ld.red.sync.aligned.16x32bx2.x2.u32.max`**。按 warp 所选访问形状将 TMEM 读入寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h#L8003)

[返回tcgen05 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
