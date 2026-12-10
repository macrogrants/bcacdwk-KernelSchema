# PORTABLE gemm · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## blockwise_scale_layout · `Sm1xxBlockwiseScaleConfig::smem_atom_layoutSFA`

<a id="gate-89e5dfb2332a3355"></a> `CtaShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L78)

## blockwise_scale_layout · `Sm1xxBlockwiseScaleConfig::smem_atom_layoutSFB`

<a id="gate-c5db7ab243dd540e"></a> `CtaShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L108)

## cluster_launch · `tag_t`

<a id="gate-e41a66b2f02372ad"></a> 当 `编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)` 生效时，`OverloadedOperatorAmpersand 的字节数` 必须等于 `4 * int 的字节数`。 [cutlass@f3fde583 第 187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L187)

## coalesce · `::test_coalesce`

<a id="gate-b6c2213ca2744e9a"></a> `depth(coalesce_layout)` 最大为 `Int<1>{}`。 [cutlass@f3fde583 第 48 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/coalesce.cpp#L48)

## compact_xmajor · `::TEST`

<a id="gate-8b587f1b1ce9765e"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(1)` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 46 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L46)

<a id="gate-59d5f9e7de438db5"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(8)` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 47 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L47)

<a id="gate-9275b311c92378c9"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<1>{})` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 41 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L41)

<a id="gate-d76364b9e624f7cf"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 42 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L42)

<a id="gate-e845d752791b808f"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<8>{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 43 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L43)

<a id="gate-257c3b6014039f57"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 44 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L44)

<a id="gate-ecfb2731e5077565"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 52 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L52)

<a id="gate-6fe1d4613b6444ab"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 58 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L58)

<a id="gate-c3ebb37dcac14ab9"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L64)

<a id="gate-b883e2c8249f1046"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 70 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L70)

<a id="gate-7bc472b50bd723e8"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L76)

<a id="gate-c3f708adcd937e09"></a> `CuTe_core / CompactColMajor_Static`。 `compact_col_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L82)

<a id="gate-b6bef9f2343bd4ea"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(1)` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L144)

<a id="gate-fad7ec21c94216b1"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(8)` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L145)

<a id="gate-2e9acb0acf85f38b"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<1>{})` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L139)

<a id="gate-3b28d1ff3c13475c"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<1>{}, Int<3>{})` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L140)

<a id="gate-715dff5286bbc90f"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<8>{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L141)

<a id="gate-c51a484972aa4c2a"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(Int<8>{}, Int<3>{})` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L142)

<a id="gate-f4d3f39446e5f232"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L150)

<a id="gate-2c2275a64fabc650"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L156)

<a id="gate-437db5da7063de20"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L162)

<a id="gate-2a354cdc1aa839e7"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L168)

<a id="gate-afa6e92781124b03"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L174)

<a id="gate-4cf9499432c283a3"></a> `CuTe_core / CompactRowMajor_Static`。 `compact_row_major(test)` 必须等于 `result`。 [cutlass@f3fde583 第 180 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L180)

## complex · `::TEST`

<a id="gate-ef865402afb851d8"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_d)`、`double` 必须满足“类型相同”。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L136)

<a id="gate-fe980d9ece92002e"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_d)`、`double` 必须满足“类型相同”。 [cutlass@df18f5e4 第 135 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L135)

<a id="gate-68066f342d20882b"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_f)`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L152)

<a id="gate-84a63e0381e7274a"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_f)`、`float` 必须满足“类型相同”。 [cutlass@df18f5e4 第 151 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L151)

<a id="gate-be73f199d1bf025a"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L167)

<a id="gate-0e93df3bb3289f9d"></a> `complex / absolute_value_real_and_imag`。 `decltype(abs_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 166 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L166)

<a id="gate-5cb9f16ebb62578d"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_d)`、`double` 必须满足“类型相同”。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L144)

<a id="gate-6622c205d40ef7db"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_d)`、`double` 必须满足“类型相同”。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L200)

<a id="gate-b15ecab9eb2ee931"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_d)`、`double` 必须满足“类型相同”。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L143)

<a id="gate-73b072ae377142e4"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_d)`、`double` 必须满足“类型相同”。 [cutlass@df18f5e4 第 199 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L199)

<a id="gate-503f7478d271188d"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_f)`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L160)

<a id="gate-534526a816627215"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_f)`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L212)

