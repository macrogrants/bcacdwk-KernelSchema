# SM100 gemm · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_SS_SPARSE`

<a id="gate-458c3f1a64c34f35"></a> `M` 必须等于 `128`。 [cutlass@f3fde583 第 1162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1162)

## mma_sm100_umma · `SM100_MMA_S8_2x1SM_SS`

<a id="gate-b0d74ced2cc94e38"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 837 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L837)

<a id="gate-025b953ca6701da5"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 641 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L641)

<a id="gate-5d4f82afaf4036fb"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 836 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L836)

<a id="gate-7117e35efadba961"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 640 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L640)

## mma_sm100_umma · `SM100_MMA_S8_2x1SM_SS_SPARSE`

<a id="gate-34d1545953159b51"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 919 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L919)

<a id="gate-5efad7484ae9c8bc"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 918 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L918)

## mma_sm100_umma · `SM100_MMA_S8_2x1SM_TS`

<a id="gate-35faf6b77634a3e7"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 878 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L878)

<a id="gate-5d758d9e6c973a7a"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 682 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L682)

<a id="gate-dcceacbf436de0b8"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 877 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L877)

<a id="gate-7ae8f6011b832d4b"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 681 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L681)

<a id="gate-a6a867d6aed90aaf"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 879 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L879)

<a id="gate-0080fedd25a0a5ae"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 683 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L683)

## mma_sm100_umma · `SM100_MMA_S8_SS`

<a id="gate-a349db82612ad178"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 715 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L715)

<a id="gate-92dbd9b18d075a0d"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 560 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L560)

<a id="gate-d95f8e228ff38516"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@f3fde583 第 716 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L716)

<a id="gate-3526ece03902d403"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 561 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L561)

<a id="gate-2190bb4955eec5f7"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 714 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L714)

<a id="gate-7ba38d4642efad7f"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 559 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L559)

## mma_sm100_umma · `SM100_MMA_S8_SS_SPARSE`

<a id="gate-3a633822992a2d60"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 796 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L796)

<a id="gate-128a70e1ffa00abd"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@f3fde583 第 797 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L797)

<a id="gate-f3caf9e382cbd5a6"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 795 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L795)

## mma_sm100_umma · `SM100_MMA_S8_TS`

<a id="gate-501fa0f57d87ebce"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 755 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L755)

<a id="gate-ef19f784ce6b9eec"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 600 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L600)

<a id="gate-47fba55e0a89d99c"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@f3fde583 第 756 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L756)

<a id="gate-093da9bf9f4ea1b7"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 601 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L601)

<a id="gate-01d25ca647c77829"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 757 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L757)

<a id="gate-e569d150b8a7e61e"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 602 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L602)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_SS`

<a id="gate-6344eaf5be7727db"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 385 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L385)

<a id="gate-9b4b4f69673441db"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 312 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L312)

<a id="gate-b5018dfb76bed6c7"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 384 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L384)

<a id="gate-4fff5b48d33635c5"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 311 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L311)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_SS_SPARSE`

<a id="gate-aeaf62c6a5f5931e"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 633 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L633)

<a id="gate-d8807ee96f7bac17"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 632 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L632)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_TS`

<a id="gate-f84490f4c5b35f90"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 466 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L466)

<a id="gate-a1ceab5510c35d9d"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 393 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L393)

<a id="gate-cf01103810f5434b"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 465 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L465)

<a id="gate-fa2952c2e368f3c8"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 392 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L392)

<a id="gate-6c2718bb4ceb212c"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 467 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L467)

<a id="gate-e94526b2f8042dc8"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 394 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L394)

## mma_sm100_umma · `SM100_MMA_TF32_SS`

<a id="gate-74450aab3a40e211"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 52 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L52)

<a id="gate-a380f7fd6e5df04c"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 49 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L49)

<a id="gate-721d7a9ba4a4ba59"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 48 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L48)

<a id="gate-bf8671d3c368d4ee"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 51 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L51)

## mma_sm100_umma · `SM100_MMA_TF32_SS_SPARSE`

<a id="gate-85e4437ac0a8ee91"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 303 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L303)

<a id="gate-a42db5a2ebd58657"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L302)

## mma_sm100_umma · `SM100_MMA_TF32_TS`

<a id="gate-e840547876925850"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L130)

<a id="gate-6179b9afca2517aa"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@df18f5e4 第 137 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L137)

<a id="gate-0882bc4d2ebdeaa6"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L129)

<a id="gate-ae874a07df999aae"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 136 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L136)

<a id="gate-7d31e2958f3ddaee"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@f3fde583 第 134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L134)

<a id="gate-f853884425d7c885"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L141)

## mma_sm100_umma · `SM103_MXF4_ULTRA_2x1SM_SS_VS`

<a id="gate-be2d33ee84a06e75"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [cutlass@f3fde583 第 1715 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1715)

<a id="gate-ce70bc5be8244357"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1714 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1714)

<a id="gate-24a7cc00a0fc3e08"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 1713 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1713)

## mma_sm100_umma · `SM103_MXF4_ULTRA_SS_VS`

<a id="gate-53cd88aa5ce69c3b"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [cutlass@f3fde583 第 1646 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1646)

<a id="gate-7e494678af86258f"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 1645 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1645)

<a id="gate-3098df4aac83f352"></a> `M` 必须等于 `128`。 [cutlass@f3fde583 第 1644 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1644)

## mma_traits_sm100 · `::SmemDescriptor make_umma_desc`

<a id="gate-14b1fa01e01f55aa"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`LAYOUT_TYPE` 必须不同于 `UMMA::LayoutType::SWIZZLE_128B_BASE32B`。 [cutlass@f3fde583 第 282 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L282)

<a id="gate-77a87770fe84ddf3"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`LAYOUT_TYPE` 必须不同于 `UMMA::LayoutType::SWIZZLE_128B_BASE32B`。 [cutlass@df18f5e4 第 251 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L251)

<a id="gate-6e6b417c81718878"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `UMMA::Major::MN`）；（`MajorMode` 必须不同于 `UMMA::Major::K`）。 [cutlass@f3fde583 第 305 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L305)

<a id="gate-f99617e04a4d6187"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `UMMA::Major::MN`）；（`MajorMode` 必须不同于 `UMMA::Major::K`）。 [cutlass@df18f5e4 第 275 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L275)

<a id="gate-0c12d45de2aaa6b8"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L210)

<a id="gate-4c3d3dfd4d0e02e7"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@df18f5e4 第 174 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L174)

<a id="gate-4df407e845219daa"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@f3fde583 第 255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L255)

<a id="gate-8d19e425a45cb3fa"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@f3fde583 第 290 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L290)

<a id="gate-69a0978590cda784"></a> `TEngine` 必须满足共享内存条件。 [cutlass@f3fde583 第 209 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L209)

<a id="gate-7c988ff455e8a4da"></a> `TEngine` 必须满足共享内存条件。 [cutlass@df18f5e4 第 173 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L173)

<a id="gate-6936fe5b62d88260"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`rank<0>(canonical_layout)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L223)

