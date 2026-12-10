# HOPPER · 专用类型的来源

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-ace9d2221bd3a9"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy_extra.hpp 第 58 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/dispatch_policy_extra.hpp#L58)

<a id="read-6dfeeffde1b61c"></a> `Schedule = KernelSchedule`。任务分发或静态调度 `Schedule` 在此特化采用 `KernelSchedule`。 [dispatch_policy_extra.hpp 第 58 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/dispatch_policy_extra.hpp#L58)

[返回HOPPER 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
