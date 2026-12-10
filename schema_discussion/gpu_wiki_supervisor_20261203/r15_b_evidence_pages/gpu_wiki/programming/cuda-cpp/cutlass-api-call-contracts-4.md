# cutlass · 按真实参数检查库调用（4）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-56584d43ef4d3"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `_1`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L304)

<a id="api-777e5170f534e"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `TP_`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L305)

<a id="api-5a2a03c6ac064"></a> **`Shape`**（`AllGather1D_TilingCD_RotatingB`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `TP_`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L305)

<a id="api-08352c57b6464"></a> **`Shape`**（`GemmGroupedArguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/include/cutlass/library/library.h#L593)

<a id="api-867bdfbba9b44"></a> **`Shape`**（`GemmGroupedArguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/include/cutlass/library/library.h#L594)

<a id="api-a3b5ea8c88652"></a> **`Shape`**（`GemmGroupedArguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/library.h#L592)

<a id="api-fe232647133d2"></a> **`Shape`**（`GemmGroupedArguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/library.h#L593)

<a id="api-8b66de300f849"></a> **`Shape`**（`GemmGroupedArguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/library.h#L593)

<a id="api-14e146ac34467"></a> **`Shape`**（`GemmGroupedArguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/library.h#L594)

<a id="api-1f8c2547eb670"></a> **`Shape`**（`GemmGroupedArguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/library.h#L529)

<a id="api-1096fa6270528"></a> **`Shape`**（`GemmGroupedArguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/library.h#L530)

<a id="api-a11a761658fd4"></a> **`Shape`**（`GemmGroupedConfiguration`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/include/cutlass/library/library.h#L555)

<a id="api-1307a3121b9e8"></a> **`Shape`**（`GemmGroupedConfiguration`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/library.h#L554)

<a id="api-8b2488c468c97"></a> **`Shape`**（`GemmGroupedConfiguration`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/library.h#L555)

<a id="api-8b6697fbf5bb6"></a> **`Shape`**（`GemmGroupedConfiguration`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/library.h#L498)

<a id="api-1586432703980"></a> **`Shape`**（`GroupedGemmOperationProfiler::GroupedGemmProblem`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L70)

<a id="api-19246d873a736"></a> **`Shape`**（`GroupedGemmOperationProfiler::GroupedGemmProblem`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L70)

<a id="api-b20cd781be6e9"></a> **`Shape`**（`GroupedGemmOperationProfiler::GroupedGemmProblem`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L70)

<a id="api-ca87abe0b082e"></a> **`Shape`**（`GroupedGemmOperationProfiler::GroupedGemmProblem`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L70)

<a id="api-8e400ffbe589b"></a> **`Shape`**（`GroupedGemmOperationProfiler::GroupedGemmProblem`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L70)

<a id="api-908325dbbd479"></a> **`Shape`**（`GroupedGemmOperationProfiler::init_arguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L210)

<a id="api-f4cbdfb9ec74d"></a> **`Shape`**（`GroupedGemmOperationProfiler::init_arguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L201)

<a id="api-eb64be7741092"></a> **`Shape`**（`GroupedGemmOperationProfiler::init_arguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L210)

<a id="api-9e4d9a81674d7"></a> **`Shape`**（`GroupedGemmOperationProfiler::init_arguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L185)

<a id="api-05e2635a85420"></a> **`Shape`**（`GroupedGemmOperationProfiler::init_arguments`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `int`, `int`, `int`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/grouped_gemm_operation_profiler.h#L210)

<a id="api-8dbb0a602acdb"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L152)

<a id="api-5beffb3973196"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L153)

<a id="api-e9e5f4a682364"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L154)

<a id="api-7921da3b5068c"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L155)

<a id="api-0625fb07d5a2f"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L156)

<a id="api-5ea50cca2d6c0"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L152)

<a id="api-9869ef6330ddf"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L153)

<a id="api-134e02339368e"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L154)

<a id="api-84164c182acbc"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L155)

<a id="api-52d656a05901f"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L156)

<a id="api-9c08511c4114a"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `_1`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L151)

<a id="api-3d5ab626a9574"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `_1`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L151)

<a id="api-5ee4fe11d20ce"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `_1`, `TP_`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L150)

