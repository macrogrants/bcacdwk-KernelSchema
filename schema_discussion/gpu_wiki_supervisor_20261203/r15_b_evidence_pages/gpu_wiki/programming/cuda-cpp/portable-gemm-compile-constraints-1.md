# PORTABLE gemm · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## 91_fp4_gemv · `::run_fp4_gemv_device`

<a id="gate-1be1eea2a8aa693e"></a> `kVectorSize` 必须等于 `ThreadShape::kM`。 [cutlass@f3fde583 第 823 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L823)

## 91_fp4_gemv · `TestbedGemvFp4SFDBase`

<a id="gate-2ebabc2b7ede6c20"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L160)

<a id="gate-222376fb1e8dc210"></a> `ElementCompute`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L174)

<a id="gate-0ed24d0e4bb29449"></a> `LayoutA`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 154 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L154)

<a id="gate-79e13d172a5825be"></a> `LayoutC`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L163)

<a id="gate-8a5831e6f8d6b8d6"></a> `LayoutD`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L166)

<a id="gate-9dd80a36cdccb086"></a> `LayoutSFD`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 169 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L169)

<a id="gate-724048b945f6dc9b"></a> `cutlass::sizeof_bits<ElementSFA>::value` 必须等于 `8`。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L155)

<a id="gate-1d21cfbc4b366f5c"></a> `cutlass::sizeof_bits<ElementSFB>::value` 必须等于 `8`。 [cutlass@f3fde583 第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L161)

<a id="gate-06abcfa153f0baa5"></a> `kVectorSize` 必须等于 `16`。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L177)

## alignment · `::is_byte_aligned`

