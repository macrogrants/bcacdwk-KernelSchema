# SM90 · 调用与编译的必要条件

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-aac0e8424cfa0a"></a> `(cluster_shape[0] >= 128 or cluster_shape[1] >= 128) and cluster_shape[2] >= 256`。当 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `256`） 成立时，返回 False。 [sm90_utils.py 第 339 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L339)

<a id="read-2347cfde18e181"></a> `(cluster_shape[0] >= 128 or cluster_shape[1] >= 128) and cluster_shape[2] >= 256`。当 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `256`） 成立时，返回 False。 [sm90_utils.py 第 339 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L339)

<a id="read-b85e77cf16f489"></a> `(cluster_shape[0] >= 128 or cluster_shape[1] >= 128) and cluster_shape[2] >= 256`。当 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `256`） 成立时，返回 False。 [sm90_utils.py 第 339 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L339)

<a id="read-396635851dc1ca"></a> `c_type not in valid_dtypes_for_c or (d_type not in FP8_TYPES and c_type != d_type)`。当 （`c_type` 不属于 `valid_dtypes_for_c`） 或 （（`d_type` 不属于 `FP8_TYPES`） 且 （`c_type` 不等于 `d_type`）） 成立时，转到局部返回分支。 [sm90_utils.py 第 531 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L531)

<a id="read-50fa67704a5991"></a> `c_type not in valid_dtypes_for_c or (d_type not in FP8_TYPES and c_type != d_type)`。当 （`c_type` 不属于 `valid_dtypes_for_c`） 或 （（`d_type` 不属于 `FP8_TYPES`） 且 （`c_type` 不等于 `d_type`）） 成立时，转到局部返回分支。 [sm90_utils.py 第 545 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L545)

<a id="read-bb54c5289138a7"></a> `c_type not in valid_dtypes_for_c or (d_type not in FP8_TYPES and c_type != d_type)`。当 （`c_type` 不属于 `valid_dtypes_for_c`） 或 （（`d_type` 不属于 `FP8_TYPES`） 且 （`c_type` 不等于 `d_type`）） 成立时，转到局部返回分支。 [sm90_utils.py 第 545 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L545)

<a id="read-073a7f0c0672b2"></a> `cta_shape[0] < 64 or cta_shape[0] % 64 != 0`。当 （`cta_shape[0]` 小于 `64`） 或 （`cta_shape[0] % 64` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 322 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L322)

<a id="read-5756d31a11cf63"></a> `cta_shape[0] < 64 or cta_shape[0] % 64 != 0`。当 （`cta_shape[0]` 小于 `64`） 或 （`cta_shape[0] % 64` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 322 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L322)

<a id="read-09631b8c3e5707"></a> `cta_shape[0] < 64 or cta_shape[0] % 64 != 0`。当 （`cta_shape[0]` 小于 `64`） 或 （`cta_shape[0] % 64` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 322 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L322)

<a id="read-059f3f2b43ae44"></a> `cta_shape[0] > 256 or cta_shape[1] > 256 or cta_shape[2] > 256`。当 （`cta_shape[0]` 大于 `256`） 或 （`cta_shape[1]` 大于 `256`） 或 （`cta_shape[2]` 大于 `256`） 成立时，返回 False。 [sm90_utils.py 第 352 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L352)

<a id="read-afd14e233573ba"></a> `cta_shape[0] > 256 or cta_shape[1] > 256 or cta_shape[2] > 256`。当 （`cta_shape[0]` 大于 `256`） 或 （`cta_shape[1]` 大于 `256`） 或 （`cta_shape[2]` 大于 `256`） 成立时，返回 False。 [sm90_utils.py 第 352 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L352)

<a id="read-083a3df6791868"></a> `cta_shape[0] > 256 or cta_shape[1] > 256 or cta_shape[2] > 256`。当 （`cta_shape[0]` 大于 `256`） 或 （`cta_shape[1]` 大于 `256`） 或 （`cta_shape[2]` 大于 `256`） 成立时，返回 False。 [sm90_utils.py 第 352 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L352)

