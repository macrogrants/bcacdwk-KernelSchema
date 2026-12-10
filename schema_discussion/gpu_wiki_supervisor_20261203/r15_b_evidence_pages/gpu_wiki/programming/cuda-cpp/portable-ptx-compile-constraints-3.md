# PORTABLE ptx · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mbarrier_test_wait · `::mbarrier_test_wait`

<a id="gate-3e1418a73c13dfd6"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait.h#L58)

<a id="gate-9feef68488ce02e3"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait.h#L111)

## mbarrier_test_wait_parity · `::mbarrier_test_wait_parity`

<a id="gate-f72db1b42a3409df"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h#L59)

<a id="gate-b6ce42f248e96173"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h#L112)

## mbarrier_try_wait · `::mbarrier_try_wait`

<a id="gate-e5a4c20b012c8a41"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h#L90)

<a id="gate-a2396c8c0658ec1b"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h#L146)

<a id="gate-ac36111f858dbcb6"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 201 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h#L201)

<a id="gate-13955c721b67d316"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 254 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h#L254)

## mbarrier_try_wait_parity · `::mbarrier_try_wait_parity`

<a id="gate-2db68014f173bed4"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h#L93)

<a id="gate-1de3643846e36b8c"></a> 当 `编译分支 __cccl_ptx_isa >= 800` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h#L149)

<a id="gate-2ad1eda2901ace83"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 205 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h#L205)

<a id="gate-e3cb222753535877"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h#L258)

## multimem_ld_reduce · `::::cuda::std::int32_t multimem_ld_reduce`

<a id="gate-bc11f8724931316e"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 300 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L300)

<a id="gate-0dc43de0a9c98138"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 784 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L784)

<a id="gate-c64f0dcbb14120f7"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1268)

<a id="gate-53bb573d159fe003"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 299 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L299)

<a id="gate-4127084dbf638bc2"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 783 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L783)

<a id="gate-2b141690561e9316"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 1267 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1267)

## multimem_ld_reduce · `::::cuda::std::int64_t multimem_ld_reduce`

<a id="gate-6d7a8799b78f61d8"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 421 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L421)

<a id="gate-60dc7b79aac77f09"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 905 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L905)

<a id="gate-7ce6a6a1fa296247"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1389 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1389)

<a id="gate-5d4d306b2d7738f1"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 420 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L420)

<a id="gate-b90574e5b98b6130"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 904 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L904)

<a id="gate-abb55fa1dc537d02"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 1388 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1388)

## multimem_ld_reduce · `::::cuda::std::uint32_t multimem_ld_reduce`

<a id="gate-f6ecf3762d69a323"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L58)

<a id="gate-d2990cdcbdcdae2e"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 542 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L542)

<a id="gate-fe971b3c164a092b"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1026 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1026)

<a id="gate-a5f55fcbbad1c93f"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L57)

<a id="gate-7e713c4e92be2ec2"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 541 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L541)

<a id="gate-4456513ee8e3ba8a"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 1025 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1025)

## multimem_ld_reduce · `::::cuda::std::uint64_t multimem_ld_reduce`

<a id="gate-06a2d449c86a9391"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L179)

<a id="gate-a17b5ee7d3d7a033"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 663 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L663)

<a id="gate-feb538b9de65c72a"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1147)

<a id="gate-d97084acd3f040e3"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L178)

<a id="gate-f3459d8e42302065"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 662 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L662)

<a id="gate-f31b65b3619c3547"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 1146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1146)

## multimem_ld_reduce · `::multimem_ld_reduce`

<a id="gate-0a7c2dc8b3a58fa3"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1511 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1511)

<a id="gate-0c1d14ee1bd17a0d"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1635 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1635)

<a id="gate-71692e3285c4fc31"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1759 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1759)

<a id="gate-79664f0e371d531e"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1883 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1883)

<a id="gate-3d23f43cd4304115"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 2007 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2007)

<a id="gate-109a3e85bda1b334"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 2131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2131)

<a id="gate-f9a35fab9ef13ba9"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 1510 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1510)

<a id="gate-e0dd68fa0c560d4f"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 1634 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1634)

<a id="gate-1d0bddd664cea715"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 1758 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1758)

<a id="gate-3b73c06f00f87d72"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 1882 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1882)

<a id="gate-9d8dc8110dd95cca"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 2006 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2006)

