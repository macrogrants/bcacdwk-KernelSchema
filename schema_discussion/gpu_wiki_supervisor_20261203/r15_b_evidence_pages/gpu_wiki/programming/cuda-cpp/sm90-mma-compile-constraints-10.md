# SM90 mma · 编译时的形状与类型条件（10）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm90_gmma · `::layout_type`

<a id="gate-d75bc5c870fe54f3"></a> `S` 必须等于 `3`。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L143)

<a id="gate-2bd3a917ca224977"></a> `S` 必须等于 `3`。 [cutlass@71275920 第 143 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L143)

<a id="gate-fb3dfd84176cd6b7"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L133)

<a id="gate-386cbd43db6322c8"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@71275920 第 133 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L133)

## mma_traits_sm90_gmma · `::mma_unpack`

<a id="gate-905728f2f47d2645"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 399 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L399)

<a id="gate-0e8b2a1fea939b94"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 399 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L399)

<a id="gate-690cf5fd6b2f12fd"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 400 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L400)

<a id="gate-19be1df9f028acdf"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 400 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L400)

<a id="gate-27b790cc1c236a1f"></a> `TC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 401 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L401)

<a id="gate-4fb600c8d9b159d5"></a> `TC` 必须满足寄存器存储条件。 [cutlass@71275920 第 401 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L401)

<a id="gate-0a05c59adce6b28a"></a> `TD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L398)

<a id="gate-30e6548f4833ffd1"></a> `TD` 必须满足寄存器存储条件。 [cutlass@71275920 第 398 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L398)

<a id="gate-0b28d12512895406"></a> `DLayout`、`CLayout` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L410)

<a id="gate-2b48b71b0412a701"></a> `DLayout`、`CLayout` 必须满足“类型相同”。 [cutlass@71275920 第 410 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L410)

<a id="gate-d2d1161ff2371cca"></a> `typename TD::value_type`、`typename TC::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 409 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L409)

<a id="gate-ba5d133e49f9d8b7"></a> `typename TD::value_type`、`typename TC::value_type` 必须满足“类型相同”。 [cutlass@71275920 第 409 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L409)

<a id="gate-fd3e6ad156f3a254"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@e8ecfad7 第 421 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L421)

<a id="gate-25054e870c1b6e07"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@71275920 第 421 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L421)

<a id="gate-04584d37b6811e12"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@e8ecfad7 第 422 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L422)

<a id="gate-b7b1d5f4b3264fd6"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@71275920 第 422 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L422)

<a id="gate-24e873e00417c5f2"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@e8ecfad7 第 423 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L423)

<a id="gate-a2346df7098aad98"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@71275920 第 423 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L423)

## mma_traits_sm90_gmma · `MakeTensor<SM90::GMMA::smem_desc<MajorMode>>::operator()`

<a id="gate-fe45dcdad452a9a0"></a> `TEngine` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L369)

<a id="gate-ad23b39fcb9cf449"></a> `TEngine` 必须满足共享内存条件。 [cutlass@71275920 第 369 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma.hpp#L369)

## mma_traits_sm90_gmma_sparse · `::mma_unpack`

<a id="gate-4ee54cbc3bb7cdd7"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L161)

<a id="gate-248da9cbe14b47d8"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 161 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L161)

<a id="gate-3d15c1c9b721f7f9"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L162)

<a id="gate-8b4f49eda5caa90c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 162 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L162)

<a id="gate-d36a429453ccf595"></a> `TC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L163)

<a id="gate-c1a88934cecf9d05"></a> `TC` 必须满足寄存器存储条件。 [cutlass@71275920 第 163 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L163)

<a id="gate-9f733e23b9103dad"></a> `TD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L160)

<a id="gate-172587dee60fbd5e"></a> `TD` 必须满足寄存器存储条件。 [cutlass@71275920 第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L160)

<a id="gate-64cc7a73c022bc18"></a> `DLayout`、`CLayout` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L194)

<a id="gate-d84f995f771f265f"></a> `DLayout`、`CLayout` 必须满足“类型相同”。 [cutlass@71275920 第 194 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L194)

<a id="gate-c79c0e3b9206e5e4"></a> `RegTypeD`、`void` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L192)

<a id="gate-fabb812d6e10e100"></a> `RegTypeD`、`void` 必须满足“类型相同”。 [cutlass@71275920 第 192 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L192)

<a id="gate-a0e80d6cbed680b6"></a> `typename TD::value_type`、`typename TC::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L193)

<a id="gate-a379283cfc872b3d"></a> `typename TD::value_type`、`typename TC::value_type` 必须满足“类型相同”。 [cutlass@71275920 第 193 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L193)

<a id="gate-d829465b9830cf65"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L188)

<a id="gate-baa8a469fc6fd2eb"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@71275920 第 188 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L188)

<a id="gate-37dbfaa98f9c1dd2"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L190)

<a id="gate-03b6d6dc3890c261"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@71275920 第 190 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L190)

<a id="gate-4d7febb9014567ef"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L198)

<a id="gate-a46d06ac3b8b5c57"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@71275920 第 198 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L198)

<a id="gate-c21ec1f445022ff0"></a> `size(rE)` 必须等于 `Int<RegNumE>{}`。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L189)

