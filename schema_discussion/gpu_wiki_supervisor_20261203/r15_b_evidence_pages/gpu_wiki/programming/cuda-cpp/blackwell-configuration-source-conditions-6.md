# BLACKWELL · 内核配置如何取值（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d555b4da60364"></a> `ExampleRunner`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L246)

<a id="rule-51f661571f287"></a> `ExampleRunner`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L246)

<a id="rule-ac1e79c493bc2"></a> `ExampleRunner`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L246)

<a id="rule-9b3b59e832348"></a> `ExampleRunner`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L253)

<a id="rule-a234bdd7df3e9"></a> `ExampleRunner`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L252)

<a id="rule-406475c40be15"></a> `ExampleRunner`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L252)

<a id="rule-e9c8bd836bc5c"></a> `ExampleRunner`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L252)

<a id="rule-4baf94a3827bc"></a> `ExampleRunner`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L197)

<a id="rule-a6ab90247b10d"></a> `ExampleRunner`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L197)

<a id="rule-053814d8723bd"></a> `ExampleRunner`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L197)

<a id="rule-7f3bc8b3c2abb"></a> `ExampleRunner`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L197)

<a id="rule-c69c4ac26d0be"></a> `ExampleRunner`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L198)

<a id="rule-5db7f216baff8"></a> `ExampleRunner`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L197)

<a id="rule-20c4c625fbc10"></a> `ExampleRunner`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L197)

<a id="rule-78678b46be8ba"></a> `ExampleRunner`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L197)

<a id="rule-01d2c657ed0c3"></a> `ExampleRunner`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L248)

<a id="rule-2c48223c92306"></a> `ExampleRunner`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L247)

<a id="rule-87d1dea2b2293"></a> `ExampleRunner`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L247)

<a id="rule-3194e41e96ac0"></a> `ExampleRunner`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L247)

<a id="rule-7abc68ff2fb5f"></a> `ExampleRunner`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L254)

<a id="rule-7de6e25e8a724"></a> `ExampleRunner`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L253)

<a id="rule-3e8e4a99a03c7"></a> `ExampleRunner`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L253)

<a id="rule-9d21983172315"></a> `ExampleRunner`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L253)

<a id="rule-87f8d5741a173"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L249)

<a id="rule-96c0cb6475d0a"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L248)

<a id="rule-1c21709c79174"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L248)

<a id="rule-464b0dd0b2c5d"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L248)

<a id="rule-2c15859af502e"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L255)

<a id="rule-d702d029c6628"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L254)

<a id="rule-edb74fd5175e2"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L254)

<a id="rule-4ba049400d917"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L254)

<a id="rule-ab601992caffe"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L198)

<a id="rule-dd80494b5a551"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L198)

<a id="rule-1156c29b1b701"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L198)

<a id="rule-cd6f24c5fa325"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L198)

<a id="rule-644408790ae58"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L199)

<a id="rule-82e657fde090b"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L198)

<a id="rule-a24928e20f2f2"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L198)

<a id="rule-b9e53deb2f20a"></a> `ExampleRunner`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L198)

<a id="rule-13b4304482cd9"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L250)

<a id="rule-23cc4458b067a"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L249)

<a id="rule-7b10b3cfccd2d"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L249)

<a id="rule-6b9022362f219"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L249)

<a id="rule-1931ffda66597"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L256)

<a id="rule-07518cf08c464"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L255)

<a id="rule-ed680b10454ae"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L255)

<a id="rule-7bc1413be486d"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L255)

<a id="rule-bb377421e56ea"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L199)

<a id="rule-a9da5d0cf5ad6"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L199)

<a id="rule-efac42ce583ae"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L199)

<a id="rule-220fcc0f6bdf7"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L199)

<a id="rule-ee2aed54abde2"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L200)

<a id="rule-e4d57b2b208ed"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L199)

<a id="rule-c11b1981de6a3"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L199)

<a id="rule-5f2ec0c7ec39b"></a> `ExampleRunner`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L199)

<a id="rule-1d3c52b04a2c4"></a> `ExampleRunner`。tile 配置 `TileM` 取 `cute::is_base_of_v<cutlass::gemm::KernelSchedule2Sm, MainloopScheduleType> ? 256 : 128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L244)

<a id="rule-31e339b3ff4bb"></a> `ExampleRunner`。tile 配置 `TileM` 取 `cute::is_base_of_v<cutlass::gemm::KernelSchedule2Sm, MainloopScheduleType> ? 256 : 128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L250)

