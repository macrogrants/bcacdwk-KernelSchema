# cutlass · 按真实参数检查库调用（5）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-df9aa7ea4ed67"></a> **`TensorForEach`**（`::TensorContains`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `view.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L578)

<a id="api-1b3bbf5d4d100"></a> **`TensorForEach`**（`::TensorDiv`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L271)

<a id="api-7fa61918a9c1f"></a> **`TensorForEach`**（`::TensorDiv`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L271)

<a id="api-f245d655c9e28"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L354)

<a id="api-ba438ef00ab8a"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L161)

<a id="api-fa6086c07d2a2"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L354)

<a id="api-ef4a24938fa7b"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `imag_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L394)

<a id="api-8c32eae1e15dc"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `imag_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L201)

<a id="api-dcab108ad1878"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `imag_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L394)

<a id="api-5bd70cff454dc"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `real_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L380)

<a id="api-3e82bb86900aa"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `real_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L187)

<a id="api-cb7767bdf851c"></a> **`TensorForEach`**（`::TensorEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `real_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L380)

<a id="api-de293d97166ce"></a> **`TensorForEach`**（`::TensorFind`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `view.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L603)

<a id="api-42b3b04acbae6"></a> **`TensorForEach`**（`::TensorFind`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `view.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L410)

<a id="api-f918b080d4d48"></a> **`TensorForEach`**（`::TensorFind`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `view.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L603)

<a id="api-f3c2e99fda742"></a> **`TensorForEach`**（`::TensorGreatestError`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L329)

<a id="api-4d10debf39328"></a> **`TensorForEach`**（`::TensorGreatestError`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L329)

<a id="api-ba92aee4b9c81"></a> **`TensorForEach`**（`::TensorMRE`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L304)

<a id="api-d3fdeef521e2b"></a> **`TensorForEach`**（`::TensorMRE`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L304)

<a id="api-fdb8711b5dc83"></a> **`TensorForEach`**（`::TensorMSE`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L279)

<a id="api-0c52d74515d19"></a> **`TensorForEach`**（`::TensorMSE`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L279)

<a id="api-f8e4caa937090"></a> **`TensorForEach`**（`::TensorModulus`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L318)

<a id="api-fb395e1959201"></a> **`TensorForEach`**（`::TensorModulus`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L318)

<a id="api-9d8933a67e314"></a> **`TensorForEach`**（`::TensorMul`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L225)

<a id="api-90fd0f6398d45"></a> **`TensorForEach`**（`::TensorMul`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L225)

<a id="api-e029d7a3be5a3"></a> **`TensorForEach`**（`::TensorNotEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L492)

<a id="api-af3b6199557f4"></a> **`TensorForEach`**（`::TensorNotEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L299)

<a id="api-5d300e7caea4b"></a> **`TensorForEach`**（`::TensorNotEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L492)

<a id="api-4ee0fcd3bfa4d"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L421)

<a id="api-aecf81418b630"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L228)

<a id="api-4cce65582b300"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L421)

<a id="api-7598ba0a26630"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `imag_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L467)

<a id="api-4eb16ecbe22bc"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `imag_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L274)

<a id="api-116b4971d6100"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `imag_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L467)

<a id="api-ca07cbdab9c45"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `real_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L451)

<a id="api-0b75a87ce4861"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `real_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L258)

<a id="api-cfda7427b2a9d"></a> **`TensorForEach`**（`::TensorRelativelyEquals`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `lhs.extent()`, `real_func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L451)

<a id="api-f7fee8d4d31a2"></a> **`TensorForEach`**（`::TensorSub`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L176)

<a id="api-99b3e069946a1"></a> **`TensorForEach`**（`::TensorSub`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L176)

<a id="api-3e79af9683761"></a> **`TensorHash`**（`::CreateCachedConv2dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L691)

<a id="api-c34adbf197cd9"></a> **`TensorHash`**（`::CreateCachedConv2dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L691)

<a id="api-a0594d3532dec"></a> **`TensorHash`**（`::CreateCachedConv2dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L692)

<a id="api-5f57a1bb7e7ef"></a> **`TensorHash`**（`::CreateCachedConv2dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L692)

<a id="api-13e1aa5857a31"></a> **`TensorHash`**（`::CreateCachedConv2dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L693)

<a id="api-29c78d358c5dd"></a> **`TensorHash`**（`::CreateCachedConv2dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L693)

<a id="api-c772c56dcefa3"></a> **`TensorHash`**（`::CreateCachedConv2dWithBroadcastTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L743)

<a id="api-49321164f9d7c"></a> **`TensorHash`**（`::CreateCachedConv2dWithBroadcastTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L743)

<a id="api-4012b31c425ab"></a> **`TensorHash`**（`::CreateCachedConv2dWithBroadcastTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L744)

<a id="api-350890e4916b7"></a> **`TensorHash`**（`::CreateCachedConv2dWithBroadcastTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L744)

<a id="api-d999afff0bf01"></a> **`TensorHash`**（`::CreateCachedConv2dWithBroadcastTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L745)

<a id="api-a4b958a4c7eb6"></a> **`TensorHash`**（`::CreateCachedConv2dWithBroadcastTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L745)

<a id="api-d31612779ee6d"></a> **`TensorHash`**（`::CreateCachedConv2dWithReductionTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L795)

