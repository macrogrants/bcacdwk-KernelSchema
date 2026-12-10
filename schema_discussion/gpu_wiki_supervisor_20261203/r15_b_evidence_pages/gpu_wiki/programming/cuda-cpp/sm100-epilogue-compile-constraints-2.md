# SM100 epilogue · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_epilogue_array_nosmem · `::operator()`

<a id="gate-1b3c3194c41123ed"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@147f5673 第 637 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L637)

<a id="gate-2201c184a71f3571"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@71275920 第 637 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L637)

<a id="gate-febe7a1ee9011f5a"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L391)

<a id="gate-fa10e8cb3a998807"></a> `AccEngine` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 390 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L390)

<a id="gate-cc9902bc856f968b"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 378 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L378)

<a id="gate-9813514819b9df62"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@147f5673 第 386 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L386)

<a id="gate-f6d28ec7c42ee4e5"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@71275920 第 386 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L386)

<a id="gate-fd8485d9909979ce"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 334 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L334)

<a id="gate-f4c1eb39d8951154"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L197)

<a id="gate-dc26d2085d2b80c8"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 643 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L643)

<a id="gate-b6b4ad53a8cb6ba1"></a> `AccEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 196 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L196)

<a id="gate-7141c05c68ddb623"></a> `AccEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 642 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L642)

<a id="gate-08d5d447cb3e7448"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L192)

<a id="gate-cba4afe674b2d274"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 608 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L608)

<a id="gate-f0c827ea1c10af7a"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 192 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L192)

<a id="gate-293456c408703bf1"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 634 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L634)

<a id="gate-612fe47d5cdcc133"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@71275920 第 192 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L192)

<a id="gate-0406712028a95e24"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@71275920 第 634 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L634)

<a id="gate-42ddac2c81ee1752"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 183 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L183)

<a id="gate-c29a55c83ae533c6"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@e8ecfad7 第 779 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L779)

<a id="gate-8a0631ecd3415cbb"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [hpc-ops@383b07ad 第 778 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L778)

<a id="gate-1944ea44c8464e7d"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@f3fde583 第 740 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L740)

<a id="gate-b07a14b6f81eed9f"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@147f5673 第 770 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L770)

<a id="gate-5524e21e12c5444e"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@71275920 第 770 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L770)

<a id="gate-77d0f8b8fc09d4a0"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@e8ecfad7 第 393 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L393)

<a id="gate-2aba6419bba0caa7"></a> `rank(AccLayout{})` 必须等于 `5`。 [hpc-ops@383b07ad 第 392 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L392)

<a id="gate-97801f9f5908b0f2"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@f3fde583 第 380 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L380)

<a id="gate-09b4bf0069cb7579"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@147f5673 第 388 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L388)

<a id="gate-74948e5ffb1f6e64"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@71275920 第 388 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L388)

<a id="gate-aa952a4131e8709c"></a> `rank(AccLayout{})` 必须等于 `5`。 [cutlass@df18f5e4 第 336 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L336)

<a id="gate-1721c7827c5bab48"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 645 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L645)

<a id="gate-077407602e900141"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 644 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L644)

<a id="gate-4dd7b347197c6b17"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 610 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L610)

<a id="gate-a9a00b804c8cbd16"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 636 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L636)

<a id="gate-d917edfc48812c34"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 636 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L636)

<a id="gate-03023eecda077eec"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L198)

<a id="gate-0754d01433dc7f31"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 392 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L392)

<a id="gate-c749b35d2cb488f2"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 644 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L644)

<a id="gate-47808904f9a485cb"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 197 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L197)

<a id="gate-fb411f638506e7ff"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 391 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L391)

<a id="gate-4d50814412038dda"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 643 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L643)

<a id="gate-79ab54448dc54e40"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L193)

<a id="gate-b211e0fc65f710bc"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 379 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L379)

<a id="gate-4b93d0a29002e7ec"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 609 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L609)

<a id="gate-41504e250065c287"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 193 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L193)

<a id="gate-9eb8ab1eead25a32"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 387 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L387)

<a id="gate-332754e4fbcea164"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 635 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L635)

<a id="gate-f5e6a1bd634ad80e"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 193 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L193)

<a id="gate-4436baa75a28f2f6"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 387 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L387)

<a id="gate-f752417df084fff6"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 635 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L635)

<a id="gate-526de3ab3dc8fc5b"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 184 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L184)

<a id="gate-66627963d74808f1"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 335 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L335)

<a id="gate-029d79eb373a1456"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L199)

<a id="gate-c87d463d97ea12ee"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 394 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L394)

<a id="gate-e427ee21d367e7ab"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 198 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L198)

<a id="gate-144446799dfa1afb"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 393 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L393)

<a id="gate-0473e3552b47bf0b"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L194)

<a id="gate-db978b367b6753e7"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 381 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L381)

<a id="gate-779f4de27b597686"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 194 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L194)