<a id="read-13b3afa319fb1d"></a> `cta_shape[1] < 16 or cta_shape[1] % 8 != 0`。当 （`cta_shape[1]` 小于 `16`） 或 （`cta_shape[1] % 8` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 328 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L328)

<a id="read-af725a0ea68354"></a> `cta_shape[1] < 16 or cta_shape[1] % 8 != 0`。当 （`cta_shape[1]` 小于 `16`） 或 （`cta_shape[1] % 8` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L328)

<a id="read-dda4a439d6036d"></a> `cta_shape[1] < 16 or cta_shape[1] % 8 != 0`。当 （`cta_shape[1]` 小于 `16`） 或 （`cta_shape[1] % 8` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 328 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L328)

<a id="read-1dba045bed6b5c"></a> `cta_shape[2] < 16 or cta_shape[2] % 8 != 0`。当 （`cta_shape[2]` 小于 `16`） 或 （`cta_shape[2] % 8` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 335 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L335)

<a id="read-e4f91b3ba27077"></a> `cta_shape[2] < 16 or cta_shape[2] % 8 != 0`。当 （`cta_shape[2]` 小于 `16`） 或 （`cta_shape[2] % 8` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L335)

<a id="read-28c71601939418"></a> `cta_shape[2] < 16 or cta_shape[2] % 8 != 0`。当 （`cta_shape[2]` 小于 `16`） 或 （`cta_shape[2] % 8` 不等于 `0`） 成立时，返回 False。 [sm90_utils.py 第 335 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L335)

<a id="read-9450807d9ae6ec"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [sm90_utils.py 第 661 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L661)

<a id="read-d9d2cad75659d5"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [sm90_utils.py 第 711 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L711)

<a id="read-67a8f4e8464b7e"></a> `grouped`。当 `grouped` 成立时，转到局部返回分支。 [sm90_utils.py 第 711 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L711)

<a id="read-385c0ccc9e328e"></a> `is_fp16 and cluster_shape[0] >= 256 and (cluster_shape[1] >= 256) and (cluster_shape[2] >= 128)`。当 （`is_fp16`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `128`） 成立时，返回 False。 [sm90_utils.py 第 348 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L348)

<a id="read-4f6bd2c87410c0"></a> `is_fp16 and cluster_shape[0] >= 256 and (cluster_shape[1] >= 256) and (cluster_shape[2] >= 128)`。当 （`is_fp16`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `128`） 成立时，返回 False。 [sm90_utils.py 第 348 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L348)

<a id="read-92528f65816818"></a> `is_fp16 and cluster_shape[0] >= 256 and (cluster_shape[1] >= 256) and (cluster_shape[2] >= 128)`。当 （`is_fp16`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `128`） 成立时，返回 False。 [sm90_utils.py 第 348 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L348)

<a id="read-615db9c5729541"></a> `is_fp32 and (cluster_shape[0] >= 128 or cluster_shape[1] >= 128) and (cluster_shape[2] >= 128)`。当 （`is_fp32`） 且 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `128`） 成立时，返回 False。 [sm90_utils.py 第 342 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L342)

<a id="read-a44d8dd3141542"></a> `is_fp32 and (cluster_shape[0] >= 128 or cluster_shape[1] >= 128) and (cluster_shape[2] >= 128)`。当 （`is_fp32`） 且 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `128`） 成立时，返回 False。 [sm90_utils.py 第 342 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L342)

<a id="read-49c93e59a20ffd"></a> `is_fp32 and (cluster_shape[0] >= 128 or cluster_shape[1] >= 128) and (cluster_shape[2] >= 128)`。当 （`is_fp32`） 且 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `128`） 成立时，返回 False。 [sm90_utils.py 第 342 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L342)

<a id="read-3879c820345b71"></a> `is_fp32 and cluster_shape[0] >= 256 and (cluster_shape[1] >= 256) and (cluster_shape[2] >= 64)`。当 （`is_fp32`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `64`） 成立时，返回 False。 [sm90_utils.py 第 345 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L345)

