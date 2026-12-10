# SM100 mma · 编译时的形状与类型条件（9）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits`

<a id="gate-8583dd1207d01293"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1410 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1410)

<a id="gate-8448ffadcb418696"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1490 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1490)

<a id="gate-490f93545875c1f5"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1578 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1578)

<a id="gate-861da85fd2768a82"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1921 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1921)

<a id="gate-c2e4c5f3ad31ba1b"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1994 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1994)

<a id="gate-eaaa6505311df51d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2074 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2074)

<a id="gate-3bf1a823e1e24907"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2162 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2162)

<a id="gate-14082ea201ddbcf0"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2597 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2597)

<a id="gate-250888dde149aae1"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3015 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3015)

<a id="gate-c974aa81e6f67043"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3240 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3240)

<a id="gate-db93458ca3f754a4"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3335 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3335)

<a id="gate-f7bcc1c2a69ec4c0"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3717 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3717)

<a id="gate-edbc9b54768b7569"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1335 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1335)

<a id="gate-015ab71002c4de2a"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1410 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1410)

<a id="gate-03029d885e3829d6"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1490 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1490)

<a id="gate-407146c5c84094eb"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1578 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1578)

<a id="gate-74ce563bb21965f0"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1921 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1921)

<a id="gate-099b678c8302e42c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1994 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1994)

<a id="gate-80702237d0227df2"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2074 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2074)

<a id="gate-86e3e71e54e6cdfa"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2162 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2162)

<a id="gate-6d1c6a39c3242310"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2597 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2597)

<a id="gate-63527f3d50771b12"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3015 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3015)

<a id="gate-99a7c246e8113873"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3240 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3240)

<a id="gate-b5e478dcf34ef503"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3335 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3335)

<a id="gate-2fcf0d4467011d7a"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3717 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3717)

<a id="gate-b80c56391fd4fd81"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1336 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1336)

<a id="gate-a57e89719edf26ee"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1508 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1508)

<a id="gate-7f09adfecb8af1da"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1591 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1591)

<a id="gate-7c6671a47399cd1a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1768 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1768)

<a id="gate-ee702514d9c602db"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1856 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1856)

<a id="gate-1cc29f1fbd7f3221"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1948 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1948)

<a id="gate-f1c870316953f93d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2275 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2275)

<a id="gate-d4d93ab3b586326a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2444 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2444)

<a id="gate-ddcc5d0d2fbf78bb"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2527 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2527)

<a id="gate-d3c3bcf0b67076c2"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2704 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2704)

<a id="gate-1de417ca7a0b7682"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2792 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2792)

<a id="gate-b6c73c4b0fa567bc"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2884 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2884)

<a id="gate-fcf95d337871707b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3303)

<a id="gate-8853565608a274c8"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3720 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3720)

<a id="gate-25599f3ed14bf04f"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3944 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3944)

<a id="gate-7a828e7e7fa4fcd1"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4039 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4039)

<a id="gate-d72d1b8f27658fe0"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4421 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4421)

<a id="gate-bbb1a6b6d48afa08"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1332 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1332)

<a id="gate-0809f4abb534008e"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1504 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1504)

<a id="gate-0e9dcdb97d00ab8a"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1587 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1587)

<a id="gate-df09ac6f9da415ab"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1764 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1764)

<a id="gate-cd189fe40598de24"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1852 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1852)

<a id="gate-67d84044ced7061f"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1944 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1944)

<a id="gate-c5676fc5ff7fdd2a"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2271 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2271)

<a id="gate-e045521c4fa8116e"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2440 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2440)

<a id="gate-9672411223de5b17"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2523 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2523)

<a id="gate-b2a92ab24fcfa3ef"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2700 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2700)

<a id="gate-c10363ceeb68a234"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2788 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2788)

<a id="gate-fa55636ff418bfa9"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2880 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2880)

<a id="gate-b2b0e07b54f1f915"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3299 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3299)

<a id="gate-97a6ed2db9976e5d"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3717 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3717)

<a id="gate-4e0bfa3d4c7f3e4a"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3942 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3942)

<a id="gate-a6687e57e3407faf"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4037 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4037)

<a id="gate-036bf660f00a93ae"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4419 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4419)

<a id="gate-031afc6a4ab7b0a1"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1332 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1332)

<a id="gate-0c4102697130c7a8"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1407 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1407)

<a id="gate-6be41743b2df8282"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1487 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1487)

<a id="gate-878f1246816949e9"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1575 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1575)

