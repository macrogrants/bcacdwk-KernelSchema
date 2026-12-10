# get_sreg · 如何按操作数和 ISA 选择重载

读取具名 PTX special register；返回类型和是否另有 target 声明依该 register 的 wrapper。 CCCL 固定修订 87686768，按实际 operand 选择重载。标注的 ISA 码来自此版生成头和文档；函数指针测试检查实例化，选择的编译目标另需通过对应 ptxas。

<a id="w-62e6087d5d71a709"></a> **`get_sreg_tid_x`** 选择 `tid.x`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L10)

<a id="w-53cdd0c44efaa8c1"></a> **`get_sreg_tid_y`** 选择 `tid.y`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L18)

<a id="w-7822ead3dc95cb57"></a> **`get_sreg_tid_z`** 选择 `tid.z`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L26)

<a id="w-72079292d980c90b"></a> **`get_sreg_ntid_x`** 选择 `ntid.x`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L34)

<a id="w-3d608e965d7f8dee"></a> **`get_sreg_ntid_y`** 选择 `ntid.y`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L42)

<a id="w-d7eaf90d6d7f87a7"></a> **`get_sreg_ntid_z`** 选择 `ntid.z`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L50)

<a id="w-e1571a92d34a2714"></a> **`get_sreg_laneid`** 选择 `laneid`。 该版生成文档给出 PTX ISA 1.3，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L58)

<a id="w-546a58b5035991f2"></a> **`get_sreg_warpid`** 选择 `warpid`。 该版生成文档给出 PTX ISA 1.3，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L66)

<a id="w-24386bb1bb6bb986"></a> **`get_sreg_nwarpid`** 选择 `nwarpid`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L74)

<a id="w-738bfb120400fec0"></a> **`get_sreg_ctaid_x`** 选择 `ctaid.x`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L82)

<a id="w-9af8462d8aec513d"></a> **`get_sreg_ctaid_y`** 选择 `ctaid.y`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L90)

<a id="w-19ae3d937b13d04f"></a> **`get_sreg_ctaid_z`** 选择 `ctaid.z`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L98)

<a id="w-5c846c0a98c00214"></a> **`get_sreg_nctaid_x`** 选择 `nctaid.x`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L106)

<a id="w-d33ac78b4cdebc1d"></a> **`get_sreg_nctaid_y`** 选择 `nctaid.y`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L114)

<a id="w-ad38e054ae6b681c"></a> **`get_sreg_nctaid_z`** 选择 `nctaid.z`。 该版生成文档给出 PTX ISA 2.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L122)

<a id="w-b294759baa16d7da"></a> **`get_sreg_smid`** 选择 `smid`。 该版生成文档给出 PTX ISA 1.3，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L130)

<a id="w-d57c36fe5cd5482c"></a> **`get_sreg_nsmid`** 选择 `nsmid`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L138)

<a id="w-89661699fced7638"></a> **`get_sreg_gridid`** 选择 `gridid`。 该版生成文档给出 PTX ISA 3.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L146)

<a id="w-11ee8dddf205d42e"></a> **`get_sreg_is_explicit_cluster`** 选择 `is_explicit_cluster`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L154)

<a id="w-eb1805e0750651af"></a> **`get_sreg_clusterid_x`** 选择 `clusterid.x`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L162)

<a id="w-4e34eeac6a83c0d7"></a> **`get_sreg_clusterid_y`** 选择 `clusterid.y`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L170)

<a id="w-02ab533d97c4bc24"></a> **`get_sreg_clusterid_z`** 选择 `clusterid.z`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L178)

<a id="w-175d13a8e8734be1"></a> **`get_sreg_nclusterid_x`** 选择 `nclusterid.x`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L186)

<a id="w-ec25fb67f6c029a3"></a> **`get_sreg_nclusterid_y`** 选择 `nclusterid.y`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L194)

<a id="w-fc3571dd9b580163"></a> **`get_sreg_nclusterid_z`** 选择 `nclusterid.z`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L202)

<a id="w-d303370778f60ce7"></a> **`get_sreg_cluster_ctaid_x`** 选择 `cluster_ctaid.x`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L210)