<a id="read-8d751e904eede9"></a> `is_fp32 and cluster_shape[0] >= 256 and (cluster_shape[1] >= 256) and (cluster_shape[2] >= 64)`。当 （`is_fp32`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `64`） 成立时，返回 False。 [sm90_utils.py 第 345 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L345)

<a id="read-3a6721f6e3d466"></a> `is_fp32 and cluster_shape[0] >= 256 and (cluster_shape[1] >= 256) and (cluster_shape[2] >= 64)`。当 （`is_fp32`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `64`） 成立时，返回 False。 [sm90_utils.py 第 345 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L345)

<a id="read-e1e5521bd08982"></a> `not is_aligned`。当 以下条件不成立（`is_aligned`） 成立时，转到局部返回分支。 [sm90_utils.py 第 365 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L365)

<a id="read-26253d21286e44"></a> `not is_aligned`。当 以下条件不成立（`is_aligned`） 成立时，转到局部返回分支。 [sm90_utils.py 第 495 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L495)

<a id="read-504a3e54906040"></a> `not is_aligned`。当 以下条件不成立（`is_aligned`） 成立时，转到局部返回分支。 [sm90_utils.py 第 365 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L365)

<a id="read-09c5e4e54d609b"></a> `not is_aligned`。当 以下条件不成立（`is_aligned`） 成立时，转到局部返回分支。 [sm90_utils.py 第 502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L502)

<a id="read-d8d69ca703c792"></a> `not is_aligned`。当 以下条件不成立（`is_aligned`） 成立时，转到局部返回分支。 [sm90_utils.py 第 365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L365)

<a id="read-0bdb3892cceffa"></a> `not is_aligned`。当 以下条件不成立（`is_aligned`） 成立时，转到局部返回分支。 [sm90_utils.py 第 502 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L502)

<a id="read-b3ca83bfa8d520"></a> `not is_tile_desc_valid(tile_description)`。当 以下条件不成立（`is_tile_desc_valid(tile_description)`） 成立时，转到局部返回分支。 [sm90_utils.py 第 444 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L444)

<a id="read-d8386d94d345a0"></a> `not is_tile_desc_valid(tile_description)`。当 以下条件不成立（`is_tile_desc_valid(tile_description)`） 成立时，转到局部返回分支。 [sm90_utils.py 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L451)

<a id="read-c6c774e87093fd"></a> `not is_tile_desc_valid(tile_description)`。当 以下条件不成立（`is_tile_desc_valid(tile_description)`） 成立时，转到局部返回分支。 [sm90_utils.py 第 451 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L451)

<a id="read-860c129a578d5d"></a> `sizeof...(Ts) > 0`。该模板的必要谓词：`sizeof...(Ts)` 必须大于 `0`。 [type_traits.hpp 第 51 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/utils/type_traits.hpp#L51)

<a id="read-98ea597049b0fe"></a> `tile_description.minimum_compute_capability != 90 or tile_description.maximum_compute_capability != 90`。当 （`tile_description.minimum_compute_capability` 不等于 `90`） 或 （`tile_description.maximum_compute_capability` 不等于 `90`） 成立时，返回 False。 [sm90_utils.py 第 282 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L282)

<a id="read-ec11a882df29b9"></a> `tile_description.minimum_compute_capability != 90 or tile_description.maximum_compute_capability != 90`。当 （`tile_description.minimum_compute_capability` 不等于 `90`） 或 （`tile_description.maximum_compute_capability` 不等于 `90`） 成立时，返回 False。 [sm90_utils.py 第 282 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L282)

<a id="read-f7f57221c251bc"></a> `tile_description.minimum_compute_capability != 90 or tile_description.maximum_compute_capability != 90`。当 （`tile_description.minimum_compute_capability` 不等于 `90`） 或 （`tile_description.maximum_compute_capability` 不等于 `90`） 成立时，返回 False。 [sm90_utils.py 第 282 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L282)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
