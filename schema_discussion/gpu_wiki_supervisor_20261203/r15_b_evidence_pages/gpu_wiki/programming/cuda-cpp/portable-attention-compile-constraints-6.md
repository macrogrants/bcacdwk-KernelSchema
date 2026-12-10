# PORTABLE attention · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## rotary · `::copy_rotary_contiguous`

<a id="gate-a9fc79e81b8de4c3"></a> `Cos 的 mode 0 长度` 必须等于 `Sin 的 mode 0 长度`。 [flash-attention@6f644f9e 第 103 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L103)

<a id="gate-3e95e46c39c5b550"></a> `S 的 mode 0 长度` 必须等于 `Cos 的 mode 0 长度`。 [flash-attention@6f644f9e 第 102 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L102)

<a id="gate-2640d6c593df5e9b"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [flash-attention@6f644f9e 第 95 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L95)

<a id="gate-195a419b9f30a107"></a> `S 的 mode 1 长度` 必须等于 `Cos 的 mode 1 长度`。 [flash-attention@6f644f9e 第 98 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L98)

<a id="gate-8818f5e271dfa82a"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [flash-attention@6f644f9e 第 96 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L96)

<a id="gate-4103f2e0d7d79952"></a> `S 的 mode 1 长度` 必须等于 `Sin 的 mode 1 长度`。 [flash-attention@6f644f9e 第 100 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L100)

<a id="gate-91aa7830f1b191c5"></a> `S 的 mode 2 长度` 必须等于 `Cos 的 mode 2 长度`。 [flash-attention@6f644f9e 第 99 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L99)

<a id="gate-c5a971649e52c3d9"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [flash-attention@6f644f9e 第 97 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L97)

<a id="gate-d04aecff0c3b76eb"></a> `S 的 mode 2 长度` 必须等于 `Sin 的 mode 2 长度`。 [flash-attention@6f644f9e 第 101 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L101)

## rotary · `::copy_rotary_interleaved`

<a id="gate-020285bdf153a07f"></a> `decltype(Cos 的 mode 0 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 41 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L41)

<a id="gate-27e7377c4064b591"></a> `decltype(S 的 mode 0 长度)::value` 必须等于 `decltype(Cos 的 mode 0 长度)::value * 2`。 [flash-attention@6f644f9e 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L40)

<a id="gate-37fb2857fc0979ac"></a> `D 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 31 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L31)

<a id="gate-5456544e4d745fd9"></a> `S 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 30 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L30)

<a id="gate-d1ac0be23fe81fd4"></a> `Cos 的 mode 0 长度` 必须等于 `Sin 的 mode 0 长度`。 [flash-attention@6f644f9e 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L39)

<a id="gate-c402c3bc391b4dae"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [flash-attention@6f644f9e 第 32 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L32)

<a id="gate-585a195f074e118c"></a> `S 的 mode 1 长度` 必须等于 `Cos 的 mode 1 长度`。 [flash-attention@6f644f9e 第 35 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L35)

<a id="gate-6bbf6ae56d5c9007"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [flash-attention@6f644f9e 第 33 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L33)

<a id="gate-723eb52d4b199606"></a> `S 的 mode 1 长度` 必须等于 `Sin 的 mode 1 长度`。 [flash-attention@6f644f9e 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L37)

<a id="gate-4b3bf145262e24b7"></a> `S 的 mode 2 长度` 必须等于 `Cos 的 mode 2 长度`。 [flash-attention@6f644f9e 第 36 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L36)

<a id="gate-f3737807bde0d3f4"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [flash-attention@6f644f9e 第 34 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L34)

<a id="gate-c1c30031c0b2a9e0"></a> `S 的 mode 2 长度` 必须等于 `Sin 的 mode 2 长度`。 [flash-attention@6f644f9e 第 38 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/rotary.h#L38)

## scheduler · `::BatchDecodeWithPagedKVCacheWorkEstimationDispatched`

<a id="gate-b286de0678201c9c"></a> 当 `编译分支 FLASHINFER_ATTENTION_SCHEDULER_CUH_` 生效时，`bdx` 最大为 `32`。 [flashinfer@0cb2bc9b 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L161)

## softmax · `::max_scale_exp2_sum`

<a id="gate-18eaa74978474508"></a> `Layout0::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 97 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L97)

<a id="gate-d33cb9b99ded92fd"></a> `Layout1::rank` 必须等于 `1`。 [flash-attention@6f644f9e 第 98 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L98)

<a id="gate-74bea03da0c9e08a"></a> `max 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [flash-attention@6f644f9e 第 99 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L99)

## softmax · `::quad_allreduce_`

<a id="gate-6fce157140f3d0bb"></a> `size(dst)` 必须等于 `size(src)`。 [flash-attention@6f644f9e 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L40)

## softmax · `::scale_apply_exp2`

<a id="gate-9cf8e029dab5f794"></a> `Layout0::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 68 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L68)

