# cutlass · 按真实参数检查库调用

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-cec72637d3fd8"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `XEngine`, `XLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/axpby.hpp#L51)

<a id="api-7cf25c5edf8d7"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `XEngine`, `XLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/axpby.hpp#L70)

<a id="api-83307bfdfbfd1"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `XEngine`, `XLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/axpby.hpp#L51)

<a id="api-0804fa39a8ebc"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `XEngine`, `XLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/axpby.hpp#L70)

<a id="api-971e8bbc05f2f"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `XEngine`, `XLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/axpby.hpp#L52)

<a id="api-ac0e496d16a43"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `XEngine`, `XLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/axpby.hpp#L71)

<a id="api-37dd05acdc112"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `YEngine`, `YLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/axpby.hpp#L53)

<a id="api-90a906d560a95"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `YEngine`, `YLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/axpby.hpp#L72)

<a id="api-45c7767abb91c"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `YEngine`, `YLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/axpby.hpp#L53)

<a id="api-02ad9316053e8"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `YEngine`, `YLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/axpby.hpp#L72)

<a id="api-03178fa5d717e"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `YEngine`, `YLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/axpby.hpp#L54)

<a id="api-5474052eec4c6"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `YEngine`, `YLayout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/axpby.hpp#L73)

<a id="api-eb17637b311b8"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/clear.hpp#L46)

<a id="api-88b1a1377d473"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/clear.hpp#L57)

<a id="api-c473deebd95a7"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/clear.hpp#L59)

<a id="api-5680f4719c9d8"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/clear.hpp#L46)

<a id="api-30af6daf5530d"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/clear.hpp#L57)

<a id="api-bd0022d0588eb"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/clear.hpp#L59)

<a id="api-2b1e615275eb9"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/fill.hpp#L47)

<a id="api-d330f5cf8651b"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/fill.hpp#L59)

<a id="api-81c1ce4c94e84"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/fill.hpp#L69)

<a id="api-63cc808d2c855"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/fill.hpp#L82)

<a id="api-75ce9b693ba87"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/fill.hpp#L47)

<a id="api-577a3e5d97780"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/fill.hpp#L59)

<a id="api-a4b5a4a3ac7a3"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/fill.hpp#L69)

<a id="api-64a5325cc627b"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/fill.hpp#L82)

<a id="api-77a0230a16d95"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L48)

<a id="api-593caa2cd9d69"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L59)

<a id="api-29f09cb141c09"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L71)

<a id="api-71a5f09d3dde1"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L48)

<a id="api-ae7836bd4680b"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L59)

<a id="api-3bc4a793f900f"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L71)

<a id="api-09d8425546cb0"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L48)

<a id="api-15993107acf7f"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L59)

<a id="api-59594cf7dc4e1"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L71)

<a id="api-0ded6eb649f96"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn1`, `LayoutIn1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L140)

<a id="api-5143c8a24a0ca"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn1`, `LayoutIn1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L158)

<a id="api-870769e9d055c"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn1`, `LayoutIn1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L140)

<a id="api-6705362d58b10"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn1`, `LayoutIn1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L158)

<a id="api-1a8ebcd5fe673"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn1`, `LayoutIn1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L140)

<a id="api-c1354f982bcda"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn1`, `LayoutIn1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L158)

<a id="api-13faf60699968"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn2`, `LayoutIn2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L141)

<a id="api-d26661d0473b0"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn2`, `LayoutIn2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L159)

<a id="api-3f115b004bec7"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn2`, `LayoutIn2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L141)

<a id="api-4ea0ffd6d7ae0"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn2`, `LayoutIn2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L159)

<a id="api-40f89668a7163"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn2`, `LayoutIn2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L141)

<a id="api-9d9428d4f8585"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn2`, `LayoutIn2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L159)

<a id="api-677012cfcdf2d"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn`, `LayoutIn`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L107)

<a id="api-6db8ee2fe1cc0"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn`, `LayoutIn`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L123)

<a id="api-435b112d3a902"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn`, `LayoutIn`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L107)

<a id="api-7198f240b6fbe"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn`, `LayoutIn`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L123)

<a id="api-14212fbb9d43b"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn`, `LayoutIn`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L107)

<a id="api-c4e3be50a63ff"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn`, `LayoutIn`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L123)

<a id="api-79e7d33754233"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L108)

<a id="api-ae6becaf4402b"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L124)

<a id="api-87d93800e510b"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L142)

<a id="api-fd0de0efc61ed"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L160)

<a id="api-3c8f2f48930c1"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L108)

<a id="api-04560c99bc792"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L124)

<a id="api-816ccc5d7a9d2"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L142)

<a id="api-c8ffe136e1cb8"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L160)

<a id="api-697a60cc901c6"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L108)

<a id="api-ba324121b4f8d"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L124)

<a id="api-e6b3ff014838c"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L142)

<a id="api-ac28b07adddb2"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L160)

<a id="api-b38caec558d5a"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L84)

<a id="api-0c8624019808e"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tensor_algorithms.hpp#L96)

<a id="api-4fb436bc1abd9"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L84)

<a id="api-a7c2735075476"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L96)

<a id="api-406b715c50021"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/tensor_algorithms.hpp#L171)

<a id="api-47fa0fcb701df"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L84)

<a id="api-e688165a92a52"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L96)

<a id="api-6b54143cc49b1"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_algorithms.hpp#L171)

[返回cutlass 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)
