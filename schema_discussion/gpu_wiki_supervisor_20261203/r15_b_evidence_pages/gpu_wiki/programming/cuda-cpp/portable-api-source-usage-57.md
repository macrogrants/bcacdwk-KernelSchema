# PORTABLE · 库调用的实际操作数（57）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-748815f9cfa555"></a> `TestFindWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(distance_low_value, 16)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L254)

<a id="site-539640394dfe5e"></a> `TestFindWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(distance_high_value, (1ll << magnitude) - 18)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L255)

<a id="site-e03c3118e8429a"></a> `TestFindAsymmetricEquality`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L289)

<a id="site-0376efcabaf3e1"></a> `TestFindAsymmetricEquality`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L291)

<a id="site-0110e3fecc7ba8"></a> `TestFindAsymmetricEquality`。用测试框架比较两个值相等。本处实参 `(*result, 333)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L293)

<a id="site-ee2f7cba0052c3"></a> `TestFindAsymmetricEquality`。用测试框架比较两个值相等。本处实参 `(result - dv.begin(), 333)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L294)

<a id="site-a817cc1fdbfb34"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/tiled_range.cu#L70)

<a id="site-302f0ba2b3e257"></a> `dereference`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(this->base() < bijection.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/shuffle_iterator.h#L154)

<a id="site-4a9ae297cead61"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L27)

<a id="site-4265a5b401feda"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L28)

<a id="site-8610daa9769a98"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L29)

<a id="site-d73184a88a4737"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L31)

<a id="site-74faed267989b6"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L32)

<a id="site-2368070ad8acfb"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L33)

<a id="site-ed71a93477e694"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L39)

<a id="site-fbb1a44efe2d48"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L40)

<a id="site-c7eefa7b219327"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L41)

<a id="site-697c4326098ab3"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L42)

<a id="site-e72cecf3dc0dc6"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L43)

<a id="site-a1c256f740b27c"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L44)

<a id="site-b045e6f74d8e1b"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data1.begin(), h_data2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L50)

<a id="site-56283b2883445b"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data4.begin(), h_data5.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L52)

<a id="site-a3c5d0307175e3"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data1.begin(), d_data2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L60)

<a id="site-3af8bee99b4e1e"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data4.begin(), d_data5.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L62)

<a id="site-279c0bab0b3971"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data3, d_data3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L66)

<a id="site-2f884d32df5369"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data4, d_data4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L67)

<a id="site-55d8773421fab7"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data5, d_data5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L68)

<a id="site-4f5541010d080c"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L85)

<a id="site-658efbcbb88c61"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L86)

<a id="site-497fd7fff61b3c"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L87)

<a id="site-0989d5aefd9ed7"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L88)

<a id="site-8463c70a765739"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L89)

<a id="site-12225bd2f97aeb"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L90)

<a id="site-5d22e0fe64cfe6"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L91)

<a id="site-5b54988bb057b1"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L92)

<a id="site-f47425de722687"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data0.begin(), h_data0.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L96)

<a id="site-432f7eafe91ca6"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data0.end(), h_data0.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L97)

<a id="site-dd61d6d2212acc"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data1.begin(), h_data2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L98)

<a id="site-61e7804359e878"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data3.begin(), h_data4.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L99)

<a id="site-de727ebdd9f856"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data5.begin(), h_data6.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L100)

<a id="site-baf009c30ab91c"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data0.begin(), d_data0.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L106)

<a id="site-5656763203f2dc"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data0.end(), d_data0.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L107)

<a id="site-af2a493f60b21c"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data1.begin(), d_data2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L108)

<a id="site-a32b7be4d01afa"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data3.begin(), d_data4.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L109)

<a id="site-034fa92ad1d014"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data5.begin(), d_data6.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L110)

<a id="site-781e4d397b0daa"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data3, d_data3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L114)

<a id="site-e425b01d4f9a2a"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data4, d_data4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L115)

<a id="site-aee220868b2f82"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data5, d_data5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L116)

<a id="site-675b447fa44823"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data6, d_data6)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L117)

<a id="site-b5f1dff7db4280"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L122)

<a id="site-cfe146d25c8e7e"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L123)

<a id="site-25715dd0275c76"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L124)

<a id="site-55881001d34ca3"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L125)

<a id="site-11df48c29f89be"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L126)

<a id="site-6751a4e7866bd6"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L127)

<a id="site-931679a2b54f00"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L128)

<a id="site-b56ec0f3a13522"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L129)

<a id="site-19571070b31cfc"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(h_data1.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L132)

<a id="site-f87984e3362319"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(h_data2.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L133)

<a id="site-48bf763113b8fc"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(h_data3.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L134)

<a id="site-85bc20581c3286"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(h_data4.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L135)

<a id="site-fec5e2323a7446"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(h_data5.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L136)

<a id="site-d4f831eafd9a7e"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(h_data6.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L137)

<a id="site-a20b230ea2cae4"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_begin1, h_begin2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L140)

<a id="site-06e28fe2fdf579"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_begin1, h_begin2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L141)

<a id="site-b45ddfe9ff4b3a"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_begin4, h_begin5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L143)

<a id="site-3b974ec150e6ff"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_data1.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L147)

<a id="site-057b94fa5fed13"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_data2.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L148)

<a id="site-7988c0c7bfaff9"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_data3.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L149)

<a id="site-02535b267ab913"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_data4.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L150)

<a id="site-d21cff045e20b2"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_data5.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L151)

<a id="site-749c59f4e87efd"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_data6.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L152)

<a id="site-97faed5d9c13a9"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_begin1, d_begin2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L155)

<a id="site-fe156df55cd5eb"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_begin1, d_begin2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L156)

<a id="site-51e48f0929d24f"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_begin4, d_begin5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L158)

<a id="site-51bcc0f1963623"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data3, d_data3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L161)

<a id="site-07b4b814c6c55d"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data4, d_data4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L162)

<a id="site-4544139d2e83b4"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data5, d_data5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L163)

<a id="site-9a8fc4f2df7f73"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data6, d_data6)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L164)

<a id="site-4961f4d63791f5"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_variable_bits.cu#L19)

<a id="site-3e31fe94f1c0f3"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_variable_bits.cu#L27)

<a id="site-6e9e10a18da471"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_variable_bits.cu#L28)

<a id="site-bdc2a3646adfcb"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(reference, h_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_variable_bits.cu#L35)

<a id="site-38784113a68ee0"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_variable_bits.cu#L36)

<a id="site-f2a6edbfbeab3c"></a> `TestCopyFromConstIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L36)

