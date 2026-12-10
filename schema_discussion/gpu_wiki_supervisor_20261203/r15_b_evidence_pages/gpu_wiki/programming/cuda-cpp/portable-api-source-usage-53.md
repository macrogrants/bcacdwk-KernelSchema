# PORTABLE · 库调用的实际操作数（53）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-91b699221b4cdb"></a> `TestSortDescendingKeyValue`。用测试框架比较两个值相等。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L100)

<a id="site-fd77eea8f02988"></a> `TestSortDescendingKeyValue`。用测试框架比较两个值相等。本处实参 `(h_values, d_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L101)

<a id="site-23d4c25ad6260a"></a> `TestSortByKeyBool`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L109)

<a id="site-49f74b097aa5bb"></a> `TestSortByKeyBool`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L110)

<a id="site-94db7e5ad930aa"></a> `TestSortByKeyBool`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L112)

<a id="site-c1fcdf2316bfa0"></a> `TestSortByKeyBool`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L113)

<a id="site-2bad17663539f6"></a> `TestSortByKeyBool`。用测试框架比较两个值相等。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L118)

<a id="site-a2fe08281d5622"></a> `TestSortByKeyBool`。用测试框架比较两个值相等。本处实参 `(h_values, d_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L119)

<a id="site-24df450e0b69ae"></a> `TestSortByKeyBoolDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L127)

<a id="site-ed6793dba6a989"></a> `TestSortByKeyBoolDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L128)

<a id="site-aa83aa77940bb5"></a> `TestSortByKeyBoolDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L130)

<a id="site-0012925d55ce8f"></a> `TestSortByKeyBoolDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L131)

<a id="site-ae979dd1e1974f"></a> `TestSortByKeyBoolDescending`。用测试框架比较两个值相等。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L136)

<a id="site-a9252e500a9f8c"></a> `TestSortByKeyBoolDescending`。用测试框架比较两个值相等。本处实参 `(h_values, d_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L137)

<a id="site-a2b70661240127"></a> `Tensor4DPermute0213RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L144)

<a id="site-23e5a321fdd70b"></a> `Tensor4DPermute0213RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L145)

<a id="site-ebd2895b47f847"></a> `Tensor4DPermute0213ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L219)

<a id="site-e2292b995262e3"></a> `Tensor4DPermute0213ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L220)

<a id="site-f0506269b6182d"></a> `Tensor4DPermuteBMM0213RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L360)

<a id="site-2d3ee9dc2c6d0a"></a> `Tensor4DPermuteBMM0321ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L495)

<a id="site-bdc30145fceae4"></a> `Tensor5DPermute20314RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L572)

<a id="site-db04c6805e1dd0"></a> `Tensor5DPermute20314RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T2 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L573)

<a id="site-819941a0afdd20"></a> `Tensor5DPermute20314RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L637)

<a id="site-b9fb05be623e2b"></a> `Tensor5DPermute20314RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T1 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L638)

<a id="site-ea1982c11fbdfd"></a> `Tensor5DPermute02413ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L711)

<a id="site-3e4286d706bfc4"></a> `Tensor5DPermute02413ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T2 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L712)

<a id="site-a8341e73e98299"></a> `Tensor5DPermute02413ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L775)

<a id="site-f1d0b79c634362"></a> `Tensor5DPermute02413ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T1 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/permute.h#L776)

<a id="site-4405a0549d7e3e"></a> `TestMergeByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_key.end(), ends.first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L30)

<a id="site-99fe78153269f8"></a> `TestMergeByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_val.end(), ends.second)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L31)

<a id="site-f88336430798a2"></a> `TestMergeByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_key, result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L32)

<a id="site-9cf886104f33b1"></a> `TestMergeByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_val, result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L33)

<a id="site-7abd916cb35345"></a> `TestMergeByKeyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L60)

<a id="site-51dda82ebb5c53"></a> `TestMergeByKeyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L66)

<a id="site-0dded125866b8d"></a> `TestMergeByKeyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L93)

<a id="site-8d1bedf49081f3"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L96)

<a id="site-f1acb20f131501"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L96)

<a id="site-06b2605f67c604"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L97)

<a id="site-a6737d5f5e4d6b"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L97)

<a id="site-804de4b7ab39fd"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L98)

<a id="site-17aa9b03ed62ff"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L98)

<a id="site-66665510b24ca4"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L99)

<a id="site-6702e11d41ecc9"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L99)

<a id="site-f16c4fe88098b0"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L100)

<a id="site-499bd54f139595"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L100)

<a id="site-c39b7e16b226b5"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L101)