<a id="gate-c0dbfc57f7e26713"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1918 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1918)

<a id="gate-fd2123cebeb55974"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1991 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1991)

<a id="gate-93e52a2def20c1a2"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2071 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2071)

<a id="gate-0d67663445e41aa6"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2159 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2159)

<a id="gate-70eb087d8ea26389"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2594 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2594)

<a id="gate-4063451fbc5666a5"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3012 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3012)

<a id="gate-769a15df21a2d465"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3237 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3237)

<a id="gate-877d2cb6f2e9866d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3332 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3332)

<a id="gate-ac398c02bc0a1881"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3714 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3714)

<a id="gate-17ac952169015872"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1332 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1332)

<a id="gate-b80163ab6984742b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1407 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1407)

<a id="gate-8b82776d597cdc92"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1487 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1487)

<a id="gate-32be939caffb2bf2"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1575 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1575)

<a id="gate-f7470a0520125a94"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1918 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1918)

<a id="gate-2674c3517e0b4712"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1991 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1991)

<a id="gate-0e94e46e1c40c8f5"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2071 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2071)

<a id="gate-24a3c8d8b227ef6a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2159)

<a id="gate-7605fb40119360dc"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2594 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2594)

<a id="gate-509c6217d1e248d9"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3012 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3012)

<a id="gate-0e5b0af57894c1da"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3237 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3237)

<a id="gate-17637f5901670b9a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3332 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3332)

<a id="gate-c2714505e5e85817"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3714 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3714)

<a id="gate-f655e824b4d81e01"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@e8ecfad7 第 3898 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3898)

<a id="gate-22f1754ca1870b63"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@e8ecfad7 第 4076 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4076)

<a id="gate-34e24d01fca71744"></a> `a_type 的字节数` 必须等于 `1`。 [hpc-ops@383b07ad 第 3896 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3896)

<a id="gate-6fe50c1b45d5a220"></a> `a_type 的字节数` 必须等于 `1`。 [hpc-ops@383b07ad 第 4074 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4074)

<a id="gate-a2a929fc8107e3e1"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@147f5673 第 3191 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3191)

<a id="gate-be0eaaeb09eb3484"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@147f5673 第 3369 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3369)

<a id="gate-f9cda52ddb9a3ae6"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@71275920 第 3191 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3191)

<a id="gate-849343958864806e"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@71275920 第 3369 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3369)

<a id="gate-965c7231316db9bf"></a> `a_type 的字节数` 必须等于 `2`。 [cutlass@e8ecfad7 第 2746 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2746)

<a id="gate-c3556a80b2303f0f"></a> `a_type 的字节数` 必须等于 `2`。 [hpc-ops@383b07ad 第 2742 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2742)

<a id="gate-7c1ccd80b4a991e5"></a> `a_type 的字节数` 必须等于 `2`。 [cutlass@147f5673 第 2113 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2113)

<a id="gate-8589e644b955b350"></a> `a_type 的字节数` 必须等于 `2`。 [cutlass@71275920 第 2113 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2113)

<a id="gate-c369564d8c9a8a74"></a> `a_type 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 2658 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2658)

<a id="gate-31d3f87d169b18ec"></a> `a_type 的字节数` 必须等于 `4`。 [hpc-ops@383b07ad 第 2654 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2654)

<a id="gate-9f99b33059098dc0"></a> `a_type 的字节数` 必须等于 `4`。 [cutlass@147f5673 第 2025 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2025)

<a id="gate-55359963833ff2f8"></a> `a_type 的字节数` 必须等于 `4`。 [cutlass@71275920 第 2025 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2025)

<a id="gate-b507943bdb1fc8ff"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@e8ecfad7 第 3522 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3522)

<a id="gate-6f993a737a7e652f"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@e8ecfad7 第 4097 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4097)

<a id="gate-39668ad1eb47dc61"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [hpc-ops@383b07ad 第 3355 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3355)

<a id="gate-0ec7bee6ad07e7bc"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [hpc-ops@383b07ad 第 3519 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3519)

<a id="gate-30c9200cc8f5d175"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [hpc-ops@383b07ad 第 3774 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3774)

<a id="gate-dfb651058956d97f"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [hpc-ops@383b07ad 第 4095 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4095)

<a id="gate-1ad7492faaced6e5"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@147f5673 第 2650 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2650)

<a id="gate-aa2c5d6051689a35"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@147f5673 第 2814 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2814)

<a id="gate-e898823c1eae7e47"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@147f5673 第 3069 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3069)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