<a id="rule-a9371fee17eb0"></a> `ExampleRunner`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L309)

<a id="rule-a9dc010aa2a3e"></a> `ExampleRunner`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L308)

<a id="rule-ad79e21a856eb"></a> `ExampleRunner`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L308)

<a id="rule-a8a898f696ad9"></a> `ExampleRunner`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L310)

<a id="rule-def0884fc4905"></a> `ExampleRunner`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L314)

<a id="rule-b5c977fbe7288"></a> `ExampleRunner`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L313)

<a id="rule-e7bb8e8f835f8"></a> `ExampleRunner`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L313)

<a id="rule-f5cfbec396bd6"></a> `ExampleRunner`。缩放项 `IsBlockScaleSupported` 取 `FusionOp::IsBlockScaleSupported`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L313)

<a id="rule-a38fc6c8eb1a0"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L191)

<a id="rule-85866a35af6ac"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L195)

<a id="rule-c741cb852dd63"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L195)

<a id="rule-f6de62bff7551"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L192)

<a id="rule-3146cec11f4c6"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L196)

<a id="rule-8b530a37d9bcb"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L196)

<a id="rule-18e2e45bad861"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L193)

<a id="rule-1abd43777f9bd"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L197)

<a id="rule-f32d04c9c074b"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L197)

<a id="rule-975fc51a003a6"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L194)

<a id="rule-7aaf9f672e921"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L198)

<a id="rule-492e381d64431"></a> `ExampleRunner`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L198)

<a id="rule-b890c3c04de7f"></a> `FmhaKernelBwdConvert`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L70)

<a id="rule-6f184c3741fce"></a> `FmhaKernelBwdConvert`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L70)

<a id="rule-6019262b22c4c"></a> `FmhaKernelBwdConvert`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L70)

<a id="rule-690b7a55437d8"></a> `FmhaKernelBwdConvert`。块配置 `kBlockSeq` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L74)

<a id="rule-6f66052a25a7d"></a> `FmhaKernelBwdConvert`。块配置 `kBlockSeq` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L74)

<a id="rule-f2954ecf38d2f"></a> `FmhaKernelBwdConvert`。块配置 `kBlockSeq` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L74)

<a id="rule-f6781bb33bb03"></a> `FmhaKernelBwdConvert`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L71)

<a id="rule-5a482638435c2"></a> `FmhaKernelBwdConvert`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L71)

<a id="rule-91d0a075e78d6"></a> `FmhaKernelBwdConvert`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L71)

<a id="rule-ac974ac897e39"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsD` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L81)

<a id="rule-e6a6cfd0543d9"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsD` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L81)

<a id="rule-42054101a1a95"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsD` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L81)

<a id="rule-89991e44f8d5e"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsSeq` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L82)

<a id="rule-b21221f870bca"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsSeq` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L82)

<a id="rule-bf9659655c4fe"></a> `FmhaKernelBwdConvert`。线程数 `kNumThreadsSeq` 取 `MaxThreadsPerBlock / kNumThreadsD`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_convert.hpp#L82)

<a id="rule-519eee0c4a229"></a> `FmhaKernelBwdSumOdO`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L71)

<a id="rule-c41047cf502b1"></a> `FmhaKernelBwdSumOdO`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L71)

<a id="rule-0d91aa1acfd06"></a> `FmhaKernelBwdSumOdO`。块配置 `kBlockQ` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L80)

<a id="rule-de2daa409cd60"></a> `FmhaKernelBwdSumOdO`。块配置 `kBlockQ` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L80)

<a id="rule-55cc7f521a80b"></a> `FmhaKernelBwdSumOdO`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L72)

<a id="rule-23dfc0da16e87"></a> `FmhaKernelBwdSumOdO`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L72)

<a id="rule-9b13c88349182"></a> `FmhaKernelBwdSumOdO`。线程数 `kNumThreadsD` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L82)

<a id="rule-79ac6fdf28057"></a> `FmhaKernelBwdSumOdO`。线程数 `kNumThreadsD` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L82)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
