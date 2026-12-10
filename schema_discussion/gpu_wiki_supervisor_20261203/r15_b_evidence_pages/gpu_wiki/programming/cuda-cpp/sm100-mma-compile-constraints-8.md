# SM100 mma · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits`

<a id="gate-baa6fbbfa532ea2e"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3301 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3301)

<a id="gate-6787504db042f36e"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3719 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3719)

<a id="gate-54f5a904988a34a2"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3944 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3944)

<a id="gate-f6553a47fe623a7c"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4039 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4039)

<a id="gate-0a4eb4c73f444fad"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4421 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4421)

<a id="gate-c56ae0cffda236f5"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1334 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1334)

<a id="gate-cb40e8f1ebf9b278"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1409 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1409)

<a id="gate-7b84b2df21463e37"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1489 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1489)

<a id="gate-cb84a097e76fd12d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1577 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1577)

<a id="gate-ebdef944747c4205"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1920 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1920)

<a id="gate-47bb218529e3c52c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1993 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1993)

<a id="gate-db20d668ec22cb5b"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2073 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2073)

<a id="gate-8724916809b4758f"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2161 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2161)

<a id="gate-9a87b09d4ea5ff41"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2596 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2596)

<a id="gate-202724d0ee952d52"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3014 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3014)

<a id="gate-ce079de2c471fe32"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3239 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3239)

<a id="gate-ca3abe0c2b780d93"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3334 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3334)

<a id="gate-0c66ba630b3d236c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3716 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3716)

<a id="gate-108fdfa331a064ef"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1334 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1334)

<a id="gate-5f06a6cb9200b1d1"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1409 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1409)

<a id="gate-c349d3a513496516"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1489 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1489)

<a id="gate-af1350faf4c098f5"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1577 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1577)

<a id="gate-fda8c213419a4d27"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1920 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1920)

<a id="gate-3f841c451f883550"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1993 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1993)

<a id="gate-3c487c81a76b70e6"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2073 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2073)

<a id="gate-ae60f17a91915114"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2161 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2161)

<a id="gate-aeb7be1ffa280b14"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2596 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2596)

<a id="gate-50b95b6c9ef363e3"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3014 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3014)

<a id="gate-26593e5564c70f86"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3239 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3239)

<a id="gate-3050ee4b74dcee0d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3334 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3334)

<a id="gate-5f2105b91d03247f"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3716 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3716)

<a id="gate-206b06e52ee1bac2"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 1766 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1766)

<a id="gate-84c921807f1ef5ed"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 1854 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1854)

<a id="gate-291adffcbfe2849e"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 2702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2702)

<a id="gate-f6249c22a3f26406"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 2790 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2790)

<a id="gate-e664f066ce122278"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 3301 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3301)

<a id="gate-fe2ad187ef75ca92"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 3718 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3718)

<a id="gate-5c82bc874d9f40d0"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 3942 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3942)

<a id="gate-69aa8019680c0437"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 1762 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1762)

<a id="gate-6d9bf064887cdea2"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 1850 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1850)

<a id="gate-6003b3b87e54021f"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 2698 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2698)

<a id="gate-99db668f2e579f50"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 2786 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2786)

<a id="gate-e8e29e60267dc548"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 3297 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3297)

<a id="gate-3de8df4231af0a6f"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 3715 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3715)

<a id="gate-cdefbe8c92e2206d"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 3940 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3940)

<a id="gate-5bb7b97a5784adbd"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 1485 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1485)

<a id="gate-6f96cf788ca6dd4d"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 1573 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1573)

<a id="gate-d3190eda9384499d"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 2069 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2069)

<a id="gate-f35a95ad5d0dc751"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 2157 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2157)

<a id="gate-e03c312845f7f7c9"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 2592 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2592)

<a id="gate-a70af72164a7e0e8"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 3010 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3010)

<a id="gate-a10956b75dca2f2b"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 3235 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3235)

<a id="gate-ed110390056d3335"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 1485 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1485)

