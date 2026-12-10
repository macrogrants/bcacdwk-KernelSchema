# PORTABLE copy · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-d96e4a1808746e7"></a> `basic`。排除以下情形（类型须能按字节作平凡复制；实际模板参数 `no_copy`）。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/uninitialized_copy/basic.cu#L46)

<a id="pred-c999ed4b0dbf3b9"></a> `basic`。排除以下情形（类型须能按字节作平凡复制；实际模板参数 `non_trivial`）。 [原特化第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/basic.cu#L50)

<a id="pred-d11d2e29ce1255c"></a> `basic`。排除以下情形（编译期类型判定 `is_trivially_default_constructible` 必须对 `no_construct` 成立）。 [原特化第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/uninitialized_copy/basic.cu#L55)

<a id="pred-11145435036ce02"></a> `basic`。排除以下情形（编译期类型判定 `is_trivially_relocatable` 必须对 `no_copy` 成立）。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/uninitialized_copy/basic.cu#L47)

<a id="pred-9b0093d8022de0b"></a> `basic`。排除以下情形（编译期类型判定 `is_trivially_relocatable` 必须对 `non_trivial` 成立）。 [原特化第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/basic.cu#L51)

<a id="pred-68cfd2d39943f36"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf)::__resource_t, cuda::mr::host_accessible` 成立）。 [原特化第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L165)

<a id="pred-48ae79e0981ed2f"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf)::__resource_t, other_property` 成立）。 [原特化第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L167)

<a id="pred-fd45e0df01fd5e6"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf2)::__resource_t, cuda::mr::host_accessible` 成立）。 [原特化第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L175)

<a id="pred-f373ac47b5de8d0"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf2)::__resource_t, other_property` 成立）。 [原特化第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L174)

<a id="pred-36f17cd59092ad9"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf3)::__resource_t, cuda::mr::host_accessible` 成立）。 [原特化第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L186)

<a id="pred-ab086c580f4f50e"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf4)::__resource_t, cuda::mr::host_accessible` 成立）。 [原特化第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L194)

<a id="pred-5c39e1eb9aba061"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf4)::__resource_t, other_property` 成立）。 [原特化第 193 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L193)

<a id="pred-01545eb89cadcc8"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf5)::__resource_t, cuda::mr::host_accessible` 成立）。 [原特化第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L204)

<a id="pred-d3d0bc04cfe4f12"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf6)::__resource_t, cuda::mr::host_accessible` 成立）。 [原特化第 212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L212)

<a id="pred-39d98c22b1ae0e2"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf6)::__resource_t, other_property` 成立）。 [原特化第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L211)

<a id="pred-2a3bf16d5f2012d"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf7)::__resource_t, cuda::mr::host_accessible` 成立）。 [原特化第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L222)

<a id="pred-3fcb7e07fff6f0a"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf7)::__resource_t, other_property` 成立）。 [原特化第 221 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L221)

<a id="pred-f2a836335e30e16"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf8)::__resource_t, cuda::mr::host_accessible` 成立）。 [原特化第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L230)

<a id="pred-3bd70c2ab9f4c54"></a> `copy`。排除以下情形（编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf8)::__resource_t, other_property` 成立）。 [原特化第 229 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L229)

<a id="pred-7ab55e43eee13a5"></a> `basic`。类型须能按字节作平凡复制；实际模板参数 `no_construct`。 [原特化第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/uninitialized_copy/basic.cu#L56)

<a id="pred-352acc7b45cf75c"></a> `copy`。缓冲区和输入必须相容；判定实参 `buf, input`。 [原特化第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L102)

<a id="pred-f2fc66fdb40ee7d"></a> `copy`。缓冲区和输入必须相容；判定实参 `buf, input`。 [原特化第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L110)

<a id="pred-aa2f3c393e0d557"></a> `copy`。缓冲区和输入必须相容；判定实参 `buf, input`。 [原特化第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L121)

<a id="pred-e8f97dd68059ae5"></a> `copy`。缓冲区和输入必须相容；判定实参 `buf, input`。 [原特化第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L129)

<a id="pred-a00e30ddc104889"></a> `copy`。缓冲区和输入必须相容；判定实参 `buf, input`。 [原特化第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L137)

<a id="pred-3490fba0a16494c"></a> `copy`。缓冲区和输入必须相容；判定实参 `buf, input`。 [原特化第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L145)

<a id="pred-a7d0a12ab97ef31"></a> `basic`。编译期类型判定 `is_trivially_default_constructible` 必须对 `no_copy` 成立。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/uninitialized_copy/basic.cu#L45)

<a id="pred-0c29b96eb257cb4"></a> `basic`。编译期类型判定 `is_trivially_relocatable` 必须对 `no_construct` 成立。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/uninitialized_copy/basic.cu#L57)

<a id="pred-552510ed5dfe9f2"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf)::__resource_t, cuda::mr::device_accessible` 成立。 [原特化第 163 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L163)

<a id="pred-76efadbfd897911"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf2)::__resource_t, cuda::mr::device_accessible` 成立。 [原特化第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L172)

