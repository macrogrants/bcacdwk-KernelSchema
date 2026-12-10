# PORTABLE · 库调用的实际操作数（58）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-d8573c2b24e527"></a> `TestCopyMatchingTypes`。用测试框架比较两个值相等。本处实参 `(d, dref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L127)

<a id="site-98329b59165888"></a> `TestCopyMatchingTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(d_result, d.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L128)

<a id="site-356ce2d3122e8d"></a> `TestCopyMixedTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L141)

<a id="site-78c70cd4bdf45c"></a> `TestCopyMixedTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L143)

<a id="site-17f757722f71ba"></a> `TestCopyMixedTypes`。用测试框架比较两个值相等。本处实参 `(h, href)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L144)

<a id="site-2bc406ce1a6088"></a> `TestCopyMixedTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, h.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L145)

<a id="site-248da1a1a74409"></a> `TestCopyMixedTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L148)

<a id="site-f44cfe5c481a83"></a> `TestCopyMixedTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L150)

<a id="site-8f06098e632277"></a> `TestCopyMixedTypes`。用测试框架比较两个值相等。本处实参 `(d, dref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L151)

<a id="site-f474e188676bb3"></a> `TestCopyMixedTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(d_result, d.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L152)

<a id="site-4a1b473c6e1799"></a> `TestCopyVectorBool`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L162)

<a id="site-b0167d7358d200"></a> `TestCopyVectorBool`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L163)

<a id="site-b90522edc7e585"></a> `TestCopyVectorBool`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L168)

<a id="site-29bb3b46a55831"></a> `TestCopyVectorBool`。用测试框架比较两个值相等。本处实参 `(h, href)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L169)

<a id="site-58acc0b8dfa87f"></a> `TestCopyVectorBool`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L171)

<a id="site-b2a5d70b7983ad"></a> `TestCopyVectorBool`。用测试框架比较两个值相等。本处实参 `(d, dref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L172)

<a id="site-5d1cae5fec787d"></a> `TestCopyListTo`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L189)

<a id="site-fd83c1a75017b7"></a> `TestCopyListTo`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v_result, v.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L190)

<a id="site-8b11b95b1e23d7"></a> `TestCopyListTo`。用测试框架比较两个值相等。本处实参 `(l.size(), 5lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L196)

<a id="site-7da969345095ed"></a> `TestCopyListTo`。用测试框架比较两个值相等。本处实参 `(*iter, T(0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L199)

<a id="site-344a1417b1f6b2"></a> `TestCopyListTo`。用测试框架比较两个值相等。本处实参 `(*iter, T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L201)

<a id="site-37e808a6679f6f"></a> `TestCopyListTo`。用测试框架比较两个值相等。本处实参 `(*iter, T(2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L203)

<a id="site-24c006d834fd24"></a> `TestCopyListTo`。用测试框架比较两个值相等。本处实参 `(*iter, T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L205)

<a id="site-18eba7dff8a01c"></a> `TestCopyListTo`。用测试框架比较两个值相等。本处实参 `(*iter, T(4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L207)

<a id="site-96696ea37b075b"></a> `TestCopyIfSimple`。用测试框架比较两个值相等。本处实参 `(ref, dest)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L251)

<a id="site-fa5a486cabf465"></a> `TestCopyIfSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(dest.end(), dest_end)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L252)

<a id="site-06efb332c5a2a4"></a> `TestCopyIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L259)

<a id="site-2a91714cd6dc2d"></a> `TestCopyIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L260)

<a id="site-f0fc7158f5e23f"></a> `TestCopyIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L266)

<a id="site-c2cd847e3c5383"></a> `TestCopyIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L267)

<a id="site-2be3b3ab465953"></a> `TestCopyIf`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L275)

<a id="site-c1dfa216651736"></a> `TestCopyIfIntegral`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L283)

<a id="site-e7604a2c72bf96"></a> `TestCopyIfIntegral`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L284)

<a id="site-61d6b13492e1d8"></a> `TestCopyIfIntegral`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L291)

<a id="site-f699a46bc333bb"></a> `TestCopyIfIntegral`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L292)

<a id="site-172db38a4c82d5"></a> `TestCopyIfIntegral`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L300)

<a id="site-402eed965a08ce"></a> `TestCopyIfIntegral`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L305)

<a id="site-2646dd47a74c02"></a> `TestCopyIfIntegral`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L306)

<a id="site-6995ac387ac86c"></a> `TestCopyIfIntegral`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L314)

<a id="site-77ace00cab1fb1"></a> `TestCopyIfSequence`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L322)

<a id="site-65d1f6a491d88f"></a> `TestCopyIfSequence`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L324)

<a id="site-a0aef1dcb8e24d"></a> `TestCopyIfSequence`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L332)

<a id="site-48eb1e57282931"></a> `TestCopyIfSequence`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L333)

<a id="site-759fbdacb2ffa7"></a> `TestCopyIfSequence`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L341)

<a id="site-bba5622d50fb44"></a> `TestCopyIfSequence`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L346)

<a id="site-dee49ca4ea545a"></a> `TestCopyIfSequence`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L347)

<a id="site-057b809ad1d76a"></a> `TestCopyIfSequence`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L355)

<a id="site-54eefc64080890"></a> `TestCopyIfStencilSimple`。用测试框架比较两个值相等。本处实参 `(ref, dest)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L373)