<a id="gate-fdb9a7bb340964af"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_f)`、`float` 必须满足“类型相同”。 [cutlass@df18f5e4 第 159 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L159)

<a id="gate-bd78fa4d855449b5"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_f)`、`float` 必须满足“类型相同”。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L211)

<a id="gate-5a0d077992327b6d"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_i)`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L188)

<a id="gate-cd6af2579d923a73"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_i)`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L236)

<a id="gate-2cdda9552f35bd07"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_i)`、`int` 必须满足“类型相同”。 [cutlass@df18f5e4 第 187 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L187)

<a id="gate-0542c8f6ed73ed0d"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_i)`、`int` 必须满足“类型相同”。 [cutlass@df18f5e4 第 235 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L235)

<a id="gate-2a120cfd8668fa88"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 175 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L175)

<a id="gate-91c9b5183ba7d282"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 224 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L224)

<a id="gate-874c280bfc22e03f"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 174 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L174)

<a id="gate-029ee8bb067909b7"></a> `complex / absolute_value_real_and_imag`。 `decltype(imag_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L223)

<a id="gate-897582078bc89147"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_d)`、`double` 必须满足“类型相同”。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L140)

<a id="gate-159bf0291b1378ed"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_d)`、`double` 必须满足“类型相同”。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L196)

<a id="gate-c49e4a95c58160ed"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_d)`、`double` 必须满足“类型相同”。 [cutlass@df18f5e4 第 139 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L139)

<a id="gate-17d6c7cb2b48d720"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_d)`、`double` 必须满足“类型相同”。 [cutlass@df18f5e4 第 195 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L195)

<a id="gate-cf2b6ad997fe034f"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_f)`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L156)

<a id="gate-5761f1d8598d6e19"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_f)`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L208)

<a id="gate-3dad59a28bbbcc6e"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_f)`、`float` 必须满足“类型相同”。 [cutlass@df18f5e4 第 155 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L155)

<a id="gate-942f188f834c4a2b"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_f)`、`float` 必须满足“类型相同”。 [cutlass@df18f5e4 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L207)

<a id="gate-f18648fa1c1624c9"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_i)`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L184)

<a id="gate-843ca8c9bd6e4cf3"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_i)`、`int` 必须满足“类型相同”。 [cutlass@f3fde583 第 232 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L232)

<a id="gate-7ba8088a9d70829c"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_i)`、`int` 必须满足“类型相同”。 [cutlass@df18f5e4 第 183 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L183)

<a id="gate-4e0262fea3e259e3"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_i)`、`int` 必须满足“类型相同”。 [cutlass@df18f5e4 第 231 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L231)

<a id="gate-ca7314e24153e297"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 171 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L171)

<a id="gate-00e32d9c5fe255ce"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L220)

<a id="gate-6d916e6781b9388f"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 170 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L170)

<a id="gate-642b8d1e6f813116"></a> `complex / absolute_value_real_and_imag`。 `decltype(real_tf32)`、`cutlass::tfloat32_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 219 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L219)

<a id="gate-5475ad3a9fba6b27"></a> `complex / real_and_imag_with_custom_types`。 `decltype(x_i)`、`FakeReal` 必须满足“类型相同”。 [cutlass@f3fde583 第 346 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L346)

<a id="gate-cd2b5996ad20ce4e"></a> `complex / real_and_imag_with_custom_types`。 `decltype(x_i)`、`FakeReal` 必须满足“类型相同”。 [cutlass@df18f5e4 第 345 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L345)

<a id="gate-eb73bda16b8e94c8"></a> `complex / real_and_imag_with_custom_types`。 `decltype(x_r)`、`FakeReal` 必须满足“类型相同”。 [cutlass@f3fde583 第 343 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L343)

<a id="gate-09d97359b7509b47"></a> `complex / real_and_imag_with_custom_types`。 `decltype(x_r)`、`FakeReal` 必须满足“类型相同”。 [cutlass@df18f5e4 第 342 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L342)

<a id="gate-6469cf81f75e0a53"></a> `complex / real_and_imag_with_custom_types`。 `decltype(z_i)`、`FakeReal` 必须满足“类型相同”。 [cutlass@f3fde583 第 356 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L356)

<a id="gate-e6668e73966f1f56"></a> `complex / real_and_imag_with_custom_types`。 `decltype(z_i)`、`FakeReal` 必须满足“类型相同”。 [cutlass@df18f5e4 第 355 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L355)

