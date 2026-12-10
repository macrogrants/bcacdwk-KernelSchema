# PORTABLE gemm · 编译时的形状与类型条件（10）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## gemm · `::gemm`

<a id="gate-efc176849f74451a"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 281 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L281)

<a id="gate-5d4f5900a1bbfde3"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 406 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L406)

<a id="gate-4e642ac49bb72f3f"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 479 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L479)

<a id="gate-dfbf12acc00a2770"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@e8ecfad7 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L281)

<a id="gate-9ddfebbf2f191699"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@e8ecfad7 第 406 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L406)

<a id="gate-1ec69a9db61c1fa9"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@e8ecfad7 第 480 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L480)

<a id="gate-c88e2ce2616517a8"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@f3fde583 第 281 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L281)

<a id="gate-77df66d1fdca988e"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@f3fde583 第 406 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L406)

<a id="gate-9a0c0b5b7fc52270"></a> `A 的 mode 1 长度` 必须等于 `C 的 mode 1 长度`。 [cutlass@f3fde583 第 480 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L480)

<a id="gate-f042a59717989405"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 282 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L282)

<a id="gate-8a9802bf6476cc36"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 407 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L407)

<a id="gate-e948593ab0431996"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 480 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L480)

<a id="gate-0fe1605b28ff6c8b"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cutlass@e8ecfad7 第 282 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L282)

<a id="gate-6b1b88cee62f4671"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cutlass@e8ecfad7 第 407 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L407)

<a id="gate-17a9271214cd711c"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cutlass@e8ecfad7 第 481 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L481)

<a id="gate-ff21e53a12dc7149"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cutlass@f3fde583 第 282 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L282)

<a id="gate-3a964008e7623f36"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cutlass@f3fde583 第 407 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L407)

<a id="gate-2f572793e6d871ee"></a> `B 的 mode 1 长度` 必须等于 `C 的 mode 2 长度`。 [cutlass@f3fde583 第 481 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L481)

<a id="gate-d7d551014f0f0a86"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cute-gemm@37f3a01e 第 523 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L523)

<a id="gate-d3fd626fc56f8958"></a> `size<1>(typename MMA_Atom<MMA>::LayoutA_TV{})` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 253 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L253)

<a id="gate-ffe13e430863cf66"></a> `size<1>(typename MMA_Atom<MMA>::LayoutA_TV{})` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 452 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L452)

<a id="gate-12e25c8e7265e739"></a> `size<1>(typename MMA_Atom<MMA>::LayoutA_TV{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 253 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L253)

<a id="gate-d5820ec917eacc43"></a> `size<1>(typename MMA_Atom<MMA>::LayoutA_TV{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 452 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L452)

<a id="gate-eede638060544824"></a> `size<1>(typename MMA_Atom<MMA>::LayoutA_TV{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 253 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L253)

<a id="gate-250a6530ff21cbe5"></a> `size<1>(typename MMA_Atom<MMA>::LayoutA_TV{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 452 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L452)

<a id="gate-3965817d4665e05c"></a> `size<1>(typename MMA_Atom<MMA>::LayoutB_TV{})` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 254 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L254)

<a id="gate-0cf83a11b123a0ec"></a> `size<1>(typename MMA_Atom<MMA>::LayoutB_TV{})` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 453 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L453)