<a id="gate-151a17f28f3df841"></a> `size(rE)` 必须等于 `Int<RegNumE>{}`。 [cutlass@71275920 第 189 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L189)

## mma_traits_sm90_gmma_sparse · `MakeTensor<SM90::GMMA::sparse_smem_desc<MajorMode>>::operator()`

<a id="gate-c74b63b148278888"></a> `TEngine` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L116)

<a id="gate-1a2cb7c84af4de7a"></a> `TEngine` 必须满足共享内存条件。 [cutlass@71275920 第 116 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L116)

<a id="gate-ee684f5632455cff"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L117)

<a id="gate-ca53c11466e93581"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [cutlass@71275920 第 117 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L117)

## wgmma_sm90 · `::gemm_device`

<a id="gate-02d8b258209631d9"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L168)

<a id="gate-9300a4b725b41986"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@71275920 第 168 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L168)

<a id="gate-96b06eb4cd55de12"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 169 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L169)

<a id="gate-ab96d0dc2b220c2a"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@71275920 第 169 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L169)

<a id="gate-67b7d187c966ecfa"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L170)

<a id="gate-d1f9f23047e81271"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@71275920 第 170 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L170)

<a id="gate-984ae8231fee31aa"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L89)

<a id="gate-4160dcb34d7cad6d"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L89)

<a id="gate-aed3b1b2be34f2fd"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@e8ecfad7 第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L87)

<a id="gate-428e8084413f7b12"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@71275920 第 87 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L87)

<a id="gate-ef7c406e9cec65b2"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L88)

<a id="gate-333ce834db6db909"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@71275920 第 88 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L88)

<a id="gate-76ca161dc73ac0a7"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L79)

<a id="gate-f83612be75ea80bd"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 79 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L79)

<a id="gate-4d24f0ad8f3a9a00"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L80)

<a id="gate-fa375dbe2bea7db7"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L80)

<a id="gate-77b767f7f08dcfda"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L74)

<a id="gate-28a1c65905e5b058"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L74)

<a id="gate-33f513a6e9921e81"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L73)

<a id="gate-5187282b111d3913"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@71275920 第 73 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L73)

<a id="gate-b316835a439c42a9"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L76)

<a id="gate-36b24ffc71821191"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@71275920 第 76 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L76)

<a id="gate-5017ac36cf57a79b"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@e8ecfad7 第 77 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L77)

<a id="gate-686fdddf609379e9"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@71275920 第 77 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L77)

<a id="gate-245a541483227ed3"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L82)

<a id="gate-bb1511ff3af6c4a2"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L82)

<a id="gate-6d0ffbdaebed7ddf"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L83)

<a id="gate-bc02b39888cb24d8"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@71275920 第 83 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L83)

<a id="gate-17dec10b55c68b58"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L84)

<a id="gate-dad04b1d912d5ddc"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@71275920 第 84 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L84)

<a id="gate-18ee5d1db9f38acc"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L85)

<a id="gate-0eb06c5352ecc27d"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@71275920 第 85 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L85)

<a id="gate-ebf0923022654627"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L127)

<a id="gate-c378c5de7cf8c185"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@71275920 第 127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L127)

<a id="gate-d5cfcf334bc0d24c"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L129)

<a id="gate-61626b19012cfec3"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@71275920 第 129 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L129)

<a id="gate-761c097faf18fa6f"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L128)

<a id="gate-2cc954fa36257d06"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@71275920 第 128 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L128)

<a id="gate-3a91782fd5959819"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L130)

<a id="gate-97e9d5e31faaa4ef"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_sm90.cu#L130)

## wgmma_tma_sm90 · `::gemm_device`

<a id="gate-434dd7fc373732e2"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L91)

<a id="gate-3480fd235cf1609a"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@147f5673 第 91 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L91)

<a id="gate-3e0b50ebae71db38"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@71275920 第 91 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L91)

<a id="gate-eed0129beaf45e1f"></a> `SmemLayoutA` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L83)

<a id="gate-22b7f9877fef0284"></a> `SmemLayoutA` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 83 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L83)

<a id="gate-e581dae79347629d"></a> `SmemLayoutA` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 83 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L83)

<a id="gate-ad2c391049ce4511"></a> `SmemLayoutB` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L84)

<a id="gate-a2cec17e25f85242"></a> `SmemLayoutB` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 84 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L84)

<a id="gate-ce0272bd65d9f291"></a> `SmemLayoutB` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 84 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L84)

<a id="gate-797f1ce2218c03c6"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L81)

<a id="gate-5de6a4bf5525ee29"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@147f5673 第 81 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L81)

<a id="gate-f5b3e8b322579ce1"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@71275920 第 81 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L81)

<a id="gate-131d5c3e6e3fd0b7"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L80)

<a id="gate-da1fc61d549cadbe"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@147f5673 第 80 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L80)

<a id="gate-6ba08ed18f744a71"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L80)

<a id="gate-0707b5426875d254"></a> `size<0>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L86)

<a id="gate-ed0ba2c31b6b1b3b"></a> `size<0>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@147f5673 第 86 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L86)

<a id="gate-891c6f2494390fc2"></a> `size<0>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@71275920 第 86 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L86)

<a id="gate-f5125fb3ffebac92"></a> `size<0>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L87)

<a id="gate-78dc0af273718718"></a> `size<0>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@147f5673 第 87 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L87)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