<a id="gate-a33f20068abd0478"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`rank<0>(canonical_layout)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 259 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L259)

<a id="gate-621fbb84e1ff0554"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`rank<1>(canonical_layout)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 224 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L224)

<a id="gate-3a732598a435c8ae"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`rank<1>(canonical_layout)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 260 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L260)

<a id="gate-acb53eb44b73e1b4"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 283 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L283)

<a id="gate-e1a8e6b71ad291b1"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 252 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L252)

<a id="gate-44b47a550e47c90b"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@f3fde583 第 259 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L259)

<a id="gate-c52427517b78ee6c"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@f3fde583 第 294 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L294)

<a id="gate-2b63ff30e804ac63"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@df18f5e4 第 228 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L228)

<a id="gate-35a4a2c83d26caa4"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@df18f5e4 第 264 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L264)

<a id="gate-98aa1cd24a51844c"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@f3fde583 第 262 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L262)

<a id="gate-41d0e0249fbccaa5"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@f3fde583 第 297 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L297)

<a id="gate-9f1614ce967130cb"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@df18f5e4 第 231 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L231)

<a id="gate-e1faa929ff0e6527"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@df18f5e4 第 267 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L267)

## mma_traits_sm100 · `::get_utccp_smem_desc_tensor`

<a id="gate-a870d59a408c1bee"></a> 同时满足：（`VecLayout::rank` 必须等于 `2`）；（`shape<1>(VecLayout{})` 必须等于 `1`）。 [cutlass@f3fde583 第 402 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L402)

<a id="gate-c5ec9ea713fa3365"></a> 同时满足：（`VecLayout::rank` 必须等于 `2`）；（`shape<1>(VecLayout{})` 必须等于 `1`）。 [cutlass@df18f5e4 第 372 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L372)

<a id="gate-dbaae5d84cf68b93"></a> `TEngine` 必须满足共享内存条件。 [cutlass@f3fde583 第 403 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L403)

<a id="gate-e70f932f55b96393"></a> `TEngine` 必须满足共享内存条件。 [cutlass@df18f5e4 第 373 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L373)

<a id="gate-a4472003cf884a06"></a> `VecLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 404 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L404)

<a id="gate-bf0735268a9aa72c"></a> `VecLayout` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 374 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L374)

## mma_traits_sm100 · `::layout_type`

<a id="gate-25b09c883d05856f"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L144)

<a id="gate-b10bffaa042cc6aa"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@df18f5e4 第 108 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L108)

<a id="gate-a3cba449d69732fe"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L152)

<a id="gate-839bd273bd133a4b"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@df18f5e4 第 116 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L116)

<a id="gate-6fd68a3f05bf428e"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支` 生效时，`M` 必须等于 `5`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L156)

<a id="gate-3ebbae661b014635"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支` 生效时，`M` 必须等于 `5`。 [cutlass@df18f5e4 第 120 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L120)

<a id="gate-95fcf2ff2dac657c"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L153)

<a id="gate-54ebbf3bd1b7c3f4"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@df18f5e4 第 117 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L117)

<a id="gate-50d67ec11bac9577"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L142)

<a id="gate-1cdb36682b93eef1"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@df18f5e4 第 106 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L106)

<a id="gate-a631fd801cf750bb"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L133)

<a id="gate-b2cf05c2367b628b"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 97 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L97)

## mma_traits_sm100 · `::mma_unpack`

<a id="gate-2b5ada384c898220"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2683 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2683)

<a id="gate-59c373530617676b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2856 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2856)

<a id="gate-d60f0ca14d10137e"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3101)

<a id="gate-78c86d2a5c9cd971"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3429 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3429)

<a id="gate-0108708e477a9998"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3622 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3622)

<a id="gate-5fbed6e626f54e90"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3817 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3817)

<a id="gate-724b9c36a4563929"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3903 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3903)

<a id="gate-625b66d2e99ec3c3"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2122)

<a id="gate-776cafbb981d2a9b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2349 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2349)

<a id="gate-8fdd5361321fb98a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2684 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2684)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
