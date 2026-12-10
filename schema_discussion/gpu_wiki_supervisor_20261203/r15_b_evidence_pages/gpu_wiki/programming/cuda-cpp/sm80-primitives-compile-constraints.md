# SM80 primitives · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## helpers · `::copy_pred`

<a id="gate-2ab519fbc5f223ce"></a> `D 的秩` 必须等于 `Int<3>{}`。 [cuLA@6cacc37f 第 68 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/helpers.cuh#L68)

<a id="gate-dbb9f990176f80ac"></a> `S 的秩` 必须等于 `Int<3>{}`。 [cuLA@6cacc37f 第 67 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/helpers.cuh#L67)

<a id="gate-38e518a4505d9ac6"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [cuLA@6cacc37f 第 69 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/helpers.cuh#L69)

<a id="gate-584689fc04620719"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [cuLA@6cacc37f 第 70 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/helpers.cuh#L70)

<a id="gate-e611a5a9306df125"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [cuLA@6cacc37f 第 71 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/helpers.cuh#L71)

## helpers · `::store_128b`

<a id="gate-6645105055ac4e1f"></a> `T 的字节数` 必须等于 `16`。 [cuLA@6cacc37f 第 52 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/helpers.cuh#L52)

## intrinsics · `::cp_async_cacheglobal`

<a id="gate-30878715a0ea3c8b"></a> 当 `条件分支 (PREFETCH_SIZE == PrefetchSize::B64)，前项的 else 分支，条件分支 (PREFETCH_SIZE == PrefetchSize::B128)，前项的 else 分支，条件分支 (PREFETCH_SIZE == PrefetchSize::B256)，前项的 else 分支` 生效时，以下任选一项：（`PREFETCH_SIZE` 必须等于 `PrefetchSize::B64`）；（`PREFETCH_SIZE` 必须等于 `PrefetchSize::B128`）；（`PREFETCH_SIZE` 必须等于 `PrefetchSize::B256`）。 [FlashMLA@9241ae3e 第 28 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm80/intrinsics.cuh#L28)

## intrinsics · `::create_fraction_based_cache_policy`

<a id="gate-79797b0e9ce447c7"></a> 当 `条件分支 (PRIMARY_PRIORITY == CacheHint::EVICT_FIRST)，前项的 else 分支，条件分支 (PRIMARY_PRIORITY == CacheHint::EVICT_NORMAL)，前项的 else 分支，条件分支 (PRIMARY_PRIORITY == CacheHint::EVICT_LAST)，前项的 else 分支，条件分支 (PRIMARY_PRIORITY == CacheHint::EVICT_UNCHANGED)，前项的 else 分支` 生效时，以下任选一项：（`PRIMARY_PRIORITY` 必须等于 `CacheHint::EVICT_FIRST`）；（`PRIMARY_PRIORITY` 必须等于 `CacheHint::EVICT_NORMAL`）；（`PRIMARY_PRIORITY` 必须等于 `CacheHint::EVICT_LAST`）；（`PRIMARY_PRIORITY` 必须等于 `CacheHint::EVICT_UNCHANGED`）。 [FlashMLA@9241ae3e 第 67 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm80/intrinsics.cuh#L67)

<a id="gate-5dd90a77ea181d49"></a> 以下任选一项：（`SECONDARY_PRIORITY` 必须等于 `CacheHint::EVICT_FIRST`）；（`\ SECONDARY_PRIORITY` 必须等于 `CacheHint::EVICT_UNCHANGED, \`）。 [FlashMLA@9241ae3e 第 53 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm80/intrinsics.cuh#L53)

## intrinsics · `::create_simple_cache_policy`

<a id="gate-1ccad9429d9be5ac"></a> 当 `条件分支 (CACHE_HINT == CacheHint::EVICT_FIRST)，前项的 else 分支，条件分支 (CACHE_HINT == CacheHint::EVICT_NORMAL)，前项的 else 分支，条件分支 (CACHE_HINT == CacheHint::EVICT_LAST)，前项的 else 分支` 生效时，以下任选一项：（`CACHE_HINT` 必须等于 `CacheHint::EVICT_FIRST`）；（`CACHE_HINT` 必须等于 `CacheHint::EVICT_NORMAL`）；（`CACHE_HINT` 必须等于 `CacheHint::EVICT_LAST`）。 [FlashMLA@9241ae3e 第 90 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm80/intrinsics.cuh#L90)

## memory_sm80 · `cp_async<SizeInBytes, CacheOperation::Always>::cp_async`

<a id="gate-85a4effb27912b74"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cutlass@e8ecfad7 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory_sm80.h#L120)

## memory_sm80 · `cp_async<SizeInBytes, CacheOperation::Global>::cp_async`

<a id="gate-45134755110fb3ee"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cutlass@e8ecfad7 第 326 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory_sm80.h#L326)

## memory_sm80 · `cp_async_zfill<SizeInBytes, CacheOperation::Always>::cp_async_zfill`

<a id="gate-d9969ca9606fa49c"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，以下任选一项：（`SizeInBytes` 必须等于 `4`）；（`SizeInBytes` 必须等于 `8`）；（`SizeInBytes` 必须等于 `16`）。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory_sm80.h#L159)

## memory_sm80 · `cp_async_zfill<SizeInBytes, CacheOperation::Global>::cp_async_zfill`

<a id="gate-80868658e798a582"></a> 当 `编译分支 CUDA_CP_ASYNC_ACTIVATED` 生效时，`SizeInBytes` 必须等于 `16`。 [cutlass@e8ecfad7 第 365 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory_sm80.h#L365)

[返回SM80 primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