<a id="api-91d8a9912d645"></a> **`Shape`**（`ReduceScatter1D_TilingA_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `_1`, `TP_`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L150)

<a id="api-fc059d9762bf5"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L173)

<a id="api-41b7d4d2cb396"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L174)

<a id="api-3286cc3c0567a"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L175)

<a id="api-c65e6fa5f2d93"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L176)

<a id="api-66cf19c5eded6"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L177)

<a id="api-02638dc6e2976"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L173)

<a id="api-5ff46ec47d258"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L174)

<a id="api-fdb51358df9f1"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L175)

<a id="api-8cc75560d44cb"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L176)

<a id="api-2c7781be4008c"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `TP_`, `TP_`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L177)

<a id="api-57f4bfc3904d1"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `TP_`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L172)

<a id="api-275a4f9bfa2f9"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `TP_`, `_1`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L172)

<a id="api-9e6900f0dc158"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `_1`, `TP_`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L171)

<a id="api-98e76803f9e1b"></a> **`Shape`**（`ReduceScatter1D_TilingB_RotatingC`）。按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断。模板选择 `_1`, `_1`, `TP_`, `_1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L171)

<a id="api-f24f2ad7d6cec"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord activation_extent`）。按构造参数次序记录四维张量坐标。实参 `{N, H, W, C}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L236)

<a id="api-1b408add43f26"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord activation_extent`）。按构造参数次序记录四维张量坐标。实参 `{N, H, W, C}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L236)

<a id="api-bbe9128e0584e"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord filter_extent`）。按构造参数次序记录四维张量坐标。实参 `{C, R, S, K / groups}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L243)

<a id="api-4aad833563846"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord filter_extent`）。按构造参数次序记录四维张量坐标。实参 `{C, R, S, K / groups}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L243)

<a id="api-665c80ba83d7d"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord filter_extent`）。按构造参数次序记录四维张量坐标。实参 `{K, R, S, C / groups}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L244)

<a id="api-63f519593109c"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord filter_extent`）。按构造参数次序记录四维张量坐标。实参 `{K, R, S, C / groups}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L244)

<a id="api-a6a4b14cc567f"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_a_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L533)

<a id="api-91a75440fb11d"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_a_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L533)

<a id="api-e27b62cd2787e"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_b_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L548)

<a id="api-19b99b01d36da"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_b_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L548)

<a id="api-e998ea91dc3d3"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_c_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L563)

<a id="api-fe585ae3ef7b6"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_c_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L563)

<a id="api-c728783ca6a20"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord output_extent`）。按构造参数次序记录四维张量坐标。实参 `{N, P, Q, K}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L251)

<a id="api-89af4ae8ecdb7"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord output_extent`）。按构造参数次序记录四维张量坐标。实参 `{N, P, Q, K}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L251)

<a id="api-1d340f7b6d6fa"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord padding`）。按构造参数次序记录四维张量坐标。实参 `{pad_h, pad_h, pad_w, pad_w}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv2d_problem_size.h#L283)

<a id="api-318060579aebe"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord padding`）。按构造参数次序记录四维张量坐标。实参 `{pad_h, pad_h, pad_w, pad_w}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv2d_problem_size.h#L283)