<a id="site-22c20724206cdf"></a> `TestCopyFromConstIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L39)

<a id="site-38b37685e418a8"></a> `TestCopyFromConstIterator`。用测试框架比较两个值相等。本处实参 `(h, href)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L40)

<a id="site-5c064d4f4551c4"></a> `TestCopyFromConstIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, h.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L41)

<a id="site-83741ebbb571f9"></a> `TestCopyFromConstIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L44)

<a id="site-b2fb021357c8e1"></a> `TestCopyFromConstIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L46)

<a id="site-36e5ba5d31fcd0"></a> `TestCopyFromConstIterator`。用测试框架比较两个值相等。本处实参 `(d, dref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L47)

<a id="site-fe9c1271779144"></a> `TestCopyFromConstIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(d_result, d.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L48)

<a id="site-dd6e40e16c1120"></a> `TestCopyToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L56)

<a id="site-5569c03101e3fd"></a> `TestCopyToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L57)

<a id="site-3a6d534848c92c"></a> `TestCopyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L62)

<a id="site-e9f6abb0e06488"></a> `TestCopyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L65)

<a id="site-29ddca60ccfc39"></a> `TestCopyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L67)

<a id="site-12f82169b7369d"></a> `TestCopyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L68)

<a id="site-2a59074615c5e3"></a> `TestCopyToDiscardIteratorZipped`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L76)

<a id="site-26fb151f5a26ee"></a> `TestCopyToDiscardIteratorZipped`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L77)

<a id="site-e75f40b0c78e47"></a> `TestCopyToDiscardIteratorZipped`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L79)

<a id="site-08211a24a338bf"></a> `TestCopyToDiscardIteratorZipped`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L80)

<a id="site-f7aa11c5b62e8b"></a> `TestCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_input.begin(), h_input.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L91)

<a id="site-8797e73534ab5f"></a> `TestCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_input.end(), h_input.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L92)

<a id="site-038e2bfde38fc6"></a> `TestCopyToDiscardIteratorZipped`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L93)

<a id="site-70bce8cc4ecbc8"></a> `TestCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(thrust::make_discard_iterator(), h_output.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L93)

<a id="site-4a21b6919d37fa"></a> `TestCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_input.begin(), d_input.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L97)

<a id="site-2a963fc3fb95ea"></a> `TestCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_input.end(), d_input.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L98)

<a id="site-32cfc5414263ca"></a> `TestCopyToDiscardIteratorZipped`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L99)

<a id="site-c67113c3981f76"></a> `TestCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(thrust::make_discard_iterator(), d_output.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L99)

<a id="site-4efc5308a40ed5"></a> `TestCopyToDiscardIteratorZipped`。用测试框架比较两个值相等。本处实参 `(h_output, h_input)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L101)

<a id="site-d0300eb32b6771"></a> `TestCopyToDiscardIteratorZipped`。用测试框架比较两个值相等。本处实参 `(d_output, d_input)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L102)

<a id="site-591b4f26ce34df"></a> `TestCopyToDiscardIteratorZipped`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, cuda::std::get<0>(h_result.get_iterator_tuple()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L103)

<a id="site-b5119d36efda12"></a> `TestCopyToDiscardIteratorZipped`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, cuda::std::get<0>(d_result.get_iterator_tuple()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L104)

<a id="site-eee327a2d87e39"></a> `TestCopyMatchingTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L116)

<a id="site-404c43fbbf240a"></a> `TestCopyMatchingTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L118)

<a id="site-7d6533ad5860cd"></a> `TestCopyMatchingTypes`。用测试框架比较两个值相等。本处实参 `(h, href)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L119)

<a id="site-67fbf8abb64411"></a> `TestCopyMatchingTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, h.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L120)

<a id="site-d155a63224c2ed"></a> `TestCopyMatchingTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L123)

<a id="site-efb2df5adff7eb"></a> `TestCopyMatchingTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L126)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