<a id="api-9cfea9e85e8c6"></a> **`TensorHash`**（`::CreateCachedConv2dWithReductionTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L795)

<a id="api-758a56a0a1fb2"></a> **`TensorHash`**（`::CreateCachedConv2dWithReductionTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L796)

<a id="api-7cef05d651bcc"></a> **`TensorHash`**（`::CreateCachedConv2dWithReductionTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L796)

<a id="api-6a5b73f445990"></a> **`TensorHash`**（`::CreateCachedConv2dWithReductionTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L797)

<a id="api-7f1801b076243"></a> **`TensorHash`**（`::CreateCachedConv2dWithReductionTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L797)

<a id="api-fecdd7fd28c77"></a> **`TensorHash`**（`::CreateCachedConv3dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L846)

<a id="api-1f370cea497ce"></a> **`TensorHash`**（`::CreateCachedConv3dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L846)

<a id="api-b85172a8784a5"></a> **`TensorHash`**（`::CreateCachedConv3dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L847)

<a id="api-60107d059534b"></a> **`TensorHash`**（`::CreateCachedConv3dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L847)

<a id="api-2a3e03dc82786"></a> **`TensorHash`**（`::CreateCachedConv3dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L848)

<a id="api-498857fd140cb"></a> **`TensorHash`**（`::CreateCachedConv3dTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L848)

<a id="api-86495844f2e6d"></a> **`TensorHash`**（`::CreateCachedConvNd3xTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L896)

<a id="api-b2c511f473804"></a> **`TensorHash`**（`::CreateCachedConvNd3xTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L896)

<a id="api-5e4a8b2447d3e"></a> **`TensorHash`**（`::CreateCachedConvNd3xTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L897)

<a id="api-ac51252636b3e"></a> **`TensorHash`**（`::CreateCachedConvNd3xTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L897)

<a id="api-429805a135169"></a> **`TensorHash`**（`::CreateCachedConvNd3xTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L898)

<a id="api-10c9ea7262123"></a> **`TensorHash`**（`::CreateCachedConvNd3xTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L898)

<a id="api-5eb8fedeb6efa"></a> **`TensorHash`**（`::CreateCachedGemmTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L638)

<a id="api-9b74f9ceda7e8"></a> **`TensorHash`**（`::CreateCachedGemmTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `A`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L638)

<a id="api-3059883a10f8b"></a> **`TensorHash`**（`::CreateCachedGemmTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L639)

<a id="api-f69e9fb790c46"></a> **`TensorHash`**（`::CreateCachedGemmTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `B`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L639)

<a id="api-e2b902529e087"></a> **`TensorHash`**（`::CreateCachedGemmTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L640)

<a id="api-dd374f8f719ba"></a> **`TensorHash`**（`::CreateCachedGemmTestKey`）。根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志。实参 `C`, `crc_hash`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L640)

<a id="api-b1c2d2158e673"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L196)

<a id="api-16037fafe03d7"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L197)

<a id="api-d865ec64bd429"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L198)

<a id="api-e4bd18303a8d9"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L196)

<a id="api-e0928aae60d94"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L197)

<a id="api-7d1041144ed8a"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L198)

<a id="api-2c1885bbd9ff7"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L207)

<a id="api-ca6c01493eeb9"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L208)

<a id="api-6aa95649d9c07"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L209)

<a id="api-be0270c787e9d"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L207)

<a id="api-5f01c44fc1741"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L208)

<a id="api-86f92fcc48990"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L209)

<a id="api-c5392b98ab6e1"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_ldc`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L220)

<a id="api-89d251e627e37"></a> **`eq_gemm_size`**（`Conv2dOperationProfiler::Conv2dProblem::eq_gemm_ldc`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv2d_operation_profiler.h#L220)

<a id="api-0a0cf5c72b2f4"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L197)

<a id="api-a8c1965582d6f"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L198)

<a id="api-445e51fe140de"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L199)

<a id="api-d2ccf1df51629"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L197)

<a id="api-22c6d018a3edf"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L198)

<a id="api-10e7d2f8d0b94"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_lda`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L199)

<a id="api-ec40723f2f281"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L208)

<a id="api-58389f8af06ef"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L209)

<a id="api-acfde27ff2a03"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L210)

<a id="api-a2e4f5a6a9ed2"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L208)

<a id="api-e5cd97047b0c9"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L209)

<a id="api-07f59a5a9e76a"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_ldb`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L210)

<a id="api-f2e464af71949"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_ldc`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L221)

<a id="api-65b7cd9959a69"></a> **`eq_gemm_size`**（`Conv3dOperationProfiler::Conv3dProblem::eq_gemm_ldc`）。把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定。实参 `conv_kind`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/conv3d_operation_profiler.h#L221)

<a id="api-11b7eb5cef27c"></a> **`get_cutlass_status`**（`::checkCudnnErr`）。读取/转换 CUTLASS 的操作状态，正确性、时长及硬件选择仍需相应证据。实参 `cudnn_status`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/cudnn_helpers.cpp#L73)

<a id="api-687b3da26ed07"></a> **`get_cutlass_status`**（`::checkCudnnErr`）。读取/转换 CUTLASS 的操作状态，正确性、时长及硬件选择仍需相应证据。实参 `cudnn_status`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cudnn_helpers.cpp#L73)

[返回cutlass 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
