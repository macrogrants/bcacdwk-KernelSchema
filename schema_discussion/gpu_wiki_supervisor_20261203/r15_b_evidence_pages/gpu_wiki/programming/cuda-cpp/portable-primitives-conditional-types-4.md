# PORTABLE primitives · 复合类型与条件选择（4）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。


<a id="pred-85b1511ca961a51"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `bidirectional_iterator` 必须对 `BidirectionalIteratorNotDecrementable` 成立）。 [原特化第 269 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L269)

<a id="pred-9a15cfb85afae17"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `bidirectional_iterator` 必须对 `BidirectionalIteratorNotDerivedFrom` 成立）。 [原特化第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L244)

<a id="pred-241b50ad63fd362"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `bidirectional_range` 必须对 `BidirectionalRangeNotDecrementable` 成立）。 [原特化第 270 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L270)

<a id="pred-698ed65708f7a26"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `bidirectional_range` 必须对 `BidirectionalRangeNotDerivedFrom` 成立）。 [原特化第 245 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L245)

<a id="pred-12c45f72c45cbf1"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `forward_iterator` 必须对 `ForwardIteratorNotDerivedFrom` 成立）。 [原特化第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L185)

<a id="pred-224d7f112d95aed"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `forward_iterator` 必须对 `ForwardIteratorNotIncrementable` 成立）。 [原特化第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L210)

<a id="pred-1f57b11c4912163"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `forward_iterator` 必须对 `PermutableNotForwardIterator` 成立）。 [原特化第 287 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L287)

<a id="pred-2f123745086b49d"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `incrementable` 必须对 `ForwardIteratorNotIncrementable` 成立）。 [原特化第 208 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L208)

<a id="pred-aa6db8897b93e1a"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `indirect_binary_predicate` 必须对 `ranges::equal_to, IndirectBinaryPredicateNotIndirectlyReadable, int*` 成立）。 [原特化第 372 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L372)

<a id="pred-7c93e7a6252d235"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `indirect_unary_predicate` 必须对 `IndirectUnaryPredicateNotCopyConstructible, int*` 成立）。 [原特化第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L95)

<a id="pred-9b9d186b47e4434"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `indirect_unary_predicate` 必须对 `IndirectUnaryPredicateNotPredicate, int*` 成立）。 [原特化第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L104)

<a id="pred-e50e8149b9903aa"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `indirectly_readable` 必须对 `InputIteratorNotIndirectlyReadable` 成立）。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L63)

<a id="pred-e4e04c722d94e23"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `indirectly_swappable` 必须对 `PermutableNotSwappable` 成立）。 [原特化第 319 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L319)

<a id="pred-8db8610e550af35"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `indirectly_writable` 必须对 `OutputIteratorNotIndirectlyWritable, int` 成立）。 [原特化第 354 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L354)

<a id="pred-9ba19980c495f19"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_iterator` 必须对 `InputIteratorNotDerivedFrom` 成立）。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L46)

<a id="pred-23debf358d2e20f"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_iterator` 必须对 `InputIteratorNotIndirectlyReadable` 成立）。 [原特化第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L64)

<a id="pred-0e71a9aec0d5e63"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_iterator` 必须对 `InputIteratorNotInputOrOutputIterator` 成立）。 [原特化第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L83)

<a id="pred-3100d29b3f1ee26"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_or_output_iterator` 必须对 `InputIteratorNotInputOrOutputIterator` 成立）。 [原特化第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L81)

<a id="pred-12d5673a529f760"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_or_output_iterator` 必须对 `OutputIteratorNotInputOrOutputIterator` 成立）。 [原特化第 335 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L335)

<a id="pred-04e12c4e9d2025a"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_range` 必须对 `InputIteratorNotIndirectlyReadable` 成立）。 [原特化第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L65)

<a id="pred-70fe32b5343d989"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_range` 必须对 `InputRangeNotDerivedFrom` 成立）。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L47)

<a id="pred-95fcf5d008918fe"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_range` 必须对 `InputRangeNotInputOrOutputIterator` 成立）。 [原特化第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L84)

<a id="pred-774c660aadce355"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `input_range` 必须对 `OutputRangeNotInputOrOutputIterator` 成立）。 [原特化第 338 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L338)

<a id="pred-1e5e17b77be7270"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `movable` 必须对 `WeaklyIncrementableNotMovable` 成立）。 [原特化第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L158)

<a id="pred-2292ddb21a7a011"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `output_iterator` 必须对 `OutputIteratorNotIndirectlyWritable, int` 成立）。 [原特化第 355 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L355)

