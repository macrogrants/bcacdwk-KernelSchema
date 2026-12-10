# SM90 mma · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90 · `::constexpr`

<a id="gate-cfc530cbb1f84aa5"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2334 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2334)

<a id="gate-2cf98f463d5ff0e7"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2419 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2419)

<a id="gate-8df26a02e2df02ae"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2504 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2504)

<a id="gate-748b7e0abbc41ad6"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 2930 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2930)

<a id="gate-1b9d7df6cfaef89f"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3085 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3085)

<a id="gate-1fb0caf2572e5723"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 3240 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3240)

<a id="gate-f0df33c29f9ba963"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4492 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4492)

<a id="gate-9d4ed193404a64e3"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4577 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4577)

<a id="gate-6f4642d17414e56d"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4662)

<a id="gate-b893115eb409d0da"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 4747 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4747)

<a id="gate-7de00f8429c5b2d5"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5174)

<a id="gate-407fa657c1829236"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5329)

<a id="gate-da0d319a55dc1424"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 5484 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5484)

<a id="gate-1c1e5031c98f13b5"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6736 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6736)

<a id="gate-73549070790836c2"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6821 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6821)

<a id="gate-35a5775b7eae8eb0"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6906 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6906)

<a id="gate-b8a14d4a3b767d8e"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 6991 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6991)

<a id="gate-837abb4ceff6565a"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7418)

<a id="gate-c8a2c2fd94dfce59"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7573 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7573)

<a id="gate-83c0fbd855390bdb"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 7728 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7728)

<a id="gate-66d8183a7a161fa1"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 8980 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L8980)

<a id="gate-faa4c86c95deb60f"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9065 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9065)

<a id="gate-9ce381ca1d277385"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9150)

<a id="gate-ba1f23f911743bb5"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@e8ecfad7 第 9235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9235)

<a id="gate-ed93f27304f2b30c"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 687 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L687)

<a id="gate-74925db37f616f1f"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 842 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L842)

<a id="gate-3c0cbce3ff872551"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 997 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L997)

<a id="gate-1c50dab130bdcfe7"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2249 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2249)

<a id="gate-7e36c31a602d422f"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2334 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2334)

<a id="gate-ef211f1e589b0aaa"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2419 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2419)

<a id="gate-7d00af0e56c89551"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2504 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2504)

<a id="gate-f0a2028179eb1076"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 2930 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2930)

<a id="gate-1d455d0ddacab859"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3085 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3085)

<a id="gate-9a99c1aee5f05003"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 3240 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3240)

<a id="gate-d8e21a5cf9aa1dc1"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4492 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4492)

<a id="gate-69937c2783692d85"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4577 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4577)

<a id="gate-af0d73c135f23f95"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4662 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4662)

<a id="gate-32f61dc51e8d4aae"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 4747 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4747)

<a id="gate-ece8f82dbac3e697"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5174 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5174)

<a id="gate-6a827fa5cc2e0bc4"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5329 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5329)

<a id="gate-2c61c2b1d2f79cc6"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 5484 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5484)

<a id="gate-f929ea520c6e0e72"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6736 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6736)

<a id="gate-52f23c60e0c4a476"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6821 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6821)

<a id="gate-c1266332ef889d03"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6906 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6906)

<a id="gate-1745f8d0235c47b8"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 6991 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6991)

<a id="gate-476aafc3a8594141"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7418 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7418)

<a id="gate-779c6657b7f650c8"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7573 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7573)

<a id="gate-67919720ff681c91"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 7728 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7728)

<a id="gate-e9ef9223d005c870"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 8980 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L8980)

<a id="gate-9b08a7ef9db7ce7b"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9065 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9065)

<a id="gate-39f7df8f0b1bf645"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9150 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9150)

<a id="gate-e144978199f4e123"></a> `MajorB` 必须等于 `GMMA::Major::K`。 [cutlass@71275920 第 9235 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9235)

<a id="gate-5155ba6e27c02531"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 835 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L835)

<a id="gate-c0b022459b5c8f09"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 990 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L990)

<a id="gate-92aba292ef025bed"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 1145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L1145)

<a id="gate-65d45860a6cec7a6"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 2327 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2327)