<a id="site-549bb5d8609b3b"></a> `TestCopyIfStencilSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(dest.end(), dest_end)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L374)

<a id="site-a0fd34be449cf8"></a> `TestCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L381)

<a id="site-12e524d377b825"></a> `TestCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L383)

<a id="site-d3c4881b618c95"></a> `TestCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L386)

<a id="site-594d4815a4ef26"></a> `TestCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L387)

<a id="site-d1d77e99571518"></a> `TestCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L393)

<a id="site-83995577fc01f5"></a> `TestCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L394)

<a id="site-0e3521255712c6"></a> `TestCopyIfStencil`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L402)

<a id="site-3dcd2089d02821"></a> `TestCopyIfNonTrivial`。用测试框架比较两个值相等。本处实参 `(42, initialized.field)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L474)

<a id="site-8a683823ea935b"></a> `TestCopyIfNonTrivial`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<object_with_non_trivial_ctor>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L480)

<a id="site-891d324473a217"></a> `TestCopyIfNonTrivial`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<object_with_non_trivial_ctor>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L481)

<a id="site-760eddd1d11767"></a> `TestCopyIfNonTrivial`。用测试框架比较两个值相等。本处实参 `(ia, ib)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L492)

<a id="site-343128f713f112"></a> `TestCopyCountingIterator`。用测试框架比较两个值相等。本处实参 `(vec[0], 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L508)

<a id="site-8809404c95bda2"></a> `TestCopyCountingIterator`。用测试框架比较两个值相等。本处实参 `(vec[1], 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L509)

<a id="site-f2114627fc2d95"></a> `TestCopyCountingIterator`。用测试框架比较两个值相等。本处实参 `(vec[2], 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L510)

<a id="site-b479855c3daf7e"></a> `TestCopyCountingIterator`。用测试框架比较两个值相等。本处实参 `(vec[3], 4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L511)

<a id="site-1fdb24ff7ece4b"></a> `TestCopyZipIterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(v1.begin(), v2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L535)

<a id="site-9b6f2583457fe1"></a> `TestCopyZipIterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(v1.end(), v2.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L536)

<a id="site-a0c4354823f395"></a> `TestCopyZipIterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(v3.begin(), v4.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L537)

<a id="site-4fca58bb321a7d"></a> `TestCopyZipIterator`。用测试框架比较两个值相等。本处实参 `(v1, v3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L539)

<a id="site-ab6e1956c30782"></a> `TestCopyZipIterator`。用测试框架比较两个值相等。本处实参 `(v2, v4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L540)

<a id="site-becb247d6a7e8d"></a> `TestCopyConstantIteratorToZipIterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(v1.begin(), v2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L554)

<a id="site-6176d7d6ac42cc"></a> `TestCopyConstantIteratorToZipIterator`。用测试框架比较两个值相等。本处实参 `(v1, ref1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L558)

<a id="site-7692c4582f3c6b"></a> `TestCopyConstantIteratorToZipIterator`。用测试框架比较两个值相等。本处实参 `(v2, ref2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L559)

<a id="site-e8fd9b36a6d6d6"></a> `TestCopyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L572)

<a id="site-7f3827a61c3345"></a> `TestCopyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L577)

<a id="site-e586f16a03a1d8"></a> `TestCopyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L590)

<a id="site-f31c8626875f5b"></a> `TestCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L592)

<a id="site-cfa01ea62303ae"></a> `TestCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L592)

<a id="site-265ad33c6cc4b0"></a> `TestCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L592)

<a id="site-52159c426897c8"></a> `TestCopyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L594)