<a id="pred-94b9feb1461d68a"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `output_iterator` 必须对 `OutputIteratorNotInputOrOutputIterator, int` 成立）。 [原特化第 337 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L337)

<a id="pred-044403ddbd29613"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `output_range` 必须对 `OutputIteratorNotIndirectlyWritable, int` 成立）。 [原特化第 356 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L356)

<a id="pred-94a6c7b44763e5e"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `permutable` 必须对 `PermutableNotForwardIterator` 成立）。 [原特化第 288 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L288)

<a id="pred-ff33ff3730ffb6d"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `permutable` 必须对 `PermutableNotSwappable` 成立）。 [原特化第 318 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L318)

<a id="pred-6901ae622c417fa"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `predicate` 必须对 `IndirectUnaryPredicateNotPredicate, int&` 成立）。 [原特化第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L103)

<a id="pred-1bad9efc81f37ae"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `random_access_iterator` 必须对 `RandomAccessIteratorBadIndex` 成立）。 [原特化第 461 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L461)

<a id="pred-e6d9ec2208c4ca7"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `random_access_iterator` 必须对 `RandomAccessIteratorNotDerivedFrom` 成立）。 [原特化第 416 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L416)

<a id="pred-43e90d59b0b6d89"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `semiregular` 必须对 `SentinelForNotSemiregular` 成立）。 [原特化第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L127)

<a id="pred-1ee37724857df4f"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `sentinel_for` 必须对 `SentinelForNotSemiregular, cpp20_input_iterator<int*>` 成立）。 [原特化第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L128)

<a id="pred-0fa12947ae200e7"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `sentinel_for` 必须对 `SentinelForNotWeaklyEqualityComparableWith, cpp20_input_iterator<int*>` 成立）。 [原特化第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L147)

<a id="pred-0492ce12ccc13bf"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，排除以下情形（编译期类型判定 `weakly_incrementable` 必须对 `WeaklyIncrementableNotMovable` 成立）。 [原特化第 159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L159)

<a id="pred-d7f5eb9d908d50f"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `bidirectional_iterator` 必须对 `RandomAccessIteratorBadIndex` 成立。 [原特化第 460 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L460)

<a id="pred-d293f43f06d99ec"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `bidirectional_iterator` 必须对 `RandomAccessIteratorNotDerivedFrom` 成立。 [原特化第 415 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L415)

<a id="pred-f86f4bf263cdea2"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `contiguous_range` 必须对 `UncheckedRange<int*, int*>` 成立。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L27)

<a id="pred-1cc6179c208b01b"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `forward_iterator` 必须对 `BidirectionalIteratorNotDecrementable` 成立。 [原特化第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L268)

<a id="pred-bf31090696090c2"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `forward_iterator` 必须对 `BidirectionalIteratorNotDerivedFrom` 成立。 [原特化第 243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L243)

<a id="pred-0cd057a97cbf10b"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `forward_iterator` 必须对 `PermutableNotSwappable` 成立。 [原特化第 317 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L317)

<a id="pred-5f51191389dea5d"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `incrementable` 必须对 `ForwardIteratorNotDerivedFrom` 成立。 [原特化第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L183)

<a id="pred-8e72583dbadb40a"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `indirectly_readable` 必须对 `InputIteratorNotDerivedFrom` 成立。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L45)

<a id="pred-964009a1a6f7e63"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `indirectly_readable` 必须对 `InputIteratorNotInputOrOutputIterator` 成立。 [原特化第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L82)

<a id="pred-f5ff4a3de8aab5d"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `indirectly_writable` 必须对 `OutputIteratorNotInputOrOutputIterator, int` 成立。 [原特化第 336 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L336)

<a id="pred-13acc0e58a089e2"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_iterator` 必须对 `ForwardIteratorNotDerivedFrom` 成立。 [原特化第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L182)

<a id="pred-8dec63014f57143"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_iterator` 必须对 `ForwardIteratorNotIncrementable` 成立。 [原特化第 207 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L207)

<a id="pred-7255b45aa59eb94"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_iterator` 必须对 `PermutableNotForwardIterator` 成立。 [原特化第 286 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L286)

<a id="pred-995bf28f4957517"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_iterator` 必须对 `PermutableNotSwappable` 成立。 [原特化第 316 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L316)

<a id="pred-c478c4316a44a8f"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_or_output_iterator` 必须对 `InputIteratorNotDerivedFrom` 成立。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L44)

<a id="pred-7b48af6633d917a"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_or_output_iterator` 必须对 `InputIteratorNotIndirectlyReadable` 成立。 [原特化第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L62)