<a id="gate-79652abf3d15bc61"></a> 同时满足：（`N` 必须大于 `0`）；（`(N & (N - 1))` 必须等于 `0`）。 [cute-gemm@37f3a01e 第 47 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/alignment.hpp#L47)

<a id="gate-c7c834fa1fd3559d"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@f3fde583 第 47 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/alignment.hpp#L47)

## arithmetic_tuple · `::ArithmeticTuple<T...> operator+`

<a id="gate-38ab7afb8b298a8c"></a> `u` 必须等于 `0`。 [cutlass@f3fde583 第 158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/arithmetic_tuple.hpp#L158)

## arithmetic_tuple · `::ArithmeticTuple<T...> operator-`

<a id="gate-21be4a21c25b4731"></a> `u` 必须等于 `0`。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/arithmetic_tuple.hpp#L174)

## arithmetic_tuple · `::ArithmeticTuple<U...> operator+`

<a id="gate-7c0c6b0544fd1ccc"></a> `t` 必须等于 `0`。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/arithmetic_tuple.hpp#L150)

## arithmetic_tuple · `::ArithmeticTuple<U...> operator-`

<a id="gate-0567359727d125e2"></a> `t` 必须等于 `0`。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/arithmetic_tuple.hpp#L166)

## arithmetic_tuple · `::as_arithmetic_tuple`

<a id="gate-0b937b41539bec55"></a> `M` 必须大于 `N`。 [cute-gemm@37f3a01e 第 294 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/arithmetic_tuple.hpp#L294)

<a id="gate-c5d9922792e3e1b6"></a> `M` 最小为 `sizeof...(T)`。 [cute-gemm@37f3a01e 第 313 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/arithmetic_tuple.hpp#L313)

## arithmetic_tuple · `::operator+`

<a id="gate-e2f9ebfec0417059"></a> `t` 必须等于 `0`。 [cute-gemm@37f3a01e 第 131 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/arithmetic_tuple.hpp#L131)

<a id="gate-dba8bc3824bdc6e9"></a> `t` 必须等于 `0`。 [cute-gemm@37f3a01e 第 456 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/arithmetic_tuple.hpp#L456)

<a id="gate-d699113beb194ea8"></a> 当 `条件分支 (sizeof...(Ms) == 0)，前项的 else 分支` 生效时，`t` 必须等于 `0`。 [cutlass@f3fde583 第 440 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/arithmetic_tuple.hpp#L440)

<a id="gate-11e4adbb1cef5dc8"></a> `t` 必须等于 `0`。 [cutlass@df18f5e4 第 155 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/arithmetic_tuple.hpp#L155)

<a id="gate-e025e177d0247719"></a> `t` 必须等于 `0`。 [cutlass@df18f5e4 第 453 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/arithmetic_tuple.hpp#L453)

<a id="gate-38fdd12a19ac92fd"></a> `u` 必须等于 `0`。 [cute-gemm@37f3a01e 第 139 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/arithmetic_tuple.hpp#L139)

<a id="gate-de7fef73286bce2e"></a> `u` 必须等于 `0`。 [cute-gemm@37f3a01e 第 464 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/arithmetic_tuple.hpp#L464)

<a id="gate-c0dfbd4e14b15932"></a> 当 `条件分支 (sizeof...(Ns) == 0)，前项的 else 分支` 生效时，`u` 必须等于 `0`。 [cutlass@f3fde583 第 453 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/arithmetic_tuple.hpp#L453)

<a id="gate-e1c9efb602a5858f"></a> `u` 必须等于 `0`。 [cutlass@df18f5e4 第 163 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/arithmetic_tuple.hpp#L163)

<a id="gate-831b97a20878229e"></a> `u` 必须等于 `0`。 [cutlass@df18f5e4 第 461 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/arithmetic_tuple.hpp#L461)

## arithmetic_tuple · `::operator-`

<a id="gate-d86e6f4635ef50f2"></a> `t` 必须等于 `0`。 [cutlass@df18f5e4 第 171 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/arithmetic_tuple.hpp#L171)

<a id="gate-3fe5226edcb613c7"></a> `u` 必须等于 `0`。 [cutlass@df18f5e4 第 179 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/arithmetic_tuple.hpp#L179)

## array · `::get`

<a id="gate-ae5b874308bf7e54"></a> `I` 必须小于 `N`。 [cute-gemm@37f3a01e 第 408 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array.hpp#L408)

<a id="gate-e4fa36d7306a3b9a"></a> `I` 必须小于 `N`。 [cute-gemm@37f3a01e 第 416 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array.hpp#L416)

<a id="gate-38665444740ac94b"></a> `I` 必须小于 `N`。 [cute-gemm@37f3a01e 第 424 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array.hpp#L424)

<a id="gate-dad17ff0bdaea6b6"></a> `I` 必须小于 `N`。 [cutlass@f3fde583 第 408 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array.hpp#L408)

<a id="gate-9e88a451b4f80869"></a> `I` 必须小于 `N`。 [cutlass@f3fde583 第 416 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array.hpp#L416)

<a id="gate-0cad630395982467"></a> `I` 必须小于 `N`。 [cutlass@f3fde583 第 424 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array.hpp#L424)

<a id="gate-6d666834a4d01879"></a> `I` 必须小于 `N`。 [cutlass@df18f5e4 第 408 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array.hpp#L408)

<a id="gate-4ca0cd4cafddba15"></a> `I` 必须小于 `N`。 [cutlass@df18f5e4 第 416 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array.hpp#L416)

<a id="gate-23b1d23e8b2ba3ad"></a> `I` 必须小于 `N`。 [cutlass@df18f5e4 第 424 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array.hpp#L424)

## array_subbyte · `::get`

<a id="gate-30b04548e2cef45c"></a> `I` 必须小于 `N`。 [cute-gemm@37f3a01e 第 548 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L548)

<a id="gate-f571359e965db6d6"></a> `I` 必须小于 `N`。 [cute-gemm@37f3a01e 第 556 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L556)

<a id="gate-9f7170a3819c934b"></a> `I` 必须小于 `N`。 [cute-gemm@37f3a01e 第 564 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L564)

<a id="gate-f6793d46b555a7fb"></a> `I` 必须小于 `N`。 [cutlass@f3fde583 第 572 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L572)

<a id="gate-24acde6bb6ae0a7c"></a> `I` 必须小于 `N`。 [cutlass@f3fde583 第 580 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L580)

<a id="gate-02bee54ccff5f6e9"></a> `I` 必须小于 `N`。 [cutlass@f3fde583 第 588 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L588)

<a id="gate-abb9c67f7e10cddd"></a> `I` 必须小于 `N`。 [cutlass@df18f5e4 第 572 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L572)

<a id="gate-189baa6fcca6ae38"></a> `I` 必须小于 `N`。 [cutlass@df18f5e4 第 580 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L580)

<a id="gate-2f7d26a0d11691fb"></a> `I` 必须小于 `N`。 [cutlass@df18f5e4 第 588 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L588)

## array_subbyte · `array_subbyte`

<a id="gate-9bf36a23136f7291"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 360 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L360)

<a id="gate-f222dd44bbf8a6f0"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@f3fde583 第 404 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L404)

<a id="gate-cc0db522f4fb9e6e"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@df18f5e4 第 404 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L404)

## array_subbyte · `subbyte_iterator`

<a id="gate-ceea9edf455cefdc"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cute-gemm@37f3a01e 第 206 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L206)

<a id="gate-b114da0ba66d66d7"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@f3fde583 第 227 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L227)

<a id="gate-6489c04eebe00476"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@df18f5e4 第 227 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L227)

<a id="gate-706248463d032698"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 204 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L204)

<a id="gate-3f675811631dd0a7"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@f3fde583 第 225 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L225)

<a id="gate-4d696a5de2490792"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@df18f5e4 第 225 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L225)

## array_subbyte · `subbyte_reference`

<a id="gate-bd7313db09ef7c68"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cute-gemm@37f3a01e 第 84 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L84)

<a id="gate-94408c5a25f036c0"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L75)

<a id="gate-10854eb20cb5bd36"></a> `sizeof_bits_v<element_type>` 最大为 `sizeof_bits_v<storage_type>`。 [cutlass@df18f5e4 第 75 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L75)

<a id="gate-44d8d2c91cb85071"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 82 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L82)

<a id="gate-11cbdf11f49b54cf"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@f3fde583 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L73)

<a id="gate-cc872c60526e207c"></a> `sizeof_bits_v<storage_type>` 可被 `8` 整除。 [cutlass@df18f5e4 第 73 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L73)

## array_subbyte · `subbyte_reference::enable_if_t<!is_const_v<T_>, subbyte_reference&> operator=`

<a id="gate-9f3fb33eaaa220bf"></a> `T_`、`element_type` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 127 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L127)

<a id="gate-a04345059870792f"></a> `T_`、`element_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L128)

<a id="gate-f9f1e5c84a9690f6"></a> `T_`、`element_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L128)

## b2b_conv2d_run · `B2bNonFusedConv2dRun`

<a id="gate-c7275df7089075da"></a> `kConvolutionalOperator` 必须等于 `Conv2d1::kConvolutionalOperator`。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L78)

## b2b_implicit_gemm_convolution · `B2bImplicitGemmConvolution`

<a id="gate-4be755800e40b461"></a> `B2bMma::IteratorA0::kConvDim` 必须等于 `B2bMma::IteratorB0::kConvDim`。 [cutlass@e8ecfad7 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L122)

<a id="gate-e3520b8bf50bde6d"></a> `B2bMma::IteratorA0::kConvDim` 必须等于 `B2bMma::IteratorB0::kConvDim`。 [cutlass@f3fde583 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L122)

## b2b_implicit_gemm_multistage · `B2bImplicitGemmMultistage::Detail::copy_tiles_and_advance_0`

<a id="gate-4a11edb61bf50603"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L176)

<a id="gate-81a91e9ea0187e2a"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L176)

<a id="gate-2c5644db7a17b416"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L179)

<a id="gate-d76ef30cd2ac55fa"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L179)

## b2b_implicit_gemm_multistage_smem_accumulator · `B2bImplicitGemmMultistageSmemAccumulator::Detail::copy_tiles_and_advance_0`

<a id="gate-072685f223bb1c7a"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@e8ecfad7 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L186)

<a id="gate-df71bc7e36fc9a58"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@f3fde583 第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L186)

<a id="gate-64de1b365d3dbac3"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L189)

<a id="gate-2b57880df7982090"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L189)

## b2b_implicit_gemm_pipelined · `B2bImplicitGemmPipelined::operator()`

<a id="gate-5058dfcd6ec175b1"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L200)