<a id="site-975e69a377f47f"></a> `TestCopyIfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L607)

<a id="site-893a7eaf373c7f"></a> `TestCopyIfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L612)

<a id="site-da74f489a44956"></a> `TestCopyIfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L625)

<a id="site-39a9bd8015d9c0"></a> `TestCopyIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L628)

<a id="site-bb3f359e62d749"></a> `TestCopyIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L628)

<a id="site-50c94dfc858117"></a> `TestCopyIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L628)

<a id="site-fb602097c58cec"></a> `TestCopyIfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L630)

<a id="site-8f144e03a84c34"></a> `TestCopyIfStencilDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L644)

<a id="site-0a3c0fc9354682"></a> `TestCopyIfStencilDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L649)

<a id="site-ccae76b9397e12"></a> `TestCopyIfStencilDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L662)

<a id="site-efe4dfa91bfbbf"></a> `TestCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L665)

<a id="site-a3ee07e3bb0e43"></a> `TestCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L665)

<a id="site-d88f57bc1b6f8f"></a> `TestCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L666)

<a id="site-cd2cebd629d08c"></a> `TestCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L666)

<a id="site-30a19b2bd2ae18"></a> `TestCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L667)

<a id="site-24a3de054bd013"></a> `TestCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L667)

<a id="site-a6793e068c7164"></a> `TestCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L668)

<a id="site-b8f64d9bb5d52a"></a> `TestCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L668)

<a id="site-7a65433017e700"></a> `TestCopyIfStencilDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L671)

<a id="site-ee249f5ef86238"></a> `TestCopyWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, end), 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L752)

<a id="site-1269c27105fa50"></a> `TestCopyWithBigIndexesHelper`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L754)

<a id="site-a8b9ad1193938d"></a> `TestCopyWithBigIndexesHelper`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(has_executed)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L757)

<a id="site-d06f19a7c67c3b"></a> `TestCopyWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(has_executed_h, true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L764)

<a id="site-e58e08b046aade"></a> `_TestStableSortByKeyWithLargeKeys`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<FixedVector<int, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys.cu#L11)

<a id="site-03aa6ac03314f5"></a> `_TestStableSortByKeyWithLargeKeys`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys.cu#L12)

<a id="site-d2e29e44efa8e9"></a> `_TestStableSortByKeyWithLargeKeys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<FixedVector<int, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys.cu#L22)

<a id="site-326d6f39cf2498"></a> `_TestStableSortByKeyWithLargeKeys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys.cu#L23)

<a id="site-74139c8eb8b977"></a> `_TestStableSortByKeyWithLargeKeys`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys.cu#L28)

<a id="site-2dabb629cd28ba"></a> `_TestStableSortByKeyWithLargeKeys`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_vals, d_vals)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys.cu#L29)

<a id="site-1b54ba2e15ccd0"></a> `registerCheckP2PConnection`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTransports[0]->canConnect(&canConnect, comm, graph, myInfo, peerInfo))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L25)

<a id="site-5004d8a1e2d0ee"></a> `ncclRegisterCollNvlsBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNvlsRegResourcesQuery(comm, info, &recChannels))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L98)

<a id="site-787205f8bcddf1"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(registerCheckP2PConnection(comm, peerConn, &comm->graphs[NCCL_ALGO_COLLNET_DIRECT], peer, &needReg))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L211)

<a id="site-aca437ce6d7e56"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRegFind(comm, info->recvbuff, recvbuffSize, &recvRegRecord))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L291)

<a id="site-9dab678ab42a16"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRegFind(comm, info->sendbuff, sendbuffSize, &sendRegRecord))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L293)

<a id="site-7d9d2788cf6c21"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&sendNetConns, comm->nChannels))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L295)

<a id="site-44a6dd46ebfc04"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&sendNetHandles, comm->nChannels))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L296)

<a id="site-44caf663bbcd7f"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&recvNetConns, comm->nChannels))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L297)

<a id="site-43f744291ec1ba"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&recvNetHandles, comm->nChannels))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L298)

<a id="site-235bce5d83e076"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&srecvNetHandles, comm->nChannels))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L299)

<a id="site-8fdc7e6b394a11"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRegFind(comm, info->recvbuff, recvbuffSize, &recvRegRecord))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L389)

<a id="site-a173a9f17e5f55"></a> `ncclRegisterCollBuffers`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(registerCheckP2PConnection(comm, recvConn, &comm->graphs[info->algorithm], peer, &peerNeedReg))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/coll_reg.cc#L410)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