<a id="pred-10b22a067fae962"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf3)::__resource_t, cuda::mr::device_accessible` 成立。 [原特化第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L183)

<a id="pred-429224dc1c48aeb"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf3)::__resource_t, other_property` 成立。 [原特化第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L185)

<a id="pred-2f7b5b8f859f6a9"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf4)::__resource_t, cuda::mr::device_accessible` 成立。 [原特化第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L191)

<a id="pred-4af185e5be9eabf"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf5)::__resource_t, cuda::mr::device_accessible` 成立。 [原特化第 201 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L201)

<a id="pred-cbcc66f8f47aaa4"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf5)::__resource_t, other_property` 成立。 [原特化第 203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L203)

<a id="pred-baec412ffe080f5"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf6)::__resource_t, cuda::mr::device_accessible` 成立。 [原特化第 209 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L209)

<a id="pred-7c781bf4c4a5ed5"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf7)::__resource_t, cuda::mr::device_accessible` 成立。 [原特化第 219 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L219)

<a id="pred-0c17568744814b5"></a> `copy`。编译期类型判定 `synchronous_resource_with` 必须对 `typename decltype(buf8)::__resource_t, cuda::mr::device_accessible` 成立。 [原特化第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/copy.cu#L227)

<a id="pred-d4f451139501e79"></a> `::__copy_bytes_impl`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，排除以下情形（编译期类型判定 `is_const` 必须对 `_DstTy` 成立）。 [原特化第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__algorithm/copy.h#L72)

<a id="pred-4e2c8ab33d3a546"></a> `::__copy_bytes_impl`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_constructible` 必须对 `_DstExtents, _SrcExtents` 成立。 [原特化第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__algorithm/copy.h#L114)

<a id="pred-fccaf1d563cadca"></a> `::__copy_bytes_impl`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，（类型须能按字节作平凡复制；实际模板参数 `_SrcTy`）且（类型须能按字节作平凡复制；实际模板参数 `_DstTy`）。 [原特化第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__algorithm/copy.h#L73)

<a id="pred-e59134ebb51cc78"></a> `::cooperative_copy`。条件分支 (total_elem % NumThreads != 0)，前项的 else 分支 生效时，（维度可以按该方向对应；判定实参 `common_domain_src, common_domain_dst`）或（维度可以按该方向对应；判定实参 `common_domain_dst, common_domain_src`）。 [原特化第 251 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/algorithm/cooperative_copy.hpp#L251)

<a id="pred-4940867b1eb50e5"></a> `::cooperative_copy`。条件分支 (total_elem % NumThreads != 0)，前项的 else 分支 生效时，（维度可以按该方向对应；判定实参 `common_domain_src, common_domain_dst`）或（维度可以按该方向对应；判定实参 `common_domain_dst, common_domain_src`）。 [原特化第 251 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/algorithm/cooperative_copy.hpp#L251)

<a id="pred-2745ad30a9a8647"></a> `::cooperative_copy`。条件分支 (total_elem % NumThreads != 0)，前项的 else 分支 生效时，（维度可以按该方向对应；判定实参 `common_domain_src, common_domain_dst`）或（维度可以按该方向对应；判定实参 `common_domain_dst, common_domain_src`）。 [原特化第 251 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L251)

<a id="pred-c4799dfccb560fb"></a> `::test_copy_constructor`。编译期类型判定 `is_copy_constructible` 必须对 `C` 成立。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/copy.pass.cpp#L27)

<a id="pred-5cdbdc067b7ddd7"></a> `::test_copy_constructor`。该表达式须保证不抛出异常；判定实参 `C{declval<const C&>()}`。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/copy.pass.cpp#L33)

[返回PORTABLE copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
