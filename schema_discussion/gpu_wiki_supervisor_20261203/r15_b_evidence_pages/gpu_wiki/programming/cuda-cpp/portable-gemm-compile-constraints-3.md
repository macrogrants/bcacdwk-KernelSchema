# PORTABLE gemm · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## cooperative_copy · `::cooperative_copy`

<a id="gate-9d2ad39abaca582c"></a> `typename SrcEngine::value_type`、`typename DstEngine::value_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L128)

<a id="gate-4c81e4e837ac9695"></a> 同时满足：（`decltype(shape(src))` 必须满足编译期静态形状或布局条件）；（`decltype(shape(dst))` 必须满足编译期静态形状或布局条件）。 [cutlass@f3fde583 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L124)

<a id="gate-2de89649460c67a4"></a> 同时满足：（`decltype(shape(src))` 必须满足编译期静态形状或布局条件）；（`decltype(shape(dst))` 必须满足编译期静态形状或布局条件）。 [cutlass@df18f5e4 第 125 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L125)

<a id="gate-206b4974508fa22f"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`size(common_domain_src)` 必须等于 `Int<vec_elem*vec_thrs>{}`。 [cutlass@f3fde583 第 250 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L250)

<a id="gate-71b13df337cb0a59"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`size(common_domain_src)` 必须等于 `Int<vec_elem*vec_thrs>{}`。 [cutlass@df18f5e4 第 251 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L251)

<a id="gate-1fb082f672eb3fae"></a> `size(src)` 必须等于 `size(dst)`。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L125)

<a id="gate-218aeff8211a30c7"></a> `size(src)` 必须等于 `size(dst)`。 [cutlass@df18f5e4 第 126 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L126)

<a id="gate-cf42ba141f423da9"></a> 当 `条件分支 (total_elem % NumThreads != 0)，条件分支 (common_elem > 1 && MaxVecBits > elem_bits)` 生效时，`vec_bits` 可被 `elem_bits` 整除。 [cutlass@f3fde583 第 198 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L198)

<a id="gate-b0e8a49101293edc"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`vec_bits` 可被 `elem_bits` 整除。 [cutlass@f3fde583 第 233 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L233)

<a id="gate-6ac908e26a8a23ae"></a> 当 `条件分支 (total_elem % NumThreads != 0)，条件分支 (common_elem > 1 && MaxVecBits > elem_bits)` 生效时，`vec_bits` 可被 `elem_bits` 整除。 [cutlass@df18f5e4 第 199 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L199)

<a id="gate-e616a3698de647e5"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`vec_bits` 可被 `elem_bits` 整除。 [cutlass@df18f5e4 第 234 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L234)

<a id="gate-f8b827e82cc8c351"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`vec_bits` 最小为 `8`。 [cutlass@f3fde583 第 234 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L234)

<a id="gate-5a583e2793f4686f"></a> 当 `条件分支 (total_elem % NumThreads != 0)，前项的 else 分支` 生效时，`vec_bits` 最小为 `8`。 [cutlass@df18f5e4 第 235 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L235)

## cooperative_copy · `::test_cooperative_copy_default`

<a id="gate-b0fcef7b5260f868"></a> 当 `条件分支 (MaxVecBits < cute::sizeof_bits_v<value_type>)，前项的 else 分支` 生效时，`(max_vec_bytes % T 的字节数)` 必须等于 `0`。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L179)

<a id="gate-fba818d0639166e1"></a> `size(layout1)` 必须等于 `size(layout2)`。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L162)

## cooperative_gemm · `::cooperative_gemm`

<a id="gate-e6d74e73c6aa08b7"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 387 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L387)

<a id="gate-fa7a6e72e25a7f69"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 449 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L449)

<a id="gate-543aefd610d39296"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 387 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L387)

<a id="gate-2ce89fbfc3a71233"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 449 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L449)

<a id="gate-2fa7fac28acb0b09"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 367 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L367)

<a id="gate-4a454d4810194ed4"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 429 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L429)

<a id="gate-f7387d328046c85f"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L388)

<a id="gate-8c06e98b529effe2"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 450 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L450)

<a id="gate-b0eaafe0b18088b0"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 388 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L388)

<a id="gate-f6687e3dd12adf61"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 450 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L450)

<a id="gate-6c961b847409c7ab"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 368 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L368)

<a id="gate-57d587785690782f"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 430 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L430)

<a id="gate-c363993314d068c1"></a> `sC 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L389)

