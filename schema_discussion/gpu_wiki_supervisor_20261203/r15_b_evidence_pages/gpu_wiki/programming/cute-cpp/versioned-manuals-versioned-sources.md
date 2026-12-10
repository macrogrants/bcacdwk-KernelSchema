# CUTLASS 固定手册中的运算合同

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-4c3abc129ede69"></a> persistent worker 先处理当前 block id，再向 CLC 请求取消未发射 cluster；只有响应成功才消费取得的工作。 [blackwell_cluster_launch_control.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_cluster_launch_control.md#L1)

<a id="source-cd521c514b5a54"></a> persistent worker 先处理当前 block id，再向 CLC 请求取消未发射 cluster；只有响应成功才消费取得的工作。 [blackwell_cluster_launch_control.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_cluster_launch_control.md#L1)

<a id="source-1ca317eb8c83ca"></a> 支持表的 SM100、SM120 等章节各有自己的 dtype、layout、MMA 与 schedule 条件；保留该版本的明确行。 [blackwell_functionality.md，1](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/blackwell_functionality.md#L1)

<a id="source-f22ba450ca4eaf"></a> 支持表的 SM100、SM120 等章节各有自己的 dtype、layout、MMA 与 schedule 条件；保留该版本的明确行。 [blackwell_functionality.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L1)

<a id="source-38f691687e22d6"></a> 支持表的 SM100、SM120 等章节各有自己的 dtype、layout、MMA 与 schedule 条件；保留该版本的明确行。 [blackwell_functionality.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/blackwell_functionality.md#L1)

<a id="source-997813c570594d"></a> Windows 使用 Visual Studio/CMake 的编译步骤是宿主平台配置；不单独证明 device target。 [building_in_windows_with_visual_studio.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/build/building_in_windows_with_visual_studio.md#L1)

<a id="source-7a71ebeffabb5d"></a> Windows 使用 Visual Studio/CMake 的编译步骤是宿主平台配置；不单独证明 device target。 [building_in_windows_with_visual_studio.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/build/building_in_windows_with_visual_studio.md#L1)

<a id="source-0e3785cbb8c991"></a> clang 作为 host compiler 的构建配置与 nvcc device target 分开。 [building_with_clang_as_host_compiler.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/build/building_with_clang_as_host_compiler.md#L1)

<a id="source-c1e5ae88154e77"></a> clang 作为 host compiler 的构建配置与 nvcc device target 分开。 [building_with_clang_as_host_compiler.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/build/building_with_clang_as_host_compiler.md#L1)

<a id="source-c58caf586a31f2"></a> core headers、tools/util、examples 和测试各自负责库接口、参考设施与演示，不能从测试目录名推断已执行。 [code_organization.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/code_organization.md#L3)

<a id="source-f7a5ec427d75b9"></a> core headers、tools/util、examples 和测试各自负责库接口、参考设施与演示，不能从测试目录名推断已执行。 [code_organization.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/code_organization.md#L3)

<a id="source-5c0dc398dd2f00"></a> shape 与 stride 描述一组有层级的坐标；静态和动态整数都能构造 layout。 [00_quickstart.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/00_quickstart.md#L1)

<a id="source-9902d85c85d3eb"></a> shape 与 stride 描述一组有层级的坐标；静态和动态整数都能构造 layout。 [00_quickstart.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/00_quickstart.md#L1)

<a id="source-bebd6b19719e2a"></a> Layout 把逻辑坐标映成偏移。size 数逻辑元素，cosize 描述 codomain footprint；有空洞时两者不同。 [01_layout.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/01_layout.md#L1)

<a id="source-e3cfc5aa8dcc9f"></a> Layout 把逻辑坐标映成偏移。size 数逻辑元素，cosize 描述 codomain footprint；有空洞时两者不同。 [01_layout.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/01_layout.md#L1)

<a id="source-41cdd0094bcd09"></a> coalesce 不改按逻辑线性序访问时的映射；composition、divide 和 product 各自改变 domain 或 tiling。 [02_layout_algebra.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/02_layout_algebra.md#L1)

<a id="source-0a8da961acb96a"></a> coalesce 不改按逻辑线性序访问时的映射；composition、divide 和 product 各自改变 domain 或 tiling。 [02_layout_algebra.md，1](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/cute/02_layout_algebra.md#L1)

<a id="source-83ae716ea4c0a0"></a> coalesce 不改按逻辑线性序访问时的映射；composition、divide 和 product 各自改变 domain 或 tiling。 [02_layout_algebra.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/02_layout_algebra.md#L1)

<a id="source-9f2f2c422e6544"></a> coalesce 不改按逻辑线性序访问时的映射；composition、divide 和 product 各自改变 domain 或 tiling。 [02_layout_algebra.md，1](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/media/docs/cpp/cute/02_layout_algebra.md#L1)

<a id="source-01677ab3d24c95"></a> Tensor 由 engine 与 layout 组成。非 owning view 的复制不搬运底层数据，owning 的静态空间来自其 layout。 [03_tensor.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/03_tensor.md#L1)

<a id="source-3d719c5a88fd88"></a> Tensor 由 engine 与 layout 组成。非 owning view 的复制不搬运底层数据，owning 的静态空间来自其 layout。 [03_tensor.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/03_tensor.md#L1)

<a id="source-ff36e608aa2f21"></a> copy、gemm 等算法按 layout 与所给的 atom/tiled operation 解释 tensor；CTA 合作消费前按协议同步。 [04_algorithms.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/04_algorithms.md#L1)

<a id="source-accd24cc9f3a87"></a> copy、gemm 等算法按 layout 与所给的 atom/tiled operation 解释 tensor；CTA 合作消费前按协议同步。 [04_algorithms.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/04_algorithms.md#L1)

<a id="source-0c2a25cf308434"></a> MMA atom 的线程值映射给出每个线程的 A/B/C fragment，再用 tiled MMA 构造更大的 tile。 [0t_mma_atom.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0t_mma_atom.md#L1)

<a id="source-88a0ce6bab50ea"></a> MMA atom 的线程值映射给出每个线程的 A/B/C fragment，再用 tiled MMA 构造更大的 tile。 [0t_mma_atom.md，1](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/cute/0t_mma_atom.md#L1)

<a id="source-1c8d9d568c7fed"></a> MMA atom 的线程值映射给出每个线程的 A/B/C fragment，再用 tiled MMA 构造更大的 tile。 [0t_mma_atom.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/0t_mma_atom.md#L1)

<a id="source-0b2e2910aec302"></a> 把 thread layout、每线程 fragment 和 gmem→smem copy 配在同一 GEMM tile 分解下。 [0x_gemm_tutorial.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0x_gemm_tutorial.md#L1)

<a id="source-41b4120f4710eb"></a> 把 thread layout、每线程 fragment 和 gmem→smem copy 配在同一 GEMM tile 分解下。 [0x_gemm_tutorial.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/0x_gemm_tutorial.md#L1)

<a id="source-3afd7e7f5a01bc"></a> 将 identity tensor 作与数据相同的 tile/partition，在最终逻辑坐标比较原问题尺寸以保护边缘。 [0y_predication.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0y_predication.md#L1)

<a id="source-26a5192056f81e"></a> TMA 使用 tensor map 中的地址及多维坐标；TMA tensor 的 layout 产生坐标而不是普通线性偏移。 [0z_tma_tensors.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cute/0z_tma_tensors.md#L1)

<a id="source-5de3cc91d71386"></a> TMA 使用 tensor map 中的地址及多维坐标；TMA tensor 的 layout 产生坐标而不是普通线性偏移。 [0z_tma_tensors.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/0z_tma_tensors.md#L1)

<a id="source-9fe78432b211e1"></a> 新旧 GEMM 适配器与布局/调用接口有代际边界；迁移时选现版本 device/kernel API。 [cutlass_3x_backwards_compatibility.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L1)

<a id="source-638a423c75b1e8"></a> 新旧 GEMM 适配器与布局/调用接口有代际边界；迁移时选现版本 device/kernel API。 [cutlass_3x_backwards_compatibility.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_backwards_compatibility.md#L1)

<a id="source-ef0c0d9c71c01d"></a> 3.x 分解为 atom、tiled operation、collective、kernel、device；mainloop 与 epilogue composition 决定实例合同。 [cutlass_3x_design.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cutlass_3x_design.md#L1)

<a id="source-a8d512e48904ed"></a> 3.x 分解为 atom、tiled operation、collective、kernel、device；mainloop 与 epilogue composition 决定实例合同。 [cutlass_3x_design.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/cutlass_3x_design.md#L1)

<a id="source-a20eb5e8ab37b4"></a> 主、次 kernel 通过设备依赖信号和消费者等待配合；可提前调度并不允许提前读尚未发布的数据。 [dependent_kernel_launch.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/dependent_kernel_launch.md#L1)

<a id="source-1a235f2be8b3a9"></a> 主、次 kernel 通过设备依赖信号和消费者等待配合；可提前调度并不允许提前读尚未发布的数据。 [dependent_kernel_launch.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/dependent_kernel_launch.md#L1)

<a id="source-d1589c340a4f14"></a> threadblock/warp/instruction 分层切 tile；K 循环的 staging 可与计算重叠，尾波、寄存器与 shared 影响有效吞吐。 [efficient_gemm.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/efficient_gemm.md#L3)

<a id="source-f99f4a97daaa95"></a> threadblock/warp/instruction 分层切 tile；K 循环的 staging 可与计算重叠，尾波、寄存器与 shared 影响有效吞吐。 [efficient_gemm.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/efficient_gemm.md#L3)

<a id="source-5d662cd86d2355"></a> 按表头绑定 opcode class、arch、指令、输入/累加类型与示例；多列组合才是一条实际配置。 [functionality.md，4](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/functionality.md#L4)

<a id="source-74e079b6816a00"></a> 按表头绑定 opcode class、arch、指令、输入/累加类型与示例；多列组合才是一条实际配置。 [functionality.md，4](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/functionality.md#L4)

<a id="source-a4e142e566b125"></a> 按表头绑定 opcode class、arch、指令、输入/累加类型与示例；多列组合才是一条实际配置。 [functionality.md，4](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/functionality.md#L4)

<a id="source-cd71ec0c9214da"></a> 区分 C++ 数值类型、packed sub-byte reference、array 与位宽；指针加一的对象粒度由具体表示决定。 [fundamental_types.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/fundamental_types.md#L3)

<a id="source-ac319a9bdad727"></a> 区分 C++ 数值类型、packed sub-byte reference、array 与位宽；指针加一的对象粒度由具体表示决定。 [fundamental_types.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/fundamental_types.md#L3)

<a id="source-6a83eaae373338"></a> 2.x device GEMM 由至少 A/B/C 的元素布局、threadblock/warp/instruction tile、epilogue 与设备架构参数选择。 [gemm_api.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api.md#L3)

<a id="source-ef0b364eecec63"></a> 2.x device GEMM 由至少 A/B/C 的元素布局、threadblock/warp/instruction tile、epilogue 与设备架构参数选择。 [gemm_api.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api.md#L3)

<a id="source-aee6ec95537618"></a> 3.x GEMM 把 collective mainloop 和 epilogue 交给 kernel 层，再由 device adapter 组织 Arguments/workspace。 [gemm_api_3x.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/gemm_api_3x.md#L3)

<a id="source-6b0fa3787b62aa"></a> 3.x GEMM 把 collective mainloop 和 epilogue 交给 kernel 层，再由 device adapter 组织 Arguments/workspace。 [gemm_api_3x.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L3)

<a id="source-43eb104990d8f9"></a> scheduler 为 threadblock 解析属于哪个 group 和该组局部 tile；visitor 的预计算/设备计算方案改变调度工作量。 [grouped_scheduler.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/grouped_scheduler.md#L3)

<a id="source-a92a829351156a"></a> scheduler 为 threadblock 解析属于哪个 group 和该组局部 tile；visitor 的预计算/设备计算方案改变调度工作量。 [grouped_scheduler.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/grouped_scheduler.md#L3)

<a id="source-4f17243f9258e1"></a> 启发式根据形状、类型与目标筛选候选配置；最后选中的 kernel 和实际速度仍由本次构建/测量决定。 [heuristics.md，2](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/heuristics.md#L2)

<a id="source-953ed1925e7372"></a> IDE 配置仅影响工程/导航；实际编译由工具链及架构选项决定。 [ide_setup.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/ide_setup.md#L1)

<a id="source-2d0e104eaa3695"></a> IDE 配置仅影响工程/导航；实际编译由工具链及架构选项决定。 [ide_setup.md，1](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/media/docs/cpp/ide_setup.md#L1)

<a id="source-a3fea4687c7f33"></a> IDE 配置仅影响工程/导航；实际编译由工具链及架构选项决定。 [ide_setup.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/ide_setup.md#L1)

<a id="source-4c17b2273422fe"></a> implicit GEMM 的 activation/filter iterator 将 convolution 坐标映到 GEMM 的 M/N/K；实际 stride、padding、dilation 在 problem shape 中提供。 [implicit_gemm_convolution.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/implicit_gemm_convolution.md#L3)

<a id="source-9aaac0f0141338"></a> implicit GEMM 的 activation/filter iterator 将 convolution 坐标映到 GEMM 的 M/N/K；实际 stride、padding、dilation 在 problem shape 中提供。 [implicit_gemm_convolution.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/implicit_gemm_convolution.md#L3)

<a id="source-64b79c6ce4e50f"></a> layout object 将逻辑坐标映成 linear offset，stride 与元素存储方式共同决定访问。 [layout.md，8](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/layout.md#L8)

<a id="source-7777b3a91cbee7"></a> layout object 将逻辑坐标映成 linear offset，stride 与元素存储方式共同决定访问。 [layout.md，8](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/layout.md#L8)

<a id="source-39ed4c4f748e0c"></a> 多 stage 生产/消费借助 pipeline state 的 idx/phase 区分 full/empty；stage 重用需等待旧消费完成。 [pipeline.md，1](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/pipeline.md#L1)

<a id="source-9b5421dca95adb"></a> 多 stage 生产/消费借助 pipeline state 的 idx/phase 区分 full/empty；stage 重用需等待旧消费完成。 [pipeline.md，1](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/pipeline.md#L1)

<a id="source-2f5e4fc8b6cf88"></a> 多 stage 生产/消费借助 pipeline state 的 idx/phase 区分 full/empty；stage 重用需等待旧消费完成。 [pipeline.md，1](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/media/docs/cpp/pipeline.md#L1)

<a id="source-ea4d89ba64f32b"></a> profiler 可按 operation、形状和 dtype 筛选实例，并分别检查 verification 与 timing 的结果。 [profiler.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/profiler.md#L3)

<a id="source-0e9fd376b311b6"></a> profiler 可按 operation、形状和 dtype 筛选实例，并分别检查 verification 与 timing 的结果。 [profiler.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/profiler.md#L3)

<a id="source-80b2c26200a10b"></a> 宿主、设备与两端可调用的函数从修饰符区分。模板与架构门禁需在实际翻译单元验证。 [programming_guidelines.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/programming_guidelines.md#L3)

<a id="source-08f58af8cf8671"></a> 宿主、设备与两端可调用的函数从修饰符区分。模板与架构门禁需在实际翻译单元验证。 [programming_guidelines.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/programming_guidelines.md#L3)

<a id="source-091614c887ac69"></a> 配置 CUDA 与 CUTLASS include、build target 后执行指定示例或 profiler，按是否实际运行与通过 reference 核成功。 [quickstart.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/quickstart.md#L3)

<a id="source-3815035a573302"></a> 配置 CUDA 与 CUTLASS include、build target 后执行指定示例或 profiler，按是否实际运行与通过 reference 核成功。 [quickstart.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/quickstart.md#L3)

<a id="source-dfbd5dea3f07c6"></a> threadblock tile、warp-level operation、MMA instruction 与 epilogue 表示不同层次，陈述 MNK 时应注明所属层。 [terminology.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/terminology.md#L3)

<a id="source-c5406d04ec2138"></a> threadblock tile、warp-level operation、MMA instruction 与 epilogue 表示不同层次，陈述 MNK 时应注明所属层。 [terminology.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/terminology.md#L3)

<a id="source-951b067d2b1ca4"></a> iterator 的访问宽度、坐标步进与 predication 决定如何读 tile，边界逐取数位置检查。 [tile_iterator_concept.md，3](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/tile_iterator_concept.md#L3)

<a id="source-7e94140f2465f4"></a> iterator 的访问宽度、坐标步进与 predication 决定如何读 tile，边界逐取数位置检查。 [tile_iterator_concept.md，3](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/tile_iterator_concept.md#L3)

<a id="source-ad9c6942e5595c"></a> 参考计算、host/device tensor 与测试辅助功能由 tools/util 提供；可用作正确性 oracle 而非库 kernel 计时。 [utilities.md，11](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/utilities.md#L11)

<a id="source-1580f7dbaaa803"></a> 参考计算、host/device tensor 与测试辅助功能由 tools/util 提供；可用作正确性 oracle 而非库 kernel 计时。 [utilities.md，11](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/utilities.md#L11)

<a id="source-6a48239ceaa11c"></a> shape 与 stride 描述一组有层级的坐标；静态和动态整数都能构造 layout。 [00_quickstart.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/00_quickstart.md#L1)

<a id="source-0837c7bef1bc43"></a> Layout 把逻辑坐标映成偏移。size 数逻辑元素，cosize 描述 codomain footprint；有空洞时两者不同。 [01_layout.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/01_layout.md#L1)

<a id="source-5bd673f2739091"></a> coalesce 不改按逻辑线性序访问时的映射；composition、divide 和 product 各自改变 domain 或 tiling。 [02_layout_algebra.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/02_layout_algebra.md#L1)

<a id="source-8f914287780f33"></a> Tensor 由 engine 与 layout 组成。非 owning view 的复制不搬运底层数据，owning 的静态空间来自其 layout。 [03_tensor.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/03_tensor.md#L1)

<a id="source-7d827018a668e0"></a> copy、gemm 等算法按 layout 与所给的 atom/tiled operation 解释 tensor；CTA 合作消费前按协议同步。 [04_algorithms.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/04_algorithms.md#L1)

<a id="source-89062aac5b3ea1"></a> MMA atom 的线程值映射给出每个线程的 A/B/C fragment，再用 tiled MMA 构造更大的 tile。 [0t_mma_atom.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0t_mma_atom.md#L1)

<a id="source-84f496833d214d"></a> 把 thread layout、每线程 fragment 和 gmem→smem copy 配在同一 GEMM tile 分解下。 [0x_gemm_tutorial.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0x_gemm_tutorial.md#L1)

<a id="source-2a0818f6267ffa"></a> 将 identity tensor 作与数据相同的 tile/partition，在最终逻辑坐标比较原问题尺寸以保护边缘。 [0y_predication.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0y_predication.md#L1)

<a id="source-b2d07b1fe0c00f"></a> TMA 使用 tensor map 中的地址及多维坐标；TMA tensor 的 layout 产生坐标而不是普通线性偏移。 [0z_tma_tensors.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/cute/0z_tma_tensors.md#L1)

[返回CUTLASS 固定手册中的运算合同专题](b300-blockscaled-gemm-layout.md#versioned-sources) · [GPU Wiki 目录](../../README.md)
