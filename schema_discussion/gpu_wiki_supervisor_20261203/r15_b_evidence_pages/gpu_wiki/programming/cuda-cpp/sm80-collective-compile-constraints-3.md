# SM80 collective · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm80_mma_multistage · `::operator()`

<a id="gate-454c7eb534aaecce"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 596 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L596)

<a id="gate-62f7ccd7d5414682"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@df18f5e4 第 240 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L240)

<a id="gate-9184dd68f8970057"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@df18f5e4 第 597 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L597)

<a id="gate-e28b55e3d2947487"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 238 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L238)

<a id="gate-2a81b3efbe4ebeb2"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 583 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L583)

<a id="gate-877954a2167f53ac"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@e8ecfad7 第 240 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L240)

<a id="gate-6e6d4e66ec9ea449"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@e8ecfad7 第 597 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L597)

<a id="gate-6a51a6d846e9cf80"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@f3fde583 第 240 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L240)

<a id="gate-fa27eea23b21fecf"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@f3fde583 第 597 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L597)

<a id="gate-886ba28824d41cff"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@df18f5e4 第 241 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L241)

<a id="gate-a305dcff653f1ca9"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 1 长度`。 [cutlass@df18f5e4 第 598 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L598)

<a id="gate-213da4b1a19b70e0"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 239 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L239)

<a id="gate-b8bbc6f9d95c6c62"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cute-gemm@37f3a01e 第 584 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L584)

<a id="gate-dc8ad4197e252d59"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L241)

<a id="gate-3a2f4ac078f920d8"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 598 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L598)

<a id="gate-23e642d8e33c08ec"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L241)

<a id="gate-5c74db05b6c495d4"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 598 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L598)

<a id="gate-7b34781e6434a8af"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@df18f5e4 第 242 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L242)

<a id="gate-8ef728b33065ba0c"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@df18f5e4 第 599 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L599)

<a id="gate-e9237926263445be"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 240 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L240)

<a id="gate-e0f7c422bd9b7f49"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 585 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L585)

<a id="gate-3ba4225ef2ce3b93"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@e8ecfad7 第 242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L242)

<a id="gate-04e516fea98858fa"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@e8ecfad7 第 599 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L599)

<a id="gate-c9e483ae5b88064c"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@f3fde583 第 242 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L242)

<a id="gate-70ca8a20b26af100"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@f3fde583 第 599 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L599)

<a id="gate-0c178ac85c461a5a"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@df18f5e4 第 243 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L243)

<a id="gate-85f62265245de8f1"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `src_accum 的 mode 2 长度`。 [cutlass@df18f5e4 第 600 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L600)

<a id="gate-7acc94a3048789c9"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 253 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L253)

<a id="gate-527bbc88f0d21cb9"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 596 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L596)

<a id="gate-c51703285eeb8b0a"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L255)

<a id="gate-88dddb22402c5739"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 610 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L610)

<a id="gate-57716812a7910eed"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L255)

<a id="gate-f6600199e208def0"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 610 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L610)

<a id="gate-56a38da4156e2e93"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 256 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L256)

<a id="gate-f389e4a48eca8cfa"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 611 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L611)

<a id="gate-10b758a564f9c92f"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 260 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L260)

<a id="gate-a824de4107e743ae"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cute-gemm@37f3a01e 第 603 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L603)

<a id="gate-b7e249157c7e30eb"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L262)

<a id="gate-b3e37162944bd258"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 617 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L617)

<a id="gate-4d3a3245c4f2821d"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 262 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L262)

<a id="gate-6064098767e5aff2"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 617 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L617)

<a id="gate-3a2731c19dd0df9a"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 263 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L263)

<a id="gate-8e716b83deacfa6b"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 618 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L618)

<a id="gate-34bda9dacfee7288"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cute-gemm@37f3a01e 第 241 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L241)

<a id="gate-01e73cce6809f444"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cute-gemm@37f3a01e 第 586 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L586)

<a id="gate-770098b3e82b8f61"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L243)

<a id="gate-350602b55acad51c"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 600 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L600)

<a id="gate-61025c789059253d"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@f3fde583 第 243 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L243)

<a id="gate-5258259d971cadbf"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@f3fde583 第 600 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L600)

<a id="gate-b548cd42ca69fda6"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@df18f5e4 第 244 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L244)

<a id="gate-dc5399bb700b489a"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [cutlass@df18f5e4 第 601 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L601)

<a id="gate-82988dd806de5eb8"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 254 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L254)

<a id="gate-aaf3b745f506e883"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 597 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L597)

<a id="gate-e2fdf3bb46429522"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L256)

<a id="gate-959b8fcf0a559aad"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 611 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L611)

<a id="gate-b4453394278aa884"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 256 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L256)

<a id="gate-1dd024b436a24d5d"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 611 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L611)

<a id="gate-16c55e1b71439bf2"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 257 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L257)

<a id="gate-0704a00f38e8e2ad"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 612 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L612)

<a id="gate-0cb091a68857ab6c"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 261 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L261)

<a id="gate-3d298a8d3478fec1"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 604 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L604)

<a id="gate-4062a25d1538ec3f"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L263)

<a id="gate-e91a83dc952fc2a6"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 618 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L618)

<a id="gate-afc5b94898051762"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 263 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L263)

<a id="gate-bf9595a088c91533"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 618 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L618)

<a id="gate-fa3d211f0abf29f1"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 264 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L264)

<a id="gate-325269aaa2c19bd0"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrB_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 619 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L619)

## sm80_mma_multistage · `CollectiveMma`

<a id="gate-63bc8a5cb26c1c8f"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 105 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L105)

<a id="gate-fd990918ab3ba6f4"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 396 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L396)

<a id="gate-998e2b7d13626188"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L107)

<a id="gate-1d51237252a0de42"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L410)

<a id="gate-9aea3b0ba97fcbad"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L107)

<a id="gate-3ad1e043b337d83e"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L410)

<a id="gate-bbafcc7cd2c46c15"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 108 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L108)

<a id="gate-5f7791afc9b1321e"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 411 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L411)

<a id="gate-76bd6c539ff1eccc"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 109 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L109)

<a id="gate-3a6ce84a7207faba"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 400 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L400)

<a id="gate-31270e515c2e7258"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L111)

<a id="gate-53908bc34fbe13cd"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 414 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L414)

<a id="gate-7da072a2810a1e6b"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L111)

<a id="gate-ea99897f1faeec24"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 414 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L414)

<a id="gate-c83bba5867533c22"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 112 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L112)

<a id="gate-ccebc3fe9eac5847"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 415 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L415)

<a id="gate-a9cb2f4d5197c6a8"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 106 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L106)

<a id="gate-ee9740610a9df26c"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 397 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L397)

<a id="gate-db4134ca61be15c7"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L108)

<a id="gate-8a4e956886c54ad0"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L411)

<a id="gate-64c18cff05971306"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L108)

<a id="gate-376bb3a3e5c09b70"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 411 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L411)

<a id="gate-d0023ba2a69ad21e"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 109 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L109)

<a id="gate-9288d1b48f7eb4d8"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 412 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L412)

<a id="gate-b67662970bd6dcd7"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 110 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L110)

<a id="gate-bee4efa31a7a861c"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 401 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L401)

<a id="gate-801cb858be4a5da2"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L112)

<a id="gate-1e481be7a94daa3a"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L415)

<a id="gate-48d2a36717e1e040"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L112)

<a id="gate-23b2e9b135c700c7"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 415 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L415)

<a id="gate-cdff96d3b095757a"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 113 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L113)

<a id="gate-af88ff493c09a840"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 416 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L416)

<a id="gate-cbf65289b50a6ad1"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cute-gemm@37f3a01e 第 119 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L119)

<a id="gate-b6082ef9f07b4838"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cute-gemm@37f3a01e 第 410 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L410)

<a id="gate-3571cee2afe5949f"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L121)

<a id="gate-a3ece338dab5ce5d"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L424)

<a id="gate-44dd911a260d1afb"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L121)

<a id="gate-da8acdd9181ede7f"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 424 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L424)

<a id="gate-e67e6e6b7b40bb86"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L122)

<a id="gate-22b858a0cef21290"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 425 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L425)

<a id="gate-6eb5b138b3e611b4"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 104 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L104)

<a id="gate-7ba13c7770db3c4e"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 395 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L395)

<a id="gate-b0da0659a7a15b2b"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L106)

[返回SM80 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