<a id="site-ac52023b37d9f7"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L101)

<a id="site-414e98d0313c16"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L102)

<a id="site-4956a708b0d147"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L102)

<a id="site-b46b6a05a188ec"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L103)

<a id="site-0239efc22303d6"></a> `TestMergeByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L103)

<a id="site-fa12fae1a54c4f"></a> `TestMergeByKeyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L105)

<a id="site-6f7e707ec06faa"></a> `TestMergeByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L137)

<a id="site-d8429c875f5285"></a> `TestMergeByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L138)

<a id="site-79e4c6bdd251fb"></a> `TestMergeByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L140)

<a id="site-e878a9d6b88472"></a> `TestMergeByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L141)

<a id="site-463914bc9cd51d"></a> `TestMergeByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L156)

<a id="site-02233036b13718"></a> `TestMergeByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L157)

<a id="site-cb572fa84aff83"></a> `TestMergeByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L159)

<a id="site-1a91cfe72e79fb"></a> `TestMergeByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L160)

<a id="site-874b5a30cca5c0"></a> `TestMergeByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L162)

<a id="site-f49f92b3db09be"></a> `TestMergeByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L163)

<a id="site-c2ef22b9310f3f"></a> `TestMergeByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L165)

<a id="site-de2d4f3b936af6"></a> `TestMergeByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L166)

<a id="site-0df28a752ead1c"></a> `TestMergeByKey`。用测试框架比较两个值相等。本处实参 `(h_result_keys, d_result_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L193)

<a id="site-39c94e8f4d21d3"></a> `TestMergeByKey`。用测试框架比较两个值相等。本处实参 `(h_result_vals, d_result_vals)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L194)

<a id="site-49f3123b55fabf"></a> `TestMergeByKey`。用测试框架比较两个值相等。本处实参 `(true, h_end.first == h_result_keys.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L195)

<a id="site-60fc1242ae118b"></a> `TestMergeByKey`。用测试框架比较两个值相等。本处实参 `(true, h_end.second == h_result_vals.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L196)

<a id="site-8fe28352ad302a"></a> `TestMergeByKey`。用测试框架比较两个值相等。本处实参 `(true, d_end.first == d_result_keys.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L197)

<a id="site-f21af8cf5bbffb"></a> `TestMergeByKey`。用测试框架比较两个值相等。本处实参 `(true, d_end.second == d_result_vals.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L198)

<a id="site-eec843eab5d5f5"></a> `TestMergeByKeyToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L215)

<a id="site-ea93a3efb8d8dc"></a> `TestMergeByKeyToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L216)

<a id="site-4a2eb887e8cc73"></a> `TestMergeByKeyToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L218)

<a id="site-a54ff23974a1a5"></a> `TestMergeByKeyToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L219)

<a id="site-67c3f708ed20c9"></a> `TestMergeByKeyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L230)

<a id="site-aebaad8d9053e0"></a> `TestMergeByKeyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L231)

<a id="site-62e3043f02ebfe"></a> `TestMergeByKeyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L240)

<a id="site-72bd7f3947f7b6"></a> `TestMergeByKeyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L241)

<a id="site-0669d06c5f135b"></a> `TestMergeByKeyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result.first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L245)

<a id="site-89fcb057238d31"></a> `TestMergeByKeyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result.second)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L246)

<a id="site-7abcec3a596e9f"></a> `TestMergeByKeyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result.first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L247)

<a id="site-f8a11cabefb74c"></a> `TestMergeByKeyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result.second)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L248)

<a id="site-78eb17c96ece47"></a> `TestMergeByKeyFromCuDFDremel`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L285)

<a id="site-f99766fc836b80"></a> `TestMergeByKeyFromCuDFDremel`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L286)

<a id="site-a3c8ddf69b708d"></a> `TestMergeByKeyFromCuDFDremel`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L288)

<a id="site-a2703bc24423b1"></a> `TestMergeByKeyFromCuDFDremel`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L289)

<a id="site-3b4c35e36063f9"></a> `TestMergeByKeyFromCuDFDremel`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L290)

<a id="site-382de643b0760c"></a> `TestMergeByKeyFromCuDFDremel`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L291)

<a id="site-8c196256d0aa54"></a> `TestMergeByKeyFromCuDFDremel`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(input_parent_rep_it, input_parent_def_it)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L298)

<a id="site-90c0fc7650e962"></a> `TestMergeByKeyFromCuDFDremel`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(temp_rep_vals.begin(), temp_def_vals.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L299)