<a id="gate-2dbf22dbc932ddd4"></a> `complex / real_and_imag_with_custom_types`。 `decltype(z_r)`、`FakeReal` 必须满足“类型相同”。 [cutlass@f3fde583 第 353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L353)

<a id="gate-cd58db34d2637e68"></a> `complex / real_and_imag_with_custom_types`。 `decltype(z_r)`、`FakeReal` 必须满足“类型相同”。 [cutlass@df18f5e4 第 352 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L352)

## complex · `::conj_tester`

<a id="gate-30b0477fe262f20d"></a> `decltype(z_c)`、`T` 必须满足“类型相同”。 [cutlass@f3fde583 第 368 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L368)

<a id="gate-ba66d4a1d20577e7"></a> `decltype(z_c)`、`T` 必须满足“类型相同”。 [cutlass@df18f5e4 第 367 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L367)

<a id="gate-458b4e38335ca84a"></a> `decltype(z_c2)`、`T` 必须满足“类型相同”。 [cutlass@f3fde583 第 380 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L380)

<a id="gate-bbf2dded0be141fa"></a> `decltype(z_c2)`、`T` 必须满足“类型相同”。 [cutlass@df18f5e4 第 379 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L379)

## config · `::mma_selector`

<a id="gate-b8ab50d42783ab5b"></a> 当 `条件分支 (kTileM == 8)，前项的 else 分支，条件分支 (kTileM == 16)，前项的 else 分支，条件分支 (kTileM == 32)，前项的 else 分支，条件分支 (kTileM == 48)，前项的 else 分支，条件分支 (kTileM == 64)，前项的 else 分支` 生效时，以下任选一项：（`kTileM` 必须等于 `8`）；（`kTileM` 必须等于 `16`）；（`kTileM` 必须等于 `32`）；（`kTileM` 必须等于 `48`）；（`kTileM` 必须等于 `64`）。 [hpc-ops@383b07ad 第 28 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L28)

## constants · `::TEST`

<a id="gate-fb4f175a41caee27"></a> `CuTe_core / MakeIntegerSequence`。 `c_type`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 43 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L43)

<a id="gate-91803135cb9a7866"></a> `CuTe_core / MakeIntegerSequence`。 `c_type`、`expected_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 54 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L54)

<a id="gate-98107bd723102f82"></a> `CuTe_core / MakeIntegerSequence`。 `typename c_type::value_type`、`int64_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 55 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L55)

<a id="gate-1e042d5ad5a02474"></a> `CuTe_core / MakeIntegerSequence`。 `typename c_type::value_type`、`uint32_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 44 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L44)

## contraction · `ContractionKernel::make_stride_tuple`

<a id="gate-babe0838bba2ef83"></a> `Rank` 必须大于 `1`。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L71)

## conv · `ConvReferenceImpl::ConvReferenceImpl`

<a id="gate-3fde9a549d34dae1"></a> `rank(ShapePadding{})` 必须等于 `rank(ShapeDilation{})`。 [cutlass@f3fde583 第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/conv.hpp#L186)

<a id="gate-a5f8f139ad9e9a77"></a> `rank(ShapePadding{})` 必须等于 `rank(ShapeDilation{})`。 [cutlass@df18f5e4 第 183 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/conv.hpp#L183)

<a id="gate-6bfa3167b8fcc564"></a> `rank(ShapePadding{})` 必须等于 `rank(StrideTraversal{})`。 [cutlass@f3fde583 第 187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/conv.hpp#L187)

<a id="gate-7244b50492fe8cc8"></a> `rank(ShapePadding{})` 必须等于 `rank(StrideTraversal{})`。 [cutlass@df18f5e4 第 184 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/conv.hpp#L184)

## conv3d_dgrad_output_gradient_tile_access_iterator_optimized · `Conv3dDgradOutputGradientTileAccessIteratorOptimized`

<a id="gate-385811594f664a81"></a> `StrideSupport_` 必须等于 `conv::StrideSupport::kUnity`。 [cute-gemm@37f3a01e 第 74 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L74)

<a id="gate-a29bf5a5c1fe9327"></a> `StrideSupport_` 必须等于 `conv::StrideSupport::kUnity`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L74)

<a id="gate-a527f8d725c5f81a"></a> `ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [cute-gemm@37f3a01e 第 101 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L101)

