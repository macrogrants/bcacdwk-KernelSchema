# PORTABLE · 读具名调用的输入（19）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-9fbfe60bc693b4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_with_broadcast_testbed.h 第 329 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_with_broadcast_testbed.h#L329)

<a id="read-c12e9f268057bf"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv2d_with_broadcast_testbed.h 第 329 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_with_broadcast_testbed.h#L329)

<a id="read-914b3da7b34013"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv3d_with_broadcast_testbed.h 第 343 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_with_broadcast_testbed.h#L343)

<a id="read-8e00799d3fa5b8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `launch_result`。 [kernel_launch.h 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/kernel_launch.h#L118)

<a id="read-9c2ffa06c8f880"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `launch_result`。 [kernel_launch.h 第 118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_launch.h#L118)

<a id="read-942eb364d82af3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `res`。 [doca_gpunetio.cpp 第 247 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L247)

<a id="read-f508a26410ada1"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `res`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `err`。 [p2p.cc 第 249 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/p2p.cc#L249)

<a id="read-bdb32c915033f8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [gather_scatter_fusion.cu 第 444 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L444)

<a id="read-ff8bfa747c82d1"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_wgrad_mainloop_fusion.cu 第 612 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L612)

<a id="read-0c5fdeafb4b861"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_tensorop_group_conv.cu 第 578 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L578)

<a id="read-1e3e199b9a798c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [quaternion_conv.cu 第 540 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L540)

<a id="read-1125db29319f55"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [depthwise_simt_conv2dfprop.cu 第 588 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L588)

<a id="read-0b1d268c81bfb6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [30_wgrad_split_k.cu 第 637 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L637)

<a id="read-1509c2de8d809a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_3d_fprop_mainloop_fusion.cu 第 622 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L622)

<a id="read-47e8c726a0cb59"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_tensorop_conv2dfprop.cu 第 726 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L726)

<a id="read-f174e88dd34dfa"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [depthwise_simt_conv2dfprop.cu 第 588 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L588)

<a id="read-ac86213ccf3d8d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [turing_tensorop_conv2dfprop.cu 第 625 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L625)

<a id="read-810e46afa68d4a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [quaternion_gemm.cu 第 331 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L331)

<a id="read-fcf5afb14bdd7c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_3xtf32_fast_accurate_tensorop_fprop.cu 第 522 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L522)

<a id="read-60b1450a63d2a4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [quaternion_conv.cu 第 540 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L540)

<a id="read-fc5043cb0d35dd"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_3xtf32_fast_accurate_tensorop_fprop.cu 第 522 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/28_ampere_3xtf32_fast_accurate_tensorop_fprop/ampere_3xtf32_fast_accurate_tensorop_fprop.cu#L522)

<a id="read-e4e84af7fc3ad4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_tensorop_conv2dfprop.cu 第 726 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L726)

<a id="read-f08a8e4bfd9e63"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_tensorop_conv2dfprop.cu 第 726 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L726)

<a id="read-5c1b79ce805a47"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_tensorop_group_conv.cu 第 578 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L578)

<a id="read-769daaf7d94bf3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [turing_tensorop_conv2dfprop.cu 第 625 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L625)

<a id="read-5e4a7e507f8ff3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [gather_scatter_fusion.cu 第 444 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L444)

<a id="read-b344a390644b79"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_3d_fprop_mainloop_fusion.cu 第 622 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_3d_fprop_mainloop_fusion.cu#L622)

<a id="read-b890755e097b0b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [34_transposed_conv2d.cu 第 537 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L537)

<a id="read-767c0a6d8276dd"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [gather_scatter_fusion.cu 第 444 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L444)

<a id="read-64d2bbfb779eb1"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [turing_tensorop_conv2dfprop.cu 第 625 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L625)

<a id="read-06a54c5655e7df"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_gemm_operand_reduction_fusion.cu 第 641 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L641)

<a id="read-c555de0576f0d3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [30_wgrad_split_k.cu 第 637 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/30_wgrad_split_k/30_wgrad_split_k.cu#L637)

<a id="read-b08c985a00f236"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_fprop_mainloop_fusion.cu 第 614 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L614)

<a id="read-18c0f0c464906f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_gemm_operand_reduction_fusion.cu 第 641 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L641)

<a id="read-d9d51cb69f6a11"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [quaternion_gemm.cu 第 331 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L331)

<a id="read-70faad3cdb5b48"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_fprop_mainloop_fusion.cu 第 614 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/25_ampere_fprop_mainloop_fusion/ampere_fprop_mainloop_fusion.cu#L614)

<a id="read-af048cbde283a8"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [ampere_wgrad_mainloop_fusion.cu 第 612 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L612)

<a id="read-5c4940f231e291"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 [34_transposed_conv2d.cu 第 537 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L537)

<a id="read-d43bbfa352eb4d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ampere_tf32_tensorop_gemm.cu 第 324 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L324)

<a id="read-01838959652747"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [fused_multihead_attention_fixed_seqlen.cu 第 892 行等 7 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L892)

<a id="read-e04434d22efc28"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [syr2k_grouped.cu 第 867 行等 14 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/38_syr2k_grouped/syr2k_grouped.cu#L867)

<a id="read-c52d4381105a44"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ell_block_sparse_gemm.cu 第 533 行等 7 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L533)

<a id="read-e5d6003ac85540"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [29_3xtf32_complex_gemm.cu 第 427 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L427)

<a id="read-43bea85996b384"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [fused_multihead_attention_variable_seqlen.cu 第 952 行等 7 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L952)