<a id="pred-917b371dae5fadb"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_or_output_iterator` 必须对 `OutputIteratorNotIndirectlyWritable` 成立。 [原特化第 353 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L353)

<a id="pred-0cc430a67d30cff"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_or_output_iterator` 必须对 `SentinelForNotSemiregular` 成立。 [原特化第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L126)

<a id="pred-6d2a146a3a0a35b"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `input_or_output_iterator` 必须对 `SentinelForNotWeaklyEqualityComparableWith` 成立。 [原特化第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L145)

<a id="pred-819978b5b160aa2"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `predicate` 必须对 `IndirectUnaryPredicateNotCopyConstructible, int&` 成立。 [原特化第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L94)

<a id="pred-c3f91488429942b"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `semiregular` 必须对 `SentinelForNotWeaklyEqualityComparableWith` 成立。 [原特化第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L146)

<a id="pred-af4c48c674bf969"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `sentinel_for` 必须对 `ForwardIteratorNotDerivedFrom, ForwardIteratorNotDerivedFrom` 成立。 [原特化第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L184)

<a id="pred-92b801ab50ce5d1"></a> `almost_satisfies_types`。编译分支 ALMOST_SATISFIES_TYPES_H 生效时，编译期类型判定 `sentinel_for` 必须对 `ForwardIteratorNotIncrementable, ForwardIteratorNotIncrementable` 成立。 [原特化第 209 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/almost_satisfies_types.h#L209)

<a id="pred-134699f741ee1ee"></a> `types`。编译分支 CUDA_TEST_CONTAINER_VECTOR_TYPES_H 生效时，排除以下情形（编译期类型判定 `common_range` 必须对 `sized_uncommon_range<int, 4>` 成立）。 [原特化第 206 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/types.h#L206)

<a id="pred-957ac65bdf41ddc"></a> `types`。编译分支 CUDA_TEST_CONTAINER_VECTOR_TYPES_H 生效时，排除以下情形（编译期类型判定 `common_range` 必须对 `uncommon_range<int, 4>` 成立）。 [原特化第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/types.h#L186)

<a id="pred-1da3e9967cf829d"></a> `types`。编译分支 CUDA_TEST_CONTAINER_VECTOR_TYPES_H 生效时，排除以下情形（编译期类型判定 `is_indirectly_trivially_relocatable_to` 必须对 `forward_iterator<int*>, int*` 成立）。 [原特化第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/types.h#L89)

<a id="pred-f544d312f76b55e"></a> `types`。编译分支 CUDA_TEST_CONTAINER_VECTOR_TYPES_H 生效时，排除以下情形（编译期类型判定 `sized_range` 必须对 `uncommon_range<int, 4>` 成立）。 [原特化第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/types.h#L187)

<a id="pred-34bff94d657a1d4"></a> `types`。编译分支 CUDA_TEST_CONTAINER_VECTOR_TYPES_H 生效时，编译期类型判定 `forward_iterator` 必须对 `forward_iterator<int*>` 成立。 [原特化第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/types.h#L88)

<a id="pred-7fede42f38ccd13"></a> `types`。编译分支 CUDA_TEST_CONTAINER_VECTOR_TYPES_H 生效时，编译期类型判定 `forward_range` 必须对 `sized_uncommon_range<int, 4>` 成立。 [原特化第 205 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/types.h#L205)

<a id="pred-6a907857cf6e9e8"></a> `types`。编译分支 CUDA_TEST_CONTAINER_VECTOR_TYPES_H 生效时，编译期类型判定 `forward_range` 必须对 `uncommon_range<int, 4>` 成立。 [原特化第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/types.h#L185)

<a id="pred-5af9470888f1989"></a> `types`。编译分支 CUDA_TEST_CONTAINER_VECTOR_TYPES_H 生效时，编译期类型判定 `sized_range` 必须对 `sized_uncommon_range<int, 4>` 成立。 [原特化第 207 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/types.h#L207)

<a id="pred-c9f33cc4cfbe5ee"></a> `test_range`。编译分支 LIBCXX_TEST_SUPPORT_TEST_RANGE_H 生效时，排除以下情形（编译期类型判定 `borrowed_range` 必须对 `NonBorrowedView` 成立）。 [原特化第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_range.h#L158)

<a id="pred-efd7ec7143e7d97"></a> `test_range`。编译分支 LIBCXX_TEST_SUPPORT_TEST_RANGE_H 生效时，排除以下情形（编译期类型判定 `view` 必须对 `BorrowedRange` 成立）。 [原特化第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_range.h#L149)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