<a id="gate-3c1f8c669b030209"></a> `Layout1::rank` 必须等于 `1`。 [flash-attention@6f644f9e 第 69 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L69)

<a id="gate-111e4d6780d9d3a6"></a> `max 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [flash-attention@6f644f9e 第 70 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L70)

## softmax · `::thread_reduce_`

<a id="gate-79a3ba31b830c45c"></a> `Layout0::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 25 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L25)

<a id="gate-ca0e3870111f085d"></a> `Layout1::rank` 必须等于 `1`。 [flash-attention@6f644f9e 第 26 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L26)

<a id="gate-8e22840555c96957"></a> `summary 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [flash-attention@6f644f9e 第 27 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L27)

## softmax · `Softmax::normalize_softmax_lse`

<a id="gate-963dcc5c84f61d44"></a> `decltype(acc_o_rowcol 的 mode 0 长度)::value` 必须等于 `kNRows`。 [flash-attention@6f644f9e 第 175 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L175)

## softmax · `Softmax::softmax_rescale_o`

<a id="gate-261952904203c166"></a> 当 `条件分支 (Is_first)，前项的 else 分支` 生效时，`decltype(acc_o_rowcol 的 mode 0 长度)::value` 必须等于 `kNRows`。 [flash-attention@6f644f9e 第 151 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L151)

<a id="gate-06a46d8b4776ef24"></a> `decltype(scores 的 mode 0 长度)::value` 必须等于 `kNRows`。 [flash-attention@6f644f9e 第 140 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/softmax.h#L140)

## stride · `::compact_major`

<a id="gate-18dfbe61bcf069c1"></a> 当 `条件分支 (is_tuple<Current>::value)` 生效时，`Shape` 必须满足元组类型条件。 [cutlass@71275920 第 352 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L352)

<a id="gate-d2d6fb65bfa8b5fc"></a> 当 `条件分支 (is_tuple<Current>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Current>::value`。 [cutlass@71275920 第 353 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L353)

## stride · `::compact_order`

<a id="gate-3f5301b833d68c33"></a> 当 `条件分支 (is_tuple<Order>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Order>::value`。 [cutlass@71275920 第 416 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L416)

## stride · `::crd2crd`

<a id="gate-2742fc21b3801060"></a> 当 `条件分支 (is_tuple<Coord>::value && is_tuple<SShape>::value && is_tuple<DShape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<DShape>::value`。 [cutlass@71275920 第 262 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L262)

<a id="gate-d195defb0c4088ea"></a> 当 `条件分支 (is_tuple<Coord>::value && is_tuple<SShape>::value && is_tuple<DShape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<SShape>::value`。 [cutlass@71275920 第 261 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L261)

## stride · `::crd2idx`

<a id="gate-b1b78953fdf0dd4a"></a> 当 `条件分支 (is_integral<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 158 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L158)

<a id="gate-8b22bda31d617b73"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Coord 的字节数` 必须等于 `0`。 [cutlass@71275920 第 112 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L112)

<a id="gate-1caf2c516993f8c8"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size< Shape>::value`。 [cutlass@71275920 第 108 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L108)

<a id="gate-318dab43b2d89d83"></a> 当 `条件分支 (is_integral<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value)，前项的 else 分支` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Shape>::value`。 [cutlass@71275920 第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L160)

<a id="gate-1591d0111a3563f6"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@71275920 第 109 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L109)

<a id="gate-60bca1a06b8f3825"></a> 当 `条件分支 (is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@71275920 第 116 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L116)

## stride · `::idx2crd`

<a id="gate-8b02cee2c67a7eac"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Index 的字节数` 必须等于 `0`。 [cutlass@71275920 第 195 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L195)

<a id="gate-3251ccaae0f501aa"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Index 的字节数` 必须等于 `0`。 [cutlass@71275920 第 236 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L236)

<a id="gate-562d16f6dd23ad4f"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size< Shape>::value`。 [cutlass@71275920 第 191 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L191)

<a id="gate-74e815574746db6f"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size<Shape>::value`。 [cutlass@71275920 第 233 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L233)

<a id="gate-43fdfdef1d6d4077"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@71275920 第 192 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L192)

<a id="gate-a571a524cb603548"></a> 当 `条件分支 (is_tuple<Index>::value)，前项的 else 分支，条件分支 (is_tuple<Shape>::value)，条件分支 (is_tuple<Stride>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@71275920 第 200 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/stride.hpp#L200)

## subbyte_reference · `ConstSubbyteReference`

<a id="gate-bdb4daadb60db1ed"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [cutlass@71275920 第 113 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L113)

<a id="gate-3a4fe726e6b395aa"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [cutlass@71275920 第 1056 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L1056)

## subbyte_reference · `StorageContainerCalculator`

<a id="gate-14cf889def3b67e2"></a> `kContainerTypeNumBits` 必须不同于 `0`。 [cutlass@71275920 第 73 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L73)

<a id="gate-0b6d6e807d86127f"></a> `kContainerTypeNumBits % sizeof_bits<Element>::value` 必须等于 `0`。 [cutlass@71275920 第 65 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L65)

<a id="gate-36ae22779135dccf"></a> `kContainerTypeNumBytes` 必须不同于 `0`。 [cutlass@71275920 第 75 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L75)

<a id="gate-76b80bd0c71051fc"></a> `kContainerTypeNumLogicalElements` 必须不同于 `0`。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L74)

## subbyte_reference · `SubbyteReference`

<a id="gate-b7c11d218828b82b"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [cutlass@71275920 第 359 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L359)

<a id="gate-88a6e6a12457d685"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [cutlass@71275920 第 683 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/subbyte_reference.h#L683)

## swizzle · `::composition`

<a id="gate-83bd89c3caed2f5f"></a> `S0` 必须等于 `S1`。 [cutlass@71275920 第 125 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L125)

## swizzle · `::downcast`

<a id="gate-11512f94b1c9cf7e"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@71275920 第 397 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L397)

## swizzle · `::make_mixed_bits`

<a id="gate-30b92b97f0b13de8"></a> `DynamicType` 必须满足整型条件。 [cutlass@71275920 第 169 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L169)

## swizzle · `::make_swizzle`

<a id="gate-d95506e507374bca"></a> `(Y &#124; Z)` 必须等于 `Swizzle<BZ,M,S>::swizzle_code`。 [cutlass@71275920 第 115 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L115)

<a id="gate-acc8c34d772a7573"></a> `BZ` 必须等于 `BY`。 [cutlass@71275920 第 110 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L110)

## swizzle · `::safe_div`

<a id="gate-06a74b8e56d10958"></a> 输入的置位数必须为一，传入 `uint32_t(S1)`。 [cutlass@71275920 第 369 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L369)

## swizzle · `::to_mixed_bits`

<a id="gate-090bffffb333c687"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value && is_integral<Stride>::value && is_integral<Coord>::value)` 生效时，以下任选一项：（`decltype(shape*stride)::value` 必须等于 `0`）；（输入的置位数必须为一，传入 `decltype(shape*stride)::value`）。 [cutlass@71275920 第 442 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L442)

<a id="gate-ca09d01a7d193a0d"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value && is_integral<Stride>::value && is_integral<Coord>::value)，前项的 else 分支` 生效时，同时满足：（`Shape` 必须满足整型条件）；（`Stride` 必须满足整型条件）；（`Coord` 必须满足整型条件）。 [cutlass@71275920 第 445 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L445)

<a id="gate-f4e09a20b42ac793"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Coord >::value`。 [cutlass@71275920 第 438 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L438)

<a id="gate-124df96a60d690c1"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@71275920 第 437 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L437)

## swizzle · `::upcast`

<a id="gate-d2ada7282dbc63f9"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@71275920 第 380 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L380)

## swizzle · `MixedBits`

<a id="gate-fd97a95345ca37b5"></a> `(StaticInt & StaticFlags)` 必须等于 `0`。 [cutlass@71275920 第 154 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L154)

<a id="gate-dba071a38389953b"></a> `StaticFlags` 必须不同于 `0`。 [cutlass@71275920 第 153 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L153)

## swizzle · `Swizzle`

<a id="gate-09f7cdf6dee46383"></a> `abs(num_shft)` 最小为 `num_bits`。 [cutlass@71275920 第 63 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L63)

<a id="gate-abd6d3042c1f6bf2"></a> `num_base` 最小为 `0`。 [cutlass@71275920 第 61 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L61)

<a id="gate-4af70cf23494ef0b"></a> `num_bits` 最小为 `0`。 [cutlass@71275920 第 62 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle.hpp#L62)

## swizzle_layout · `::downcast`

<a id="gate-160375ffe8a28eae"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@71275920 第 433 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle_layout.hpp#L433)

## swizzle_layout · `::logical_product`

<a id="gate-7e2ff21185490a9a"></a> `tiler.offset()` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 556 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle_layout.hpp#L556)

## swizzle_layout · `::test_swizzle_2d`

<a id="gate-daf6cb531b89b2e5"></a> 以下任选一项：（`decltype(layout(sliced_tensor))` 必须满足编译期静态形状或布局条件）；（`decltype(layout(sw_tensor_2))` 必须排除编译期静态形状或布局条件）。 [cutlass@71275920 第 64 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/swizzle_layout.cpp#L64)

<a id="gate-9d77b66083775dd6"></a> 以下任选一项：（`decltype(layout(sliced_tensor))` 必须满足编译期静态形状或布局条件）；（`decltype(layout(sw_tensor_2))` 必须排除编译期静态形状或布局条件）。 [cutlass@71275920 第 85 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/swizzle_layout.cpp#L85)

## swizzle_layout · `::upcast`

<a id="gate-a4d13e8db81c31b2"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@71275920 第 416 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/swizzle_layout.hpp#L416)

## symm · `::compute_symm`

<a id="gate-f0a0aedfda112623"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@71275920 第 90 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm.h#L90)

<a id="gate-2edf3c353871892a"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 81 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm.h#L81)

<a id="gate-0af0280769e999cd"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@71275920 第 87 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm.h#L87)

## symm · `::operator()`

<a id="gate-5c14e0727d19928a"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 255 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm.h#L255)

<a id="gate-43643bf2cde9650c"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 270 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm.h#L270)

## symm_complex · `::compute_symm_complex`

<a id="gate-7356f4064d48a779"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 93 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm_complex.h#L93)

<a id="gate-aad46ff1d964706d"></a> 以下任选一项：（`kFillModeA` 必须等于 `FillMode::kLower`）；（`kFillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@71275920 第 101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm_complex.h#L101)

<a id="gate-bc67bcaa5d705f41"></a> `kSideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@71275920 第 98 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm_complex.h#L98)

## symm_complex · `::operator()`

<a id="gate-8fe9b906de670128"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 267 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm_complex.h#L267)

<a id="gate-52ed778e7e26262d"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 302 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/symm_complex.h#L302)

## tensor_fill · `TensorClearPartialFunc`

<a id="gate-44578f68abdf8b1c"></a> `Layout::kRank` 必须等于 `2`。 [cutlass@71275920 第 1251 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1251)

## tensor_impl · `::local_partition`

<a id="gate-ee85aa859d389883"></a> `Index` 必须满足整型条件。 [cutlass@71275920 第 1083 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_impl.hpp#L1083)

## tensor_impl · `ArrayEngine<sparse_elem<S,T>, N>`

<a id="gate-dbba3e28d5ed5241"></a> `N` 可被 `S` 整除。 [cutlass@71275920 第 92 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_impl.hpp#L92)

## tensor_reduce · `::batch_reduce`

<a id="gate-72a4395fd4582411"></a> `src 的秩` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 69 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/tensor_reduce.hpp#L69)

## tensor_zip · `ZipIterator::ZipIterator operator+`

<a id="gate-b9c134b6767818c9"></a> `sizeof...(Index)` 必须等于 `sizeof...(Iters)`。 [cutlass@71275920 第 76 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/tensor_zip.hpp#L76)

## trmm · `::compute_trmm`

<a id="gate-19e2c671296a34d6"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@71275920 第 84 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm.h#L84)

<a id="gate-957f239b08ebdaf8"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 77 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm.h#L77)

<a id="gate-0c70129fb689a937"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@71275920 第 81 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm.h#L81)

## trmm · `::operator()`

<a id="gate-1de4ed191492c4f8"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 201 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm.h#L201)

## trmm_complex · `::compute_trmm_complex`

<a id="gate-b5067c582c9be58c"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@71275920 第 85 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L85)

<a id="gate-ce1750be89573c94"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 78 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L78)

<a id="gate-7e791206e6675b48"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L82)

## trmm_complex · `::operator()`

<a id="gate-4f149e2d0eef88aa"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L213)

<a id="gate-4b5ed791edb30794"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@71275920 第 245 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/util/include/cutlass/util/reference/host/trmm_complex.h#L245)

## tuple · `::TEST`

<a id="gate-08e41e533af2114e"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_2d_s)` 必须等于 `make_tuple(_1{},_8{})`。 [cutlass@71275920 第 215 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L215)

<a id="gate-3fa9b26228f39632"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_3d_s)` 必须等于 `make_tuple(_1{},_8{},_32{})`。 [cutlass@71275920 第 217 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L217)

<a id="gate-86e98055fc7f1a79"></a> `CuTe_core / Tuple`。 `compact_col_major(tuple_3h_s)` 必须等于 `make_tuple(make_tuple(_0{},_1{}),_2{},_16{})`。 [cutlass@71275920 第 219 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L219)

<a id="gate-862b1b1808d724fb"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, Empty<0>` 必须满足“类型相同”。 [cutlass@71275920 第 597 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L597)

<a id="gate-a4f601969e31ac6a"></a> `CuTe_core / PackedTupleGet`。 `cute::tuple_element_t<0`、`tuple_type>, int` 必须满足“类型相同”。 [cutlass@71275920 第 534 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/core/tuple.cpp#L534)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