<a id="gate-f6b0c16858e55a07"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 2412 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2412)

<a id="gate-794db9d6208b35ce"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 2497 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2497)

<a id="gate-1d67caf374bdec7e"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 2582 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L2582)

<a id="gate-0e4151f6029332cb"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 3078 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3078)

<a id="gate-05727753d4496f62"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 3233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3233)

<a id="gate-b2414f00e35b9387"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 3388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L3388)

<a id="gate-1267639d8606f543"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4570 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4570)

<a id="gate-bd20f05eb4d7c0a2"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4655 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4655)

<a id="gate-03e01b8cc9c5b352"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4740 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4740)

<a id="gate-9a2b63624cef8725"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4825 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L4825)

<a id="gate-50714fefa59630c9"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 5322 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5322)

<a id="gate-9760adc470fa158c"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 5477 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5477)

<a id="gate-505fc98c7f8be066"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 5632 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L5632)

<a id="gate-cd93a3bc25f9b5a9"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 6814 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6814)

<a id="gate-fd2bd808469c59e3"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 6899 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6899)

<a id="gate-24ac5ae5da2f776d"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 6984 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L6984)

<a id="gate-7c22204463ef61bb"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 7069 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7069)

<a id="gate-064d859f13a76fe9"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 7566 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7566)

<a id="gate-8a87f51ee66b26a4"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 7721 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7721)

<a id="gate-f47d0d748fc67d1f"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 7876 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L7876)

<a id="gate-4324daaf7ed85988"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 9058 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9058)

<a id="gate-35de94f6126cf10c"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 9143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9143)

<a id="gate-b0624160de5f222c"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 9228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9228)

<a id="gate-45c89f4d75d31edb"></a> `Tile_N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 9313 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L9313)

<a id="gate-5af0109e3bb63a9e"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 835 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L835)

<a id="gate-db391d55e4f8a046"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 990 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L990)

<a id="gate-e65712399b02fcee"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 1145 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L1145)

<a id="gate-472f54822e6b98eb"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 2327 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2327)

<a id="gate-68dd9d05896ff754"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 2412 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2412)

<a id="gate-e55361d293570363"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 2497 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2497)

<a id="gate-da4bd74caadac564"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 2582 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L2582)

<a id="gate-170e3327d63fd472"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 3078 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3078)

<a id="gate-18386a311183dbb3"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 3233 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3233)

<a id="gate-cc7f168458b1f14c"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 3388 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L3388)

<a id="gate-1ea950971598eb02"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 4570 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4570)

<a id="gate-fb8754471b1a75ef"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 4655 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4655)

<a id="gate-b49f14b7751bc702"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 4740 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4740)

<a id="gate-433469b06c0e2e70"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 4825 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L4825)

<a id="gate-2d5c1f812c93ccb2"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 5322 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5322)

<a id="gate-9c8141421dab4fe6"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 5477 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5477)

<a id="gate-665dc4a88bfc7430"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 5632 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L5632)

<a id="gate-bfcb43f8846b03e7"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 6814 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6814)

<a id="gate-e037636f2c61a6a4"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 6899 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6899)

<a id="gate-0289467da38da0fc"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 6984 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L6984)

<a id="gate-2434eea505092fe6"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 7069 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7069)

<a id="gate-097aeed214ef5f38"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 7566 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7566)

<a id="gate-0019456d80cb75e1"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 7721 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7721)

<a id="gate-f3a861c861097f27"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 7876 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L7876)

<a id="gate-d4e3bb56eeb9010f"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 9058 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9058)

<a id="gate-832c86e4944d9a6f"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 9143 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9143)

<a id="gate-2d6ab3054e15c2ec"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 9228 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9228)

<a id="gate-8e37af3ccbba63ee"></a> `Tile_N` 可被 `8` 整除。 [cutlass@71275920 第 9313 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm90.hpp#L9313)

<a id="gate-3eaf6f77376795af"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 688 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L688)

<a id="gate-1850240aadf74acf"></a> `size<2>(TileShape_MNK{})` 可被 `32` 整除。 [cutlass@e8ecfad7 第 843 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90.hpp#L843)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