<a id="gate-be391591937f6574"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L200)

## b2b_implicit_gemm_pipelined_smem_accumulator · `B2bImplicitGemmPipelinedSmemAccumulator::operator()`

<a id="gate-eae8b569dbaae654"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L196)

<a id="gate-95588885c7aa0188"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L196)

## b2b_interleaved_conv2d_run · `B2bInterleavedNonFusedConv2dRun`

<a id="gate-258fcf1f11d75470"></a> `kConvolutionalOperator` 必须等于 `Conv2d1::kConvolutionalOperator`。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L79)

## b2b_mma_multistage · `B2bMmaMultistage::Detail::copy_tiles_and_advance_0`

<a id="gate-b76cda2e331e1406"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@f3fde583 第 204 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L204)

<a id="gate-c3deff075bcacd6b"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L207)

## b2b_mma_multistage_smem_accumulator · `B2bMmaMultistageSmemAccumulator::Detail::copy_tiles_and_advance_0`

<a id="gate-ebd2d328c00fdca1"></a> `Base::kWarpGemmIterations0` 必须大于 `1`。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L210)

<a id="gate-59ed6d6733299bbe"></a> `Base::kWarpGemmIterations1` 必须大于 `1`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L213)

## b2b_mma_pipelined · `B2bMmaPipelined::operator()`

<a id="gate-5f37e34ab2dd3ecf"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L207)

<a id="gate-98e93b288b23d70a"></a> `Base::kStages` 必须等于 `2`。 [cutlass@df18f5e4 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L207)

## b2b_mma_pipelined_smem_accumulator · `B2bMmaPipelinedSmemAccumulator::operator()`