<a id="w-8833aaa24ac7592e"></a> **`get_sreg_cluster_ctaid_y`** 选择 `cluster_ctaid.y`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L218)

<a id="w-119188cc1bd9734c"></a> **`get_sreg_cluster_ctaid_z`** 选择 `cluster_ctaid.z`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L226)

<a id="w-5f014f84d503abc8"></a> **`get_sreg_cluster_nctaid_x`** 选择 `cluster_nctaid.x`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L234)

<a id="w-845ead8d8ed45d24"></a> **`get_sreg_cluster_nctaid_y`** 选择 `cluster_nctaid.y`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L242)

<a id="w-e10eb97ccd200959"></a> **`get_sreg_cluster_nctaid_z`** 选择 `cluster_nctaid.z`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L250)

<a id="w-e1a8070d1461e090"></a> **`get_sreg_cluster_ctarank`** 选择 `cluster_ctarank`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L258)

<a id="w-7029976709cfdd0f"></a> **`get_sreg_cluster_nctarank`** 选择 `cluster_nctarank`。 该版生成文档给出 PTX ISA 7.8，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L266)

<a id="w-6a2d970c0ec4ea70"></a> **`get_sreg_lanemask_eq`** 选择 `lanemask_eq`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L274)

<a id="w-48eab506eb403f70"></a> **`get_sreg_lanemask_le`** 选择 `lanemask_le`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L282)

<a id="w-f37571e85eeedd56"></a> **`get_sreg_lanemask_lt`** 选择 `lanemask_lt`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L290)

<a id="w-dfb1d6cc544e14ec"></a> **`get_sreg_lanemask_ge`** 选择 `lanemask_ge`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L298)

<a id="w-fa7c39a98d894bf8"></a> **`get_sreg_lanemask_gt`** 选择 `lanemask_gt`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L306)

<a id="w-1f7dd891a559cffa"></a> **`get_sreg_clock`** 选择 `clock`。 该版生成文档给出 PTX ISA 1.0，目标 ``。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L314)

<a id="w-5be4b4a4d4d4e026"></a> **`get_sreg_clock_hi`** 选择 `clock_hi`。 该版生成文档给出 PTX ISA 5.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L322)

<a id="w-feba49effaeb1e66"></a> **`get_sreg_clock64`** 选择 `clock64`。 该版生成文档给出 PTX ISA 2.0，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L330)

<a id="w-746eb6b0e5d0e834"></a> **`get_sreg_globaltimer`** 选择 `globaltimer`。 该版生成文档给出 PTX ISA 3.1，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L338)

<a id="w-f5b331692f5339de"></a> **`get_sreg_globaltimer_lo`** 选择 `globaltimer_lo`。 该版生成文档给出 PTX ISA 3.1，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L346)

<a id="w-a006278bf3578b39"></a> **`get_sreg_globaltimer_hi`** 选择 `globaltimer_hi`。 该版生成文档给出 PTX ISA 3.1，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L354)

<a id="w-cbcf2bef06c173c2"></a> **`get_sreg_total_smem_size`** 选择 `total_smem_size`。 该版生成文档给出 PTX ISA 4.1，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L362)

<a id="w-1c2de9675a44a17f"></a> **`get_sreg_aggr_smem_size`** 选择 `aggr_smem_size`。 该版生成文档给出 PTX ISA 8.1，目标 `SM_90`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L370)

<a id="w-94441a144cb4b4a5"></a> **`get_sreg_dynamic_smem_size`** 选择 `dynamic_smem_size`。 该版生成文档给出 PTX ISA 4.1，目标 `SM_35`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L378)

<a id="w-c62c4cdad77c559c"></a> **`get_sreg_current_graph_exec`** 选择 `current_graph_exec`。 该版生成文档给出 PTX ISA 8.0，目标 `SM_50`。 [定版重载](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/instructions/generated/get_sreg.rst#L386)

[返回get_sreg 专题](instruction-wrappers.md#get-sreg) · [GPU Wiki 目录](../../README.md)