<a id="gate-ed33dd191d3a6f8c"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_acquire`）。 [cccl@87686768 第 2130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2130)

<a id="gate-1649e1d227993335"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1475 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1475)

<a id="gate-0c541ee30d0f031d"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1513 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1513)

<a id="gate-274189444586664d"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1599 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1599)

<a id="gate-e5633afe00babfa4"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1637 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1637)

<a id="gate-020a3bc64c5bd216"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1723 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1723)

<a id="gate-9ae6df66d3ab7b1e"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1761 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1761)

<a id="gate-2b8fb33365cbf97b"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1847 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1847)

<a id="gate-4de107da7125605f"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1885 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1885)

<a id="gate-27a343a920e7c769"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1971 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L1971)

<a id="gate-379019613080d441"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2009 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2009)

<a id="gate-81f19f801e220142"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2095 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2095)

<a id="gate-6c32b07c7d966a5e"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 2133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h#L2133)

## multimem_red · `::multimem_red`

<a id="gate-2295eca8457fc018"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L30)

<a id="gate-15084add3ec8ed46"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L96)

<a id="gate-6ffa19d6f14a6f95"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L162)

<a id="gate-76e06389850ce13e"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L228)

<a id="gate-3a0e151b1f45b45a"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 294 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L294)

<a id="gate-3d565e53060b2e18"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 360 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L360)

<a id="gate-cf7bd470e501ede0"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 426 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L426)

<a id="gate-af216e6fd2379db3"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 492 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L492)

<a id="gate-e51444f40d0f2c18"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 558 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L558)

<a id="gate-8662ce60d747a361"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 624 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L624)

<a id="gate-8a4a882bce9ed718"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 690 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L690)

<a id="gate-0846bd77bbe2d3fe"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 756 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L756)

<a id="gate-b090efeb2d3540b6"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 825 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L825)

<a id="gate-087b7b5c868d7aaa"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 919 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L919)

<a id="gate-b6e449fb05006bff"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1013 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1013)

<a id="gate-e5c9baeffede4298"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1107)

<a id="gate-36346487c6b4ca37"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1201 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1201)

<a id="gate-98c25de073105052"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 1295 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1295)

<a id="gate-1d216d9d8b19e10b"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L29)

<a id="gate-6add38401b60864c"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L95)

<a id="gate-c9c68cbf4fd388b5"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L161)

<a id="gate-d2f62b48e69d2036"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L227)

<a id="gate-b4394dfcc57b3649"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 293 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L293)

<a id="gate-f18729988cb54511"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 359 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L359)

<a id="gate-2289222d68db0db5"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 425 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L425)

<a id="gate-fc45fb72edf1e783"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 491 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L491)

<a id="gate-9a7884d496a2fc92"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 557 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L557)

<a id="gate-5e831ef247de66bb"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 623 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L623)

<a id="gate-676d5950ce522e3a"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 689 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L689)

<a id="gate-36b710fc36f39d33"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 755 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L755)

<a id="gate-9023c6fc04952402"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 824 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L824)

<a id="gate-56b44eed3240a64e"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 918 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L918)

<a id="gate-5e519ae59fee3cf2"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 1012 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1012)

<a id="gate-584c00de517c5112"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 1106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1106)

<a id="gate-cc7ba0cd43f5223a"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 1200 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1200)

<a id="gate-6ae1cb7f430056b8"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 1294 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1294)

<a id="gate-075802ae5b76bde1"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 827 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L827)

<a id="gate-f1bbbac3ba7a4279"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 921 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L921)

<a id="gate-a903ff23ab37785a"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 1015 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1015)

<a id="gate-a537ad01c41b0479"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1109)

<a id="gate-2662dd8e991f583c"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1203)

<a id="gate-7ce5336c762b64fc"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 1297 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h#L1297)

## multimem_st · `::multimem_st`

<a id="gate-5284ccc4f4034a45"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L55)

<a id="gate-25f5cc3f8ccf49ea"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__scope` 必须等于 `scope_cta`）；（`__scope` 必须等于 `scope_cluster`）；（`__scope` 必须等于 `scope_gpu`）；（`__scope` 必须等于 `scope_sys`）。 [cccl@87686768 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L170)

<a id="gate-ca860229e88f8dc7"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L54)

<a id="gate-6f784a394d76259f"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，以下任选一项：（`__sem` 必须等于 `sem_relaxed`）；（`__sem` 必须等于 `sem_release`）。 [cccl@87686768 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L169)

<a id="gate-9d1b95fdc0e8fa81"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L21)

<a id="gate-a49ae4b71fbc22b1"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B32 的字节数` 必须等于 `4`。 [cccl@87686768 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L56)

<a id="gate-9b3cd25987029e07"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L136)

<a id="gate-7c16cae7ad582589"></a> 当 `编译分支 __cccl_ptx_isa >= 810` 生效时，`_B64 的字节数` 必须等于 `8`。 [cccl@87686768 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h#L171)

[返回PORTABLE ptx 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