<a id="gate-e80d48f391340324"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 204 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L204)

<a id="gate-7ae6a019e22006ec"></a> `Base::kStages` 必须等于 `2`。 [cutlass@df18f5e4 第 204 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L204)

## barrier · `NamedBarrierManager`

<a id="gate-f7a44eaee098c0b6"></a> `MaxNumNamedBarriers + Offset` 最大为 `arch::NamedBarrier::HardwareMaxNumNamedBarriers`。 [cute-gemm@37f3a01e 第 232 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L232)

<a id="gate-0312c2fb0f6bffeb"></a> `MaxNumNamedBarriers + Offset` 最大为 `arch::NamedBarrier::HardwareMaxNumNamedBarriers`。 [cutlass@f3fde583 第 232 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L232)

<a id="gate-776fe37e1028361a"></a> `MaxNumNamedBarriers` 最大为 `arch::NamedBarrier::HardwareMaxNumNamedBarriers`。 [cute-gemm@37f3a01e 第 231 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L231)

<a id="gate-d30f04c2f6ae1a8a"></a> `MaxNumNamedBarriers` 最大为 `arch::NamedBarrier::HardwareMaxNumNamedBarriers`。 [cutlass@f3fde583 第 231 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L231)

## bfloat16 · `bfloat16_t::bfloat16_t`

<a id="gate-fef14cf1d71a0ae3"></a> 同时满足：（`T` 必须满足整型条件）；（`T 的字节数` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 95 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/bfloat16.h#L95)

<a id="gate-2295a35789d812b6"></a> 同时满足：（`T` 必须满足整型条件）；（`T 的字节数` 必须等于 `4`）。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/bfloat16.h#L85)

## bit_field · `bit_field`

<a id="gate-8ae9867091703147"></a> 同时满足：（`0` 必须小于 `NumBits`）；（`NumBits` 最大为 `64`）。 [cute-gemm@37f3a01e 第 50 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/bit_field.hpp#L50)

<a id="gate-cf08a7ad5fa96584"></a> 同时满足：（`0` 必须小于 `NumBits`）；（`NumBits` 最大为 `64`）。 [cutlass@f3fde583 第 50 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/bit_field.hpp#L50)

<a id="gate-10f15ba7500830e8"></a> 以下任选一项：（`OtherValueType 的字节数` 必须等于 `value_type 的字节数`）；（`OtherValueType`、`dummy_type` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 63 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/bit_field.hpp#L63)

<a id="gate-037b7579fe28d11d"></a> 以下任选一项：（`OtherValueType 的字节数` 必须等于 `value_type 的字节数`）；（`OtherValueType`、`dummy_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 63 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/bit_field.hpp#L63)

## block_scaled_gemm_operation_3x · `BlockScaledGemmUniversal3xOperation`

<a id="gate-bccc766e80509166"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/block_scaled_gemm_operation_3x.hpp#L88)

<a id="gate-0214724a71ff7e76"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@df18f5e4 第 88 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/block_scaled_gemm_operation_3x.hpp#L88)

## block_scaled_gemm_operation_3x · `BlockScaledGemmUniversal3xOperation::update_arguments_`

<a id="gate-7eef7b6451620d3b"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@f3fde583 第 269 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/block_scaled_gemm_operation_3x.hpp#L269)

<a id="gate-3e943a95cc241b0b"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@df18f5e4 第 269 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/block_scaled_gemm_operation_3x.hpp#L269)

## block_scaled_gemm_operation_3x · `BlockScaledGemmUniversal3xOperationBase`

<a id="gate-919bd963503a7029"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/block_scaled_gemm_operation_3x.hpp#L90)

<a id="gate-5c1bcd2c66766ec7"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@71275920 第 90 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/block_scaled_gemm_operation_3x.hpp#L90)

## block_scaled_gemm_operation_3x · `BlockScaledGemmUniversal3xOperationBase::update_arguments_base`

<a id="gate-6180f154f52de47e"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/block_scaled_gemm_operation_3x.hpp#L231)

<a id="gate-0ad76f6c004cb297"></a> 当 `条件分支 (IsRuntimeDataType)` 生效时，`RuntimeDataTypeA`、`RuntimeDataTypeB` 必须满足“类型相同”。 [cutlass@71275920 第 231 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/block_scaled_gemm_operation_3x.hpp#L231)

## blockwise_gemm_operation_3x · `BlockwiseGemmUniversal3xOperation`

<a id="gate-a75730ae7fc3fe70"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/blockwise_gemm_operation_3x.hpp#L78)

<a id="gate-4fdbf194860eed63"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/blockwise_gemm_operation_3x.hpp#L78)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
