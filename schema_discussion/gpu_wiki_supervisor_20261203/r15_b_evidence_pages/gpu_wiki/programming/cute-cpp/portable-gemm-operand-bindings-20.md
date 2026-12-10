# PORTABLE gemm · 操作数、布局与 tile 的绑定（20）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-4b11ecf59d0118ab"></a> `MultistageInterleavedTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [multistage_testbed_interleaved.h，62 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/multistage_testbed_interleaved.h#L62-L66)

<a id="binding-077ab71dac8c936d"></a> `MultistageInterleavedTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [multistage_testbed_interleaved.h，62 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/multistage_testbed_interleaved.h#L62-L66)

<a id="binding-cd54e4b433fd7c69"></a> `::TestAllGemmBasic`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，466 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L466)

<a id="binding-a71699127a341369"></a> `::TestAllGemmBasic`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，466 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed.h#L466)

<a id="binding-878bcc78f7619fd3"></a> `::TestAllGemmBasic`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，466 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed.h#L466)

<a id="binding-c01d2dbd4adb6939"></a> `::TestGemmPerf`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，582 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L582)

<a id="binding-63f03a56b8f7652c"></a> `::TestGemmPerf`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，582 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed.h#L582)

<a id="binding-950e42e15232492f"></a> `::TestGemmPerf`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，582 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed.h#L582)

<a id="binding-40d507a1a4826c8e"></a> `Testbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，68 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L68-L72)

<a id="binding-3ae07ce7957884d5"></a> `Testbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，68 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed.h#L68-L72)

<a id="binding-945b8380b0476f49"></a> `Testbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed.h，68 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed.h#L68-L72)

<a id="binding-c7f7b19463036840"></a> `::TestAllGemmComplex`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_complex.h，215 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_complex.h#L215)

<a id="binding-f9ec408789788b98"></a> `::TestAllGemmComplex`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_complex.h，215 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_complex.h#L215)

<a id="binding-85004434c5315ffe"></a> `::TestAllGemmComplex`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_complex.h，215 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_complex.h#L215)

<a id="binding-170486843bcbf46a"></a> `TestbedComplex`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_complex.h，66 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_complex.h#L66-L70)

<a id="binding-2ecb2d762133f2c9"></a> `TestbedComplex`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_complex.h，66 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_complex.h#L66-L70)

<a id="binding-5376ee7a8fa17889"></a> `TestbedComplex`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_complex.h，66 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_complex.h#L66-L70)

<a id="binding-482ce4072d53ad8c"></a> `::TestAllGemmWithBroadcast`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，637 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L637)

<a id="binding-c2872f951dc76c06"></a> `::TestAllGemmWithBroadcast`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，637 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L637)

<a id="binding-396c630395f37268"></a> `::TestAllGemmWithBroadcast`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，637 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L637)

<a id="binding-0df74efe9d0b6ec3"></a> `::TestGemmWithBroadcast`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，600 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L600)

<a id="binding-03147deed9bcaa17"></a> `::TestGemmWithBroadcast`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，600 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L600)

<a id="binding-5b5f6d9c0cc021f9"></a> `::TestGemmWithBroadcast`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，600 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L600)

<a id="binding-977492e04df66bc3"></a> `GemmWithBroadcastReferenceOp`。计算元素采用 `typename OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L67)

<a id="binding-c5ee4b88f8ce7950"></a> `GemmWithBroadcastReferenceOp`。计算元素采用 `typename OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，67 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L67)

<a id="binding-28693e93d7909703"></a> `GemmWithBroadcastReferenceOp`。计算元素采用 `typename OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，67 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L67)

<a id="binding-830b09d9933dedcc"></a> `TestbedGemmWithBroadcast`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，108 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L108-L113)

<a id="binding-55e5745ea1a4d36a"></a> `TestbedGemmWithBroadcast`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，108 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L108-L113)

<a id="binding-8b5ed464938aa0b4"></a> `TestbedGemmWithBroadcast`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，108 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L108-L113)

<a id="binding-a4e523ab94a00be7"></a> `TestbedGemmWithBroadcast::verify`。C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，358 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L358)

<a id="binding-eff1f76aab9068b8"></a> `TestbedGemmWithBroadcast::verify`。C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，358 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L358)

<a id="binding-25c6c70938be956f"></a> `TestbedGemmWithBroadcast::verify`。C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_broadcast.h，358 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_broadcast.h#L358)

<a id="binding-4da8150f94d557af"></a> `::TestGemmWithReduction`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，569 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L569)

<a id="binding-b14e49ac2d3a85ad"></a> `::TestGemmWithReduction`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，569 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L569)

<a id="binding-d8ec8b6d201ce996"></a> `::TestGemmWithReduction`。累加元素采用 `typename Gemm::ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，569 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L569)