<a id="api-2d37a20cc36ee"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator*`）。按构造参数次序记录四维张量坐标。实参 `Base::operator*(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_coord.h#L139)

<a id="api-f3fc87b1a5932"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator*`）。按构造参数次序记录四维张量坐标。实参 `Base::operator*(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_coord.h#L139)

<a id="api-4b71426cf3e63"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator+`）。按构造参数次序记录四维张量坐标。实参 `Base::operator+(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_coord.h#L127)

<a id="api-7cd7f93ff46f6"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator+`）。按构造参数次序记录四维张量坐标。实参 `Base::operator+(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_coord.h#L127)

<a id="api-de9f33d9fc062"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator-`）。按构造参数次序记录四维张量坐标。实参 `Base::operator-(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_coord.h#L133)

<a id="api-5de7ca12c0c35"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator-`）。按构造参数次序记录四维张量坐标。实参 `Base::operator-(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_coord.h#L133)

<a id="api-5b7eb24a1ccf0"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator/`）。按构造参数次序记录四维张量坐标。实参 `Base::operator/(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_coord.h#L145)

<a id="api-d2581e737dbe8"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator/`）。按构造参数次序记录四维张量坐标。实参 `Base::operator/(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_coord.h#L145)

<a id="api-1408492468ebc"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord activation_extent`）。按构造参数次序记录五维张量坐标。实参 `{N, D, H, W, C}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L266)

<a id="api-2d0aa52b897db"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord activation_extent`）。按构造参数次序记录五维张量坐标。实参 `{N, D, H, W, C}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L266)

<a id="api-2c4a5fe653c20"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord filter_extent`）。按构造参数次序记录五维张量坐标。实参 `{C, T, R, S, K}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L273)

<a id="api-78e392ab3c39f"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord filter_extent`）。按构造参数次序记录五维张量坐标。实参 `{C, T, R, S, K}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L273)

<a id="api-fad7b42a3a21c"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord filter_extent`）。按构造参数次序记录五维张量坐标。实参 `{K, T, R, S, C}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L274)

<a id="api-22e13344c14a2"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord filter_extent`）。按构造参数次序记录五维张量坐标。实参 `{K, T, R, S, C}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L274)

<a id="api-111fb0210c4d7"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_a_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L438)

<a id="api-e1dafe03eee8b"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_a_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L438)

<a id="api-8c3bc8f310407"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_b_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L453)

<a id="api-bf19c39d576e1"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_b_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L453)

<a id="api-799fc6280cfb0"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_c_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L468)

<a id="api-86a245dabc4dc"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_c_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L468)

<a id="api-685948a86976c"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord output_extent`）。按构造参数次序记录五维张量坐标。实参 `{N, Z, P, Q, K}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/conv3d_problem_size.h#L281)

<a id="api-3ba2729ecc680"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord output_extent`）。按构造参数次序记录五维张量坐标。实参 `{N, Z, P, Q, K}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/conv3d_problem_size.h#L281)

<a id="api-cb870a5c0adc8"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator*`）。按构造参数次序记录五维张量坐标。实参 `Base::operator*(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_coord.h#L286)

<a id="api-c428f7cd7b80d"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator*`）。按构造参数次序记录五维张量坐标。实参 `Base::operator*(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_coord.h#L286)

<a id="api-ed7a8822baa86"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator+`）。按构造参数次序记录五维张量坐标。实参 `Base::operator+(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_coord.h#L274)

<a id="api-963c80b712ab3"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator+`）。按构造参数次序记录五维张量坐标。实参 `Base::operator+(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_coord.h#L274)

<a id="api-07190f2156600"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator-`）。按构造参数次序记录五维张量坐标。实参 `Base::operator-(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_coord.h#L280)

<a id="api-6555f909026f3"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator-`）。按构造参数次序记录五维张量坐标。实参 `Base::operator-(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_coord.h#L280)

<a id="api-e3662bfe81f23"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator/`）。按构造参数次序记录五维张量坐标。实参 `Base::operator/(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_coord.h#L292)

<a id="api-29f521d5b933e"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator/`）。按构造参数次序记录五维张量坐标。实参 `Base::operator/(b)`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_coord.h#L292)

<a id="api-4da81f6c4af2f"></a> **`TensorDescription`**（`::TensorArgument::TensorValueIterator::at`）。构造库 manifest 中的 tensor 描述，数据表示、内存布局及对齐与运行指针的身份分别检查。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/problem_space.cpp#L303)

<a id="api-92173eaa028b5"></a> **`TensorDescription`**（`::TensorArgument::TensorValueIterator::at`）。构造库 manifest 中的 tensor 描述，数据表示、内存布局及对齐与运行指针的身份分别检查。无显式数据实参。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/problem_space.cpp#L303)

<a id="api-daa3cb28f05df"></a> **`TensorForEach`**（`::TensorAdd`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L130)

<a id="api-37e83dce13e96"></a> **`TensorForEach`**（`::TensorAdd`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `d.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_elementwise.h#L130)

<a id="api-ff35921359d88"></a> **`TensorForEach`**（`::TensorContains`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `view.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L578)

<a id="api-52a4e20d11119"></a> **`TensorForEach`**（`::TensorContains`）。在指定 tensor/extent 范围内对逻辑坐标施用函数。实参 `view.extent()`, `func`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L385)

[返回cutlass 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