<a id="gate-76b798492cc14eaa"></a> `size<1>(typename MMA_Atom<MMA>::LayoutB_TV{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 254 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L254)

<a id="gate-c831436eae11e3fc"></a> `size<1>(typename MMA_Atom<MMA>::LayoutB_TV{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L453)

<a id="gate-1423f52f17dfd2c3"></a> `size<1>(typename MMA_Atom<MMA>::LayoutB_TV{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 254 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L254)

<a id="gate-3d3c4383e23f8df2"></a> `size<1>(typename MMA_Atom<MMA>::LayoutB_TV{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 453 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L453)

<a id="gate-c3002b05037a8e52"></a> `size<1>(typename MMA_Atom<MMA>::LayoutC_TV{})` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 252 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L252)

<a id="gate-b0e68af08f3cacb4"></a> `size<1>(typename MMA_Atom<MMA>::LayoutC_TV{})` 必须等于 `Int<1>{}`。 [cute-gemm@37f3a01e 第 451 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L451)

<a id="gate-b8b3c761e57876e1"></a> `size<1>(typename MMA_Atom<MMA>::LayoutC_TV{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L252)

<a id="gate-0c11ca43ea0439c6"></a> `size<1>(typename MMA_Atom<MMA>::LayoutC_TV{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L451)

<a id="gate-4fe0e7048d4651cc"></a> `size<1>(typename MMA_Atom<MMA>::LayoutC_TV{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 252 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L252)

<a id="gate-cafdb075a6a5857a"></a> `size<1>(typename MMA_Atom<MMA>::LayoutC_TV{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 451 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L451)

<a id="gate-c2b11e6a248b08c8"></a> `A 的 mode 2 长度` 必须等于 `B 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 408 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L408)

<a id="gate-4f6eece9fa8d5fcb"></a> `A 的 mode 2 长度` 必须等于 `B 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 481 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L481)

<a id="gate-da78ebf3f2fbda53"></a> `A 的 mode 2 长度` 必须等于 `B 的 mode 2 长度`。 [cutlass@e8ecfad7 第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L408)

<a id="gate-96ccc0996a6ebddd"></a> `A 的 mode 2 长度` 必须等于 `B 的 mode 2 长度`。 [cutlass@e8ecfad7 第 482 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L482)

<a id="gate-eb1406b18ca3cb72"></a> `A 的 mode 2 长度` 必须等于 `B 的 mode 2 长度`。 [cutlass@f3fde583 第 408 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L408)

<a id="gate-7c7c653ed13e8b61"></a> `A 的 mode 2 长度` 必须等于 `B 的 mode 2 长度`。 [cutlass@f3fde583 第 482 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/gemm.hpp#L482)

## gemm · `Gemm`

<a id="gate-d4fd1a1122f8be19"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L183)

<a id="gate-2f5b2119a2683a95"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L198)

<a id="gate-fd01b9638792b415"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L222)

<a id="gate-38fb77105f0d2255"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 238 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L238)

<a id="gate-32bd4c61f50fea02"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 270 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L270)

<a id="gate-28180bc44ad530ad"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L285)

<a id="gate-905666014a87552c"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 309 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L309)

<a id="gate-eda4338dff46dd7d"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 325 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L325)

<a id="gate-669baddd1327249c"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 426 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L426)

<a id="gate-e6bbf6488ddff411"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 441 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L441)

<a id="gate-222926eb84f0cab5"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L183)

<a id="gate-b6d2271d0e96cb93"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 198 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L198)

<a id="gate-99715bbf43e65e7f"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 222 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L222)

<a id="gate-234aa981ac1f33c4"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 238 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L238)

<a id="gate-0d5c41659fe8fc5d"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 270 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L270)

<a id="gate-aeb565d2227a064a"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 285 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L285)

<a id="gate-0893013a63efbc81"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 309 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L309)

<a id="gate-a22354d7de4f1ade"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 325 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L325)

<a id="gate-cdfc7659d468e6ad"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 426 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L426)

<a id="gate-a276829cf645fd24"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 441 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L441)

## gemm · `Gemm<ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, ScalarType, AccumulatorType, arch::OpXorPopc>::operator()`

<a id="gate-6a69c0fe1339fcc2"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L263)

<a id="gate-3911423059bc7c71"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 278 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L278)

<a id="gate-4150cb855f142e76"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 263 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L263)

<a id="gate-19b22725fc7bc546"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 278 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L278)

## gemm · `Gemm<ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, ScalarType, ComputeType, arch::OpAndPopc>::operator()`

<a id="gate-a26217b8d3f91728"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 387 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L387)

<a id="gate-67264f08e4f37ebf"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 402 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L402)

<a id="gate-818b993f660c8b53"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 387 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L387)

<a id="gate-1a2a98c46abfefc9"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 402 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L402)

## gemm · `Gemm<ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, ScalarType, ComputeType, arch::OpMultiplyAdd>::operator()`

<a id="gate-e6c9b46764e3f38d"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L231)

<a id="gate-8222792844e5f73a"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L246)

<a id="gate-78308f8b3865c705"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 231 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L231)

<a id="gate-1113f3d6084fe48a"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 246 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L246)

## gemm · `Gemm<ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, ScalarType, ComputeType, arch::OpXorPopc>::operator()`

<a id="gate-0e1ca14e52530215"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L350)

<a id="gate-03c6ef29fdbf12b2"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 365 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm.h#L365)

<a id="gate-b97a0fa3958781c2"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 350 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L350)