<a id="site-7f4ea269526d64"></a> `TestMergeByKeyFromCuDFDremel`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(rep_level.begin(), def_level.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L300)

<a id="site-e833eb7f3ef0ae"></a> `TestMergeByKeyFromCuDFDremel`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L309)

<a id="site-c4eda8e31999bb"></a> `TestMergeByKeyFromCuDFDremel`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L312)

<a id="site-00f90b94b1ea4b"></a> `TestMergeByKeyFromCuDFDremel`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L315)

<a id="site-843f80321553f1"></a> `TestMergeByKeyFromCuDFDremel`。用测试框架比较两个值相等。本处实参 `(reference_rep_level, rep_level)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L318)

<a id="site-8cd779fdc10f7a"></a> `TestMergeByKeyFromCuDFDremel`。用测试框架比较两个值相等。本处实参 `(reference_def_level, def_level)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L319)

<a id="site-a3f7d82f3c6fda"></a> `template <typename T = void> device_ptr<T> device_malloc`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/device_malloc.h#L65)

<a id="site-9e55df606de1c6"></a> `template <typename T = void> device_ptr<T> device_malloc`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。本处实参 `(thrust::malloc<T>(s, n).get())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/device_malloc.h#L65)

<a id="site-2d49e490596e46"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_items_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_large_offsets.cu#L98)

<a id="site-02ecdfb6c3dbb2"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_initial_value.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_large_offsets.cu#L102)

<a id="site-1cccdc541a6496"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_items_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_large_offsets.cu#L141)

<a id="site-79ecfcf67040bf"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_items_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_large_offsets.cu#L145)

<a id="site-1662cdb6bc2187"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(f.test_and_set() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.flag/init.pass.cpp#L27)

<a id="site-c39ff4ab980e2a"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(f.test_and_set() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.flag/init.pass.cpp#L29)

<a id="site-2712058849b29c"></a> `ncclGinIbGdrGpuSupport`。查询当前 host 线程所选 device。本处实参 `(&cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L39)

<a id="site-ef0f924ee18bca"></a> `ncclGinIbInitType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbInitDevices(logFunction, nullptr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L76)

<a id="site-86b45076378742"></a> `ncclGinIbInitType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGinIbGdakiInit())`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L90)

<a id="site-53e44e7a009f3e"></a> `ncclGinIbInitType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGinIbGdrSupport(&gdrSupport, /*gdaki*/ true))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L92)

<a id="site-9df26da8887dbf"></a> `ncclGinIbInitType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGinIbGdrSupport(&gdrSupport, /*gdaki*/ false))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L100)

<a id="site-df0ea1dd0d94a1"></a> `ncclGinIbInitType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&netCommConfig, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L106)

<a id="site-e12b5acf519cf2"></a> `ncclGinIbAllGather`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.regMr(cComm->recvComm, recvBuf, cComm->nranks * len, NCCL_PTR_HOST, &rMhandle), status, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L137)

<a id="site-b522c58e3dd321"></a> `ncclGinIbAllGather`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.regMr(cComm->sendComm, recvBuf, cComm->nranks * len, NCCL_PTR_HOST, &sMhandle), status, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L141)

<a id="site-7892ba89212b91"></a> `ncclGinIbAllGather`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.isend(cComm->sendComm, (void *)((uintptr_t)recvBuf + speer * len), len, tag, sMhandle, NULL, &srequest), status, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L154)

<a id="site-c52067ff2569d2"></a> `ncclGinIbAllGather`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.irecv(cComm->recvComm, 1, &rbuf, &len, &tag, &rMhandle, NULL, &rrequest), status, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L159)

<a id="site-2c5ead1c9418a1"></a> `ncclGinIbAllGather`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.test(rrequest, &done, NULL), status, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L165)

<a id="site-d70468d686594c"></a> `ncclGinIbAllGather`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.test(srequest, &done, NULL), status, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L170)

<a id="site-be54e9396dc053"></a> `ncclGinIbAllToAll`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbMalloc((void **)&tmp_buf, cComm->nranks * cComm->nranks * len))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L192)

<a id="site-f0e81e57684fcd"></a> `ncclGinIbAllToAll`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(cComm->allGather(cComm, src_buf, tmp_buf, cComm->nranks * len), status, out)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L193)

<a id="site-82b7d793acbe97"></a> `ncclGinIbP2PBarrier`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbMalloc((void **)&dummy, cComm->nranks * sizeof(int)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L209)

<a id="site-928bea58509899"></a> `ncclGinIbP2PBarrier`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGinIbAllGather(cComm, dummy + cComm->rank, dummy, sizeof(int)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L210)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