<a id="gate-57074b7392c6b3aa"></a> `sC 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 389 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L389)

<a id="gate-695bb0998261a38d"></a> `sC 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 369 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L369)

<a id="gate-17f2f3c58bc43c1a"></a> `A 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 0 长度`。 [cutlass@e8ecfad7 第 391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L391)

<a id="gate-2751c5a57241fdde"></a> `A 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 0 长度`。 [cutlass@f3fde583 第 391 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L391)

<a id="gate-2c138dd40c25f155"></a> `A 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 0 长度`。 [cutlass@df18f5e4 第 371 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L371)

<a id="gate-94e0f9ab1654a0ad"></a> `B 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 1 长度`。 [cutlass@e8ecfad7 第 392 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L392)

<a id="gate-b7e1884ca6e43ecf"></a> `B 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 1 长度`。 [cutlass@f3fde583 第 392 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L392)

<a id="gate-2dc201da3a8d9654"></a> `B 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 1 长度`。 [cutlass@df18f5e4 第 372 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L372)

<a id="gate-e95ed794ed437aa6"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 393 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L393)

<a id="gate-9fee1a936b30c3cd"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 452 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L452)

<a id="gate-35e7c6723ba5395c"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 393 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L393)

<a id="gate-d2193732d2617d84"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 452 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L452)

<a id="gate-46b489e3231b2904"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 373 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L373)

<a id="gate-1a60b016aaccee5a"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 432 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L432)

## cooperative_gemm · `::cooperative_gemm_no_predication`

<a id="gate-3bf21b439e29775e"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrAi_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 316 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L316)

<a id="gate-d3075683e599d719"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrAi_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 316 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L316)

<a id="gate-4e2751e34b0b7411"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrAi_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 296 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L296)

<a id="gate-32325cd9394f20ab"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrBi_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 323 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L323)

<a id="gate-ee95fbac4b81d9f1"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrBi_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 323 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L323)

<a id="gate-3d42f54aa9657500"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrBi_copy_view 的 mode 1 长度`。 [cutlass@df18f5e4 第 304 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L304)

<a id="gate-dbe79bf29ef19780"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrAi_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 317 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L317)

<a id="gate-8f94a76df4d240e8"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrAi_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 317 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L317)

<a id="gate-4b48d90b96f1379e"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrAi_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 297 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L297)

<a id="gate-0a24e9b992d416e2"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrBi_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 324 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L324)

<a id="gate-e9403c21af2a98a9"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrBi_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 324 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L324)

<a id="gate-0ce54d7f4f388f1a"></a> `B 的消费分片的 mode 2 长度` 必须等于 `tCrBi_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 305 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L305)

## cooperative_gemm · `::epilogue_no_predication`

<a id="gate-11a0cceee6b8be90"></a> 当 `条件分支 (!isBetaZero)` 生效时，`tCsC 的 mode 1 长度` 必须等于 `tCrDi_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L140)

<a id="gate-ceef7c7bcd3587ab"></a> `tCsC 的 mode 1 长度` 必须等于 `tCrDi_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L156)

<a id="gate-acb33425e4ebe5b6"></a> 当 `条件分支 (!isBetaZero)` 生效时，`tCsC 的 mode 1 长度` 必须等于 `tCrDi_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L140)

<a id="gate-8b2a1ed8d0449b5f"></a> `tCsC 的 mode 1 长度` 必须等于 `tCrDi_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L156)

<a id="gate-ae431c2d9e3ddac2"></a> 当 `条件分支 (!isBetaZero)` 生效时，`tCsC 的 mode 2 长度` 必须等于 `tCrDi_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L141)

<a id="gate-0a76a8fc6790c334"></a> `tCsC 的 mode 2 长度` 必须等于 `tCrDi_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L157)