<a id="gate-38c0c1e0762e89b8"></a> `ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L101)

## conv3d_fprop_activation_tile_access_iterator_optimized · `Conv3dFpropActivationTileAccessIteratorOptimized`

<a id="gate-377f9424592ede45"></a> `ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [cute-gemm@37f3a01e 第 97 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_optimized.h#L97)

<a id="gate-d0f439b043ede037"></a> `ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_optimized.h#L97)

## conv_operation_3x · `::coord_to_array_strides`

<a id="gate-ba17a8446383359f"></a> `Rank` 最小为 `0`。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L84)

## conv_operation_3x · `::vector_to_array_strides`

<a id="gate-bb460008f9e06e23"></a> `Size` 必须不同于 `0`。 [cutlass@f3fde583 第 66 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L66)

## conv_operation_3x · `ConvOperation3x`

<a id="gate-81efb3bcfc0a055a"></a> 以下任选一项：（`Operator::NumSpatialDimensions` 必须等于 `2`）；（`Operator::NumSpatialDimensions` 必须等于 `3`）。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L98)

## conv_operation_3x · `ConvOperation3x::ConvOperation3x`

<a id="gate-60efea31e0a77f9d"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L130)

## conv_operation_3x · `ConvOperation3x::set_last_successful_config`

<a id="gate-4df9a43ce7c133e0"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 404 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L404)

## conv_operation_3x · `ConvOperation3x::update_operator_arguments_from_configuration`

<a id="gate-a378afb50970c9a8"></a> 当 `条件分支 (num_spatial_dims != 3)，前项的 else 分支` 生效时，`Stride`、`cutlass::Coord<4>` 必须满足“类型相同”。 [cutlass@f3fde583 第 789 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L789)

## conv_operation_3x · `ConvOperation3x::update_operator_arguments_from_configuration_2d_or_3d`

<a id="gate-fa33e763a050e00b"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L210)

## cooperative_copy · `::cooperative_copy`

<a id="gate-10800b03c815333e"></a> 以下任选一项：（`DstEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件）。 [cutlass@f3fde583 第 134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L134)

<a id="gate-0a5b5fd52b6f9d91"></a> 以下任选一项：（`DstEngine` 必须满足全局存储条件）；（`DstEngine` 必须满足共享内存条件）。 [cutlass@df18f5e4 第 135 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L135)

<a id="gate-e146f9bcbaf4984f"></a> 以下任选一项：（`SrcEngine` 必须满足全局存储条件）；（`SrcEngine` 必须满足共享内存条件）。 [cutlass@f3fde583 第 132 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L132)

<a id="gate-8dd5586d5c701e9a"></a> 以下任选一项：（`SrcEngine` 必须满足全局存储条件）；（`SrcEngine` 必须满足共享内存条件）。 [cutlass@df18f5e4 第 133 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L133)

<a id="gate-0162577a34430ab2"></a> 当 `条件分支 (total_elem % NumThreads != 0)，条件分支 (common_elem > 1 && MaxVecBits > elem_bits)` 生效时，`vec_bits` 最小为 `8`。 [cutlass@f3fde583 第 199 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L199)

<a id="gate-60b6e160f726f781"></a> 当 `条件分支 (total_elem % NumThreads != 0)，条件分支 (common_elem > 1 && MaxVecBits > elem_bits)` 生效时，`vec_bits` 最小为 `8`。 [cutlass@df18f5e4 第 200 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L200)

<a id="gate-f04c7a3206975d83"></a> 以下任选一项：（`MaxVecBits` 必须等于 `sizeof_bits_v<typename SrcEngine::value_type>`）；（`MaxVecBits` 必须等于 `8`）；（`MaxVecBits` 必须等于 `16`）；（`MaxVecBits` 必须等于 `32`）；（`MaxVecBits` 必须等于 `64`）；（`MaxVecBits` 必须等于 `128`）。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L128)

<a id="gate-8c88fa982b1ea2ac"></a> 以下任选一项：（`MaxVecBits` 必须等于 `sizeof_bits_v<typename SrcEngine::value_type>`）；（`MaxVecBits` 必须等于 `8`）；（`MaxVecBits` 必须等于 `16`）；（`MaxVecBits` 必须等于 `32`）；（`MaxVecBits` 必须等于 `64`）；（`MaxVecBits` 必须等于 `128`）。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_copy.hpp#L129)

<a id="gate-3e3edb80b7dcfdf1"></a> `typename SrcEngine::value_type`、`typename DstEngine::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_copy.hpp#L127)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