<a id="gate-58d841e030807155"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@147f5673 第 389 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L389)

<a id="gate-4fd86afc5f742090"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 194 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L194)

<a id="gate-c9719d4129da77f0"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@71275920 第 389 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L389)

<a id="gate-010f9bbce4810808"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 185 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L185)

<a id="gate-cce0a93af5fe1dd6"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 337 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L337)

## sm100_epilogue_array_planar_complex_nosmem · `::operator()`

<a id="gate-3777082899033e4a"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L181)

<a id="gate-040f123b8758ed71"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L182)

<a id="gate-fbb587e4ab3f8d7c"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_nosmem.hpp#L183)

## sm100_epilogue_array_planar_complex_tma_warpspecialized · `::store`

<a id="gate-05016df0ccdc218a"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 609 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L609)

<a id="gate-b0a20f6eb592acbb"></a> `AccEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 607 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L607)

<a id="gate-7e1b83a932475d06"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@e8ecfad7 第 785 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L785)

<a id="gate-a49c542fc26e1d0d"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [hpc-ops@383b07ad 第 783 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L783)

<a id="gate-0baf01ea5b7efee2"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@e8ecfad7 第 765 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L765)

<a id="gate-2efdeaa14818a12f"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [hpc-ops@383b07ad 第 763 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L763)

<a id="gate-869b7707f0fc20b2"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 613 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L613)

<a id="gate-a076ba63e96aa5ca"></a> `rank(CtaCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 611 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L611)

<a id="gate-bcf0d203c93404e5"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 612 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L612)

<a id="gate-4507712039a274ea"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 610 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L610)

<a id="gate-02ca3024c96941a1"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [cutlass@e8ecfad7 第 611 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L611)

<a id="gate-e8b09b4febfc5e1d"></a> 同时满足：（`accumulators 的 mode 1 长度` 必须等于 `1`）；（`accumulators 的 mode 2 长度` 必须等于 `1`）。 [hpc-ops@383b07ad 第 609 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L609)

## sm100_epilogue_array_planar_complex_tma_warpspecialized · `CollectiveEpilogue`

<a id="gate-aa2b23646ba6c09c"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L123)

<a id="gate-ae639f8b60c91b77"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [hpc-ops@383b07ad 第 123 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L123)

<a id="gate-1e4f6e889893320b"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L124)

<a id="gate-e8eb535f9709f984"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 124 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L124)

## sm100_epilogue_array_tma_warpspecialized · `::store`

<a id="gate-13ffd77cba400a9e"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1070 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1070)

<a id="gate-33446b59742fbe4f"></a> `AccEngine` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1070 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1070)

<a id="gate-39cf46aaa3f9f5ff"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1044 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1044)

<a id="gate-1fbdfca18447b751"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1070 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1070)

<a id="gate-672f57a5eb266eca"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@71275920 第 1070 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1070)

<a id="gate-006a7604b88585ac"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1025 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1025)

<a id="gate-0b0ab618b80d9904"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 658 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L658)

<a id="gate-644acd3a89880254"></a> `AccEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 658 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L658)

<a id="gate-49c0a8b3fe14aa50"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 637 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L637)

<a id="gate-9757873657223d71"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 658 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L658)

<a id="gate-ae7c8ba9eb479e8c"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@71275920 第 658 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L658)

<a id="gate-522c08e5ea94d60c"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 623 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L623)

<a id="gate-b19a4d2ff434a918"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@e8ecfad7 第 826 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L826)

<a id="gate-c3c589da239c39f1"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@e8ecfad7 第 1192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1192)

<a id="gate-2fe95ecc6081f1e5"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [hpc-ops@383b07ad 第 826 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L826)

<a id="gate-b47f2a3d21b52a88"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [hpc-ops@383b07ad 第 1192 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1192)

<a id="gate-9b7162d9de6cb33b"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@f3fde583 第 804 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L804)

<a id="gate-f87793e0042ae3f7"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@f3fde583 第 1166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1166)

<a id="gate-253ddd2c596a87b9"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@147f5673 第 826 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L826)

<a id="gate-bd7f9e5a3c521c87"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@147f5673 第 1192 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1192)

<a id="gate-dec22a5e8a69970d"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@71275920 第 826 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L826)

<a id="gate-26b6728695629a28"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@71275920 第 1192 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1192)

<a id="gate-a584b75364219ad7"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@df18f5e4 第 794 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L794)

<a id="gate-89836a7526843b15"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@df18f5e4 第 1147 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L1147)

<a id="gate-f400185ac93bfa0b"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@e8ecfad7 第 805 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L805)

<a id="gate-8e71b7ced018fed0"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [hpc-ops@383b07ad 第 805 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L805)

<a id="gate-155eff3892b22a1a"></a> `! (ReuseTmem && AccumulatorPipeline::Stages` 必须不同于 `1)`。 [cutlass@f3fde583 第 783 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L783)

[返回SM100 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