<a id="gate-0b9fae0b5fcd29a8"></a> 当 `条件分支 (!isBetaZero)` 生效时，`tCsC 的 mode 2 长度` 必须等于 `tCrDi_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L141)

<a id="gate-ff5c90cb852e4a87"></a> `tCsC 的 mode 2 长度` 必须等于 `tCrDi_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L157)

## cooperative_gemm · `::gemm`

<a id="gate-d79e93bde68453c8"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 532 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L532)

<a id="gate-76c9bcfbe619d752"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 532 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L532)

<a id="gate-aa829ed0266bd68f"></a> `sA 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 511 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L511)

<a id="gate-4bf78d27660f826c"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L533)

<a id="gate-b43bfd85c65291f7"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 533 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L533)

<a id="gate-aa44155571a092d0"></a> `sB 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L512)

<a id="gate-7952488646aff2ec"></a> `sC 的秩` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 534 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L534)

<a id="gate-a38020834950a99e"></a> `sC 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 534 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L534)

<a id="gate-4a8fc9ef91d5968a"></a> `sC 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 513 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L513)

<a id="gate-3e73ae7f76ef3e30"></a> `A 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 0 长度`。 [cutlass@e8ecfad7 第 536 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L536)

<a id="gate-d3c104d046c8233d"></a> `A 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 0 长度`。 [cutlass@f3fde583 第 536 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L536)

<a id="gate-dcade48d155aef2d"></a> `A 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 0 长度`。 [cutlass@df18f5e4 第 515 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L515)

<a id="gate-640302e0dedbd2ee"></a> `B 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 1 长度`。 [cutlass@e8ecfad7 第 537 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L537)

<a id="gate-c1c155e638b1c7a0"></a> `B 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 1 长度`。 [cutlass@f3fde583 第 537 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L537)

<a id="gate-22f06ca9c9b0da0a"></a> `B 的共享视图的 mode 0 长度` 必须等于 `sC 的 mode 1 长度`。 [cutlass@df18f5e4 第 516 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L516)

<a id="gate-7f5c5ae96e0d57f8"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 538 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L538)

<a id="gate-616d052ddd2eb436"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@f3fde583 第 538 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L538)

<a id="gate-71a6148d9487cb15"></a> `A 的共享视图的 mode 1 长度` 必须等于 `B 的共享视图的 mode 1 长度`。 [cutlass@df18f5e4 第 517 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L517)

## cooperative_gemm_common · `::host_reference_gemm`

<a id="gate-92e875bf39710930"></a> `typename fp64_tester<TA>::value_type`、`typename fp64_tester<TB>::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L122)

<a id="gate-d177b34ab34c6666"></a> `typename fp64_tester<TA>::value_type`、`typename fp64_tester<TB>::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L122)

<a id="gate-c52c11c37a7451d8"></a> `typename fp64_tester<TA>::value_type`、`typename fp64_tester<TB>::value_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L122)

<a id="gate-5e59fe507f283263"></a> `typename fp64_tester<TB>::value_type`、`typename fp64_tester<TC>::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L123)

<a id="gate-c36aa4a64a90fc50"></a> `typename fp64_tester<TB>::value_type`、`typename fp64_tester<TC>::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L123)

<a id="gate-6837a85c3227dabf"></a> `typename fp64_tester<TB>::value_type`、`typename fp64_tester<TC>::value_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 123 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L123)

## cooperative_gemm_common · `::test_cooperative_gemm`

<a id="gate-4a06ac0f65f3de1d"></a> `size(gmem_a_layout)` 必须等于 `size(smem_a_layout)`。 [cutlass@e8ecfad7 第 400 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L400)

<a id="gate-085e5efa1a52d48f"></a> `size(gmem_a_layout)` 必须等于 `size(smem_a_layout)`。 [cutlass@f3fde583 第 400 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L400)

<a id="gate-dd927c2d1026975b"></a> `size(gmem_a_layout)` 必须等于 `size(smem_a_layout)`。 [cutlass@df18f5e4 第 396 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L396)