<a id="gate-9449835334f310af"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 1573 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1573)

<a id="gate-ee1e1829f987e0d3"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 2069 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2069)

<a id="gate-30935ebd90f5f2f0"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 2157 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2157)

<a id="gate-f6d21dbf237d306c"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 2592 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2592)

<a id="gate-d29c15ffe9d5695c"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 3010 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3010)

<a id="gate-f491ac60fc0cbcab"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 3235 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3235)

<a id="gate-33b24d2e661195de"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1509 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1509)

<a id="gate-9fb9a228cd74cdd8"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1592 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1592)

<a id="gate-5a61565e3fd553d1"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1949 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1949)

<a id="gate-a67cf6a5a763826c"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2445 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2445)

<a id="gate-0e0161e709640c01"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2528 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2528)

<a id="gate-18fae31681f57684"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2885 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2885)

<a id="gate-366cc7dc62cd0d1f"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1505 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1505)

<a id="gate-c213e79b5587d6a2"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1588 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1588)

<a id="gate-6cdb86607fb5dd2f"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1945 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1945)

<a id="gate-9dc7601c860816f0"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2441 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2441)

<a id="gate-c74b5f731663b072"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2524 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2524)

<a id="gate-83afe386bab23b8f"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2881 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2881)

<a id="gate-c5cdca836c66eee7"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1408 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1408)

<a id="gate-f7c4ed83256be773"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1992 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1992)

<a id="gate-3458d630a16347f6"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1408 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1408)

<a id="gate-82987201118dcc35"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1992 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1992)

<a id="gate-db2adadca3fdb865"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1339 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1339)

<a id="gate-7270ba2be50f6a33"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1511 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1511)

<a id="gate-0c742fd2a634d566"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1594)

<a id="gate-1f4473fd9bcafa5e"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1771 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1771)

<a id="gate-d45408876f5a927e"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1859 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1859)

<a id="gate-c186dac41ea48c4d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1951 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1951)

<a id="gate-4cb8a5c06f5d691e"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2278 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2278)

<a id="gate-a6d86cf55725d2df"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2447)

<a id="gate-54a0eae6d8c1851d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2530 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2530)

<a id="gate-fec6669769d9d7db"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2707 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2707)

<a id="gate-f92a3b778057849f"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2795 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2795)

<a id="gate-495281cc4a7d78a9"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2887 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2887)

<a id="gate-e1b55b4c88ba3acb"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3306 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3306)

<a id="gate-eb6858e8a4b1d427"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3723)

<a id="gate-71c27651b928760f"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3947 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3947)

<a id="gate-d7893110f9ff9088"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4042 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4042)

<a id="gate-bf4a899bf4a461a1"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4424 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4424)

<a id="gate-0bc324b4747e8bb1"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1335 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1335)

<a id="gate-8c473b56599cefc7"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1507 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1507)

<a id="gate-f3802b83507e0386"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1590 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1590)

<a id="gate-1fa7ef5d1a14cbc1"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1767 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1767)

<a id="gate-25dbd22d938fbffc"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1855 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1855)

<a id="gate-40b56874d3522e18"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1947 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1947)

<a id="gate-d087359e7b78e7b3"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2274 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2274)

<a id="gate-f7fb8e6842451b0b"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2443 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2443)

<a id="gate-751538248541d395"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2526 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2526)

<a id="gate-f615735ba7197ac4"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2703 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2703)

<a id="gate-26e694e640a6bc7a"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2791 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2791)

<a id="gate-67d756205eb1bdcf"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2883 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2883)

<a id="gate-221cec32273074fb"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3302 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3302)

<a id="gate-7122edfa6b0994ea"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3720 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3720)

<a id="gate-cfbce443142adea4"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3945 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3945)

<a id="gate-6c1819f1e4a1fb06"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4040 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4040)

<a id="gate-3afb5c97d7b6035c"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4422 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4422)

<a id="gate-1b3aed29342bae58"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1335 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1335)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