<a id="read-3909a62f5a5867"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [planar_complex.cu 第 302 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/10_planar_complex/planar_complex.cu#L302)

<a id="read-284aa9585accb6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [29_3xtf32_complex_gemm.cu 第 427 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L427)

<a id="read-8827a170770e5f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [fused_multihead_attention_fixed_seqlen.cu 第 892 行等 7 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L892)

<a id="read-43bd7e4a0c19e4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [fused_multihead_attention_variable_seqlen.cu 第 952 行等 7 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L952)

<a id="read-c76884872dd1a9"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ell_block_sparse_gemm.cu 第 533 行等 7 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L533)

<a id="read-3c8ccf2e76cc2c"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [fused_multihead_attention_variable_seqlen.cu 第 952 行等 7 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L952)

<a id="read-00f4a7c39a3292"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ampere_tf32_tensorop_gemm.cu 第 324 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L324)

<a id="read-78e54ab40ec6db"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_grouped.cu 第 987 行等 14 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/24_gemm_grouped/gemm_grouped.cu#L987)

<a id="read-ad8b31c81432a3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [gemm_grouped.cu 第 987 行等 14 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/24_gemm_grouped/gemm_grouped.cu#L987)

<a id="read-e96ef2ee299c9d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [planar_complex.cu 第 302 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/10_planar_complex/planar_complex.cu#L302)

<a id="read-bb696db6ca7425"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [planar_complex_array.cu 第 365 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/11_planar_complex_array/planar_complex_array.cu#L365)

<a id="read-f005a11a24c27d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [syr2k_grouped.cu 第 867 行等 14 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L867)

<a id="read-40d8a3e1bdaa4d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu 第 487 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L487)

<a id="read-2aeb91e8083725"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [planar_complex_array.cu 第 365 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/11_planar_complex_array/planar_complex_array.cu#L365)

<a id="read-83ce3f7eadbbc6"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [fused_multihead_attention_fixed_seqlen.cu 第 892 行等 7 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L892)

<a id="read-e5d4dcc63b6f21"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu 第 487 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L487)

<a id="read-8e354479dd06ef"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 [ell_block_sparse_gemm.cu 第 533 行等 7 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L533)

<a id="read-f9f392de88a25d"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [ada_fp8_gemm_grouped.cu 第 954 行等 8 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L954)

<a id="read-df46c903f9797b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [ada_fp8_gemm_grouped.cu 第 954 行等 8 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L954)

<a id="read-b3ca90bb885520"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result.error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `error`。 把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [ada_fp8_gemm_grouped.cu 第 954 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L954)

<a id="read-b41a5c75bd8f0e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [array.cu 第 129 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L129)

<a id="read-b55079b902d295"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [cutlass_utilities.cu 第 344 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/01_cutlass_utilities/cutlass_utilities.cu#L344)

<a id="read-52534f98973698"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_grouped.h 第 484 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped.h#L484)

<a id="read-45ecd949dea7af"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [array.cu 第 129 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L129)

<a id="read-a90e23fed19507"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [device_rmsnorm.h 第 181 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_rmsnorm.h#L181)

<a id="read-2b91f515bed7f7"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [cutlass_utilities.cu 第 344 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/01_cutlass_utilities/cutlass_utilities.cu#L344)

<a id="read-563eb9961521f4"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [detail.hpp 第 49 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/device/detail.hpp#L49)

<a id="read-a014124f32f78f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [tiled_copy_if.cu 第 207 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/tiled_copy_if.cu#L207)

<a id="read-b4e01b3f2ac182"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/testbed.h#L184)

<a id="read-ebe5a8f4610580"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [batched_gemv.cu 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L216)

<a id="read-01bf508fcde1b3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [cutlass_utilities.cu 第 344 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/01_cutlass_utilities/cutlass_utilities.cu#L344)

<a id="read-d57884ae40b2bb"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_multistage_sparse_testbed.h 第 390 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L390)

<a id="read-95193d99fdb0de"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed.h 第 217 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/testbed.h#L217)

<a id="read-bca38848e77f87"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [transform_universal_adapter.hpp 第 151 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/device/transform_universal_adapter.hpp#L151)

<a id="read-83dffcb6416839"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [fused_moe_kernel.cuh 第 175 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L175)

<a id="read-8992f7874d1701"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [batched_gemv.cu 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L216)

<a id="read-34dcb1abcdeb70"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [reduce_splitk.cu 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L170)

<a id="read-0813c0d79d7401"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [epilogue_with_reduction_testbed.h 第 315 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L315)

<a id="read-a520af35abbe96"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_pipelined_testbed_slicedk.h 第 314 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed_slicedk.h#L314)

<a id="read-34032ceb809f71"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [gemm_universal_adapter.h 第 280 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L280)

<a id="read-db7fcffbaf3c64"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [tiled_copy.cu 第 228 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/tiled_copy.cu#L228)

<a id="read-127c1e764e398f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [testbed_grouped_rank_2k_scheduler.h 第 332 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k_scheduler.h#L332)

<a id="read-e8b9dd7871b81b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [device_rmsnorm.h 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_rmsnorm.h#L181)

<a id="read-c21f93b4756ec3"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [mma_multistage_testbed_slicedk.h 第 308 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L308)

<a id="read-7377bfb4d95eb5"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [conv_universal_adapter.hpp 第 204 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/device/conv_universal_adapter.hpp#L204)

<a id="read-d500d42dedfcfa"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `result`。 [reduce_splitk.cu 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L170)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