<a id="gate-ffbea267efc5da5d"></a> `size(gmem_b_layout)` 必须等于 `size(smem_b_layout)`。 [cutlass@e8ecfad7 第 401 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L401)

<a id="gate-23e664b20707cf3e"></a> `size(gmem_b_layout)` 必须等于 `size(smem_b_layout)`。 [cutlass@f3fde583 第 401 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L401)

<a id="gate-f571b137d1697980"></a> `size(gmem_b_layout)` 必须等于 `size(smem_b_layout)`。 [cutlass@df18f5e4 第 397 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L397)

<a id="gate-6a6f08bfe7c0d093"></a> `size(gmem_c_layout)` 必须等于 `size(smem_c_layout)`。 [cutlass@e8ecfad7 第 402 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L402)

<a id="gate-e57641cb66a466c2"></a> `size(gmem_c_layout)` 必须等于 `size(smem_c_layout)`。 [cutlass@f3fde583 第 402 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L402)

<a id="gate-fa980f4fa2130b08"></a> `size(gmem_c_layout)` 必须等于 `size(smem_c_layout)`。 [cutlass@df18f5e4 第 398 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L398)

<a id="gate-19c77e6f6434923a"></a> `gmem_a_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 0 长度`。 [cutlass@e8ecfad7 第 392 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L392)

<a id="gate-90fd01c0777eb72c"></a> `gmem_a_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 0 长度`。 [cutlass@f3fde583 第 392 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L392)

<a id="gate-89057f17eebf881b"></a> `gmem_a_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 0 长度`。 [cutlass@df18f5e4 第 388 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L388)

<a id="gate-281a78f02d8903d2"></a> `gmem_b_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 1 长度`。 [cutlass@e8ecfad7 第 393 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L393)

<a id="gate-84c79a965d94d962"></a> `gmem_b_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 1 长度`。 [cutlass@f3fde583 第 393 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L393)

<a id="gate-c4a2def43c56408a"></a> `gmem_b_layout 的 mode 0 长度` 必须等于 `gmem_c_layout 的 mode 1 长度`。 [cutlass@df18f5e4 第 389 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L389)

<a id="gate-4a6ac8fa21d083cf"></a> `smem_a_layout 的 mode 0 长度` 必须等于 `smem_c_layout 的 mode 0 长度`。 [cutlass@e8ecfad7 第 396 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L396)

<a id="gate-07a923275e5a07d1"></a> `smem_a_layout 的 mode 0 长度` 必须等于 `smem_c_layout 的 mode 0 长度`。 [cutlass@f3fde583 第 396 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L396)

<a id="gate-9cc9d17a9271b16c"></a> `smem_a_layout 的 mode 0 长度` 必须等于 `smem_c_layout 的 mode 0 长度`。 [cutlass@df18f5e4 第 392 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L392)

<a id="gate-a38ca3bc3a0bd9d2"></a> `smem_b_layout 的 mode 0 长度` 必须等于 `smem_c_layout 的 mode 1 长度`。 [cutlass@e8ecfad7 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L397)

<a id="gate-66a4a20f1fa6304b"></a> `smem_b_layout 的 mode 0 长度` 必须等于 `smem_c_layout 的 mode 1 长度`。 [cutlass@f3fde583 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L397)

<a id="gate-ee06324b0a863f82"></a> `smem_b_layout 的 mode 0 长度` 必须等于 `smem_c_layout 的 mode 1 长度`。 [cutlass@df18f5e4 第 393 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L393)

<a id="gate-785c61a14d242191"></a> `gmem_a_layout 的 mode 1 长度` 必须等于 `gmem_b_layout 的 mode 1 长度`。 [cutlass@e8ecfad7 第 394 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L394)

<a id="gate-07f7fbefdaa9becb"></a> `gmem_a_layout 的 mode 1 长度` 必须等于 `gmem_b_layout 的 mode 1 长度`。 [cutlass@f3fde583 第 394 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L394)

<a id="gate-9fbe18c28cb546cc"></a> `gmem_a_layout 的 mode 1 长度` 必须等于 `gmem_b_layout 的 mode 1 长度`。 [cutlass@df18f5e4 第 390 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L390)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