<a id="binding-010eb4b014d48d77"></a> `GemmWithReductionReference`。累加元素采用 `typename Gemm::ElementAccumulator`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，65 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L65-L67)

<a id="binding-1e428ea255e7c759"></a> `GemmWithReductionReference`。累加元素采用 `typename Gemm::ElementAccumulator`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，65 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L65-L67)

<a id="binding-2c66136746be5840"></a> `GemmWithReductionReference`。累加元素采用 `typename Gemm::ElementAccumulator`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，65 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L65-L67)

<a id="binding-ee300cfb0e88b81a"></a> `TestbedGemmWithReduction`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，97 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L97-L100)

<a id="binding-7e578fdc61dfa067"></a> `TestbedGemmWithReduction`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，97 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L97-L100)

<a id="binding-6a184952a080b76d"></a> `TestbedGemmWithReduction`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，97 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L97-L100)

<a id="binding-3c87686c5dcfe30d"></a> `TestbedGemmWithReduction::verify`。C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，340 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L340)

<a id="binding-22359946f1a85f99"></a> `TestbedGemmWithReduction::verify`。C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，340 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L340)

<a id="binding-25e01fb3a2513451"></a> `TestbedGemmWithReduction::verify`。C 元素采用 `typename Gemm::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_gemm_with_reduction.h，340 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L340)

<a id="binding-459923abbd47c978"></a> `TestbedGrouped`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_grouped.h，72 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped.h#L72-L82)

<a id="binding-ce33b915be5c3bf6"></a> `TestbedGrouped`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Gemm::GemmKernel::Epilogue::OutputOp`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_grouped.h，72 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped.h#L72-L82)

<a id="binding-9f128188e149a3b9"></a> `TestbedGrouped`。A 元素采用 `typename Rank2K::ElementA`；累加元素采用 `typename Rank2K::ElementAccumulator`；B 元素采用 `typename Rank2K::ElementB`；C 元素采用 `typename Rank2K::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Rank2K::EpilogueOutputOp`；A 的存储布局采用 `typename Rank2K::LayoutA`；B 的存储布局采用 `typename Rank2K::LayoutB`；C 的存储布局采用 `typename Rank2K::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_grouped_rank_2k.h，73 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k.h#L73-L83)

<a id="binding-5b7c9d13f654192b"></a> `TestbedGrouped`。A 元素采用 `typename Rank2K::ElementA`；累加元素采用 `typename Rank2K::ElementAccumulator`；B 元素采用 `typename Rank2K::ElementB`；C 元素采用 `typename Rank2K::ElementC`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Rank2K::EpilogueOutputOp`；A 的存储布局采用 `typename Rank2K::LayoutA`；B 的存储布局采用 `typename Rank2K::LayoutB`；C 的存储布局采用 `typename Rank2K::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_grouped_rank_2k.h，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k.h#L73-L83)

<a id="binding-0415bc9e9c288a0e"></a> `InterleavedTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_interleaved.h，60 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L60-L64)

<a id="binding-4ab8d258184588b6"></a> `InterleavedTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_interleaved.h，60 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_interleaved.h#L60-L64)

<a id="binding-3dda1344d6e7de79"></a> `InterleavedTestbed`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::GemmKernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_interleaved.h，60 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_interleaved.h#L60-L64)

<a id="binding-bfc10f4fbd86a5b2"></a> `::TestAllGemmPlanarComplex`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_planar_complex.h，286 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_planar_complex.h#L286)

<a id="binding-b4a92bd8a699dbb2"></a> `::TestAllGemmPlanarComplex`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_planar_complex.h，286 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_planar_complex.h#L286)

<a id="binding-2ff632cac3fa2f70"></a> `::TestAllGemmPlanarComplex`。计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_planar_complex.h，286 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_planar_complex.h#L286)

<a id="binding-3cc32b0d065447d8"></a> `TestbedPlanarComplex`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_planar_complex.h，63 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_planar_complex.h#L63-L70)

<a id="binding-bd9a680068e68278"></a> `TestbedPlanarComplex`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_planar_complex.h，63 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_planar_complex.h#L63-L70)

<a id="binding-09352be7bbcd5227"></a> `TestbedPlanarComplex`。A 元素采用 `typename Gemm::ElementA`；累加元素采用 `typename Gemm::ElementAccumulator`；B 元素采用 `typename Gemm::ElementB`；C 元素采用 `typename Gemm::ElementC`；计算元素采用 `typename Gemm::EpilogueOutputOp::ElementCompute`；A 的存储布局采用 `typename Gemm::LayoutA`；B 的存储布局采用 `typename Gemm::LayoutB`；C 的存储布局采用 `typename Gemm::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [testbed_planar_complex.h，63 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_planar_complex.h#L63-L70)

<a id="binding-48d5145c0398be56"></a> `::TestAllRank2KHermitianUniversal`。累加元素采用 `typename Rank2K::ElementAccumulator`；计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，542 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L542-L543)