<a id="gate-0c34db17b6a7738c"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm.h#L365)

## gemm_blockwise · `GemmBlockwise`

<a id="gate-4876202e0ec4ea80"></a> `ThreadblockShape::kK` 可被 `WarpShape::kK` 整除。 [cutlass@e8ecfad7 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_blockwise.h#L204)

<a id="gate-4491c25a5a959cdb"></a> `ThreadblockShape::kK` 必须等于 `kScaleBlockSize`。 [cutlass@e8ecfad7 第 278 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L278)

<a id="gate-82da9bf6719b5471"></a> `ElementScale`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L284)

<a id="gate-6f8deb6de387cfbc"></a> `LayoutScale`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L281)

<a id="gate-7d4a4edbc98b2a50"></a> `kScaleBlockSize` 必须等于 `128`。 [cutlass@e8ecfad7 第 276 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_blockwise.h#L276)

## gemm_complex · `::GemmComplex`

<a id="gate-75fbedb5f3386d2f"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm_complex.h#L93)

<a id="gate-5abe25edf25d893d"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm_complex.h#L228)

<a id="gate-79d60267d0e2afbe"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm_complex.h#L91)

<a id="gate-bc7f0846d6b0da8b"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm_complex.h#L93)

<a id="gate-c8dcaa66f6d94637"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm_complex.h#L223)

<a id="gate-e0a02837ca733c0e"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm_complex.h#L91)

<a id="gate-f271c7ed24cd6381"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 93 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/gemm_complex.h#L93)

<a id="gate-62a2e20e31441871"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 228 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/gemm_complex.h#L228)

<a id="gate-fa948176c5ab0b6d"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 91 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/gemm_complex.h#L91)

## gemm_configs · `::get_tile_shape`

<a id="gate-9f630d8f527ae617"></a> `Shape_MNK` 必须不同于 `TileShape::Undefined`。 [flashinfer@0cb2bc9b 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm_configs.h#L230)

## gemm_coord · `::to_gemm_coord`

<a id="gate-f831e126fdbe5a18"></a> `tuple 的秩` 最大为 `4`。 [cute-gemm@37f3a01e 第 50 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm_coord.hpp#L50)

<a id="gate-d3ff4b8c73073de5"></a> `tuple 的秩` 最大为 `4`。 [cutlass@e8ecfad7 第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm_coord.hpp#L50)

<a id="gate-bb56c345ef8fb517"></a> `tuple 的秩` 最大为 `4`。 [cutlass@f3fde583 第 50 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm_coord.hpp#L50)

## gemm_operation_3x · `GemmUniversal3xOperation`

<a id="gate-24801821b8543ed1"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/gemm_operation_3x.hpp#L177)

<a id="gate-4251134026acd119"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/gemm_operation_3x.hpp#L177)

<a id="gate-b237989abbb96711"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@71275920 第 177 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/gemm_operation_3x.hpp#L177)

<a id="gate-229c1921b8b47f8c"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@df18f5e4 第 178 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/gemm_operation_3x.hpp#L178)

## gemm_permute · `::permute_host_impl`

<a id="gate-66b87c6576e1f1c8"></a> `Layout::kRank` 必须等于 `Coord::kRank`。 [cutlass@e8ecfad7 第 296 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L296)

<a id="gate-d3d6a3ecb9cb41ba"></a> `Layout::kRank` 必须等于 `Coord::kRank`。 [cutlass@f3fde583 第 296 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L296)

## gemm_planar_complex · `::GemmPlanarComplex`

<a id="gate-9bc75881093820f8"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm_planar_complex.h#L231)

<a id="gate-329fe138f5ff90ac"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gemm_planar_complex.h#L84)

<a id="gate-d0e7a552600f16b7"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 231 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm_planar_complex.h#L231)

<a id="gate-b6541564bb6f599c"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gemm_planar_complex.h#L84)

## gemm_sparse_universal · `GemmSparseUniversal`

<a id="gate-1bdb36121811980b"></a> `LayoutC_`、`layout::RowMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_universal.h#L151)

<a id="gate-71446a30b0ffc29d"></a> `LayoutC_`、`layout::RowMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_universal.h#L151)

## gemm_sparse_universal_with_absmax · `GemmSparseUniversalWithAbsmax`

<a id="gate-8227b49112e4fdea"></a> `LayoutC_`、`layout::RowMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_universal_with_absmax.h#L142)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