<a id="binding-9665e8023fdb70ba"></a> `::TestAllRank2KHermitianUniversal`。累加元素采用 `typename Rank2K::ElementAccumulator`；计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，543 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L543-L544)

<a id="binding-7a32ccccd5fc914e"></a> `::TestAllRank2KHermitianUniversal`。累加元素采用 `typename Rank2K::ElementAccumulator`；计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，542 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L542-L543)

<a id="binding-7185609798bd2d9b"></a> `::TestAllRank2KUniversal`。计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，494 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L494)

<a id="binding-4c3de3264e5421a3"></a> `::TestAllRank2KUniversal`。计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，495 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L495)

<a id="binding-174df456066fda6f"></a> `::TestAllRank2KUniversal`。计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，494 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L494)

<a id="binding-81c8a4efb7b2b80b"></a> `::TestRank2kUniversal`。计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，432 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L432)

<a id="binding-c599aa4fad631c52"></a> `::TestRank2kUniversal`。计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，433 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L433)

<a id="binding-0fcb0daaaf0bbe00"></a> `::TestRank2kUniversal`。计算元素采用 `typename Rank2K::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，432 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L432)

<a id="binding-f08c78d040616893"></a> `TestbedRank2KUniversal`。A 元素采用 `typename Rank2K::ElementA`；累加元素采用 `typename Rank2K::ElementAccumulator`；B 元素采用 `typename Rank2K::ElementB`；C 元素采用 `typename Rank2K::ElementC`；计算元素采用 `typename Rank2K::Rank2Kkernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，67 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank2k_universal.h#L67-L71)

<a id="binding-485e167e3218b067"></a> `TestbedRank2KUniversal`。A 元素采用 `typename Rank2K::ElementA`；累加元素采用 `typename Rank2K::ElementAccumulator`；B 元素采用 `typename Rank2K::ElementB`；C 元素采用 `typename Rank2K::ElementC`；计算元素采用 `typename Rank2K::Rank2Kkernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank2k_universal.h#L67-L71)

<a id="binding-2aba54c3c392adf5"></a> `TestbedRank2KUniversal`。A 元素采用 `typename Rank2K::ElementA`；累加元素采用 `typename Rank2K::ElementAccumulator`；B 元素采用 `typename Rank2K::ElementB`；C 元素采用 `typename Rank2K::ElementC`；计算元素采用 `typename Rank2K::Rank2Kkernel::Epilogue::OutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank2k_universal.h，67 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank2k_universal.h#L67-L71)

<a id="binding-9902c95af562282b"></a> `::TestAllRankKUniversal`。计算元素采用 `typename RankK::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，465 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank_k_universal.h#L465)

<a id="binding-78c7daad0a9d578b"></a> `::TestAllRankKUniversal`。计算元素采用 `typename RankK::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，465 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank_k_universal.h#L465)

<a id="binding-9817093de175f804"></a> `::TestAllRankKUniversal`。计算元素采用 `typename RankK::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，465 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank_k_universal.h#L465)

<a id="binding-c2a49cd97380bcde"></a> `::TestRank2kUniversal`。计算元素采用 `typename RankK::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，416 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_rank_k_universal.h#L416)

<a id="binding-971c5de350e4eb5b"></a> `::TestRank2kUniversal`。计算元素采用 `typename RankK::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，416 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_rank_k_universal.h#L416)

<a id="binding-1e3f1a9e5e22f44e"></a> `::TestRank2kUniversal`。计算元素采用 `typename RankK::EpilogueOutputOp::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [testbed_rank_k_universal.h，416 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_rank_k_universal.h#L416)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
