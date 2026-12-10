# CUDA C++ · 定清计时区间、资源可行性和输出参考

同一个 API 可以只是创建事件、插入依赖或取一项观测。只有当输入、实际发射、统计窗与单位都匹配时才把它记录为某个 kernel 的结果。

<a id="events"></a>

### 两个事件量的是一次 kernel 还是整个迭代区间

cudaEventRecord 将事件排在指定 stream 当前已有工作之后；单独创建事件不会开始计时。默认可计时事件从同一 stream 记录 start、发出 R 次工作、记录 stop。同步 stop 后，cudaEventElapsedTime 返回两时间戳间的毫秒，除以 R 才是这份配方的每次均值。例 09 的 Turing 卷积先选实现，再将两事件夹住迭代循环；作者计算 GFLOP/s 前又把毫秒除以 1,000。不同 stream 若没有显式依赖，另一流的独立工作不在这个起止关系中。

~~~cpp
cudaEventRecord(start, stream);
for (int i = 0; i < repetitions; ++i) run_conv(stream);
cudaEventRecord(stop, stream);
cudaEventSynchronize(stop);
float total_ms;
cudaEventElapsedTime(&total_ms, start, stop);
float microseconds_per_call = 1000.0f * total_ms / repetitions;
~~~

start/stop 要预先成功创建且允许计时，repetitions 要大于零。需要同时捕捉先前的异步失败时保留每个 API 的返回码。cudaStreamWaitEvent 是让消费流等待的顺序边，不使 CPU 等整台设备。cudaStreamSynchronize 等指定流，cudaDeviceSynchronize 的可观察范围更宽；混用会改变对主机或多流工作的归因。[真实循环、两事件和单位换算](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L613-L671)

<a id="rounding"></a>

### 寄存器乘积没超 65,536，为什么模型仍不给一个 CTA

SM103 的离线 occupancy 模型示例中，138 regs/thread×416 或 448 threads 分别只有 57,408 / 61,824 个寄存器。按实际分配粒度，每 warp 却要 4,608 个，warp 组向上取整到 16 warp，给 73,728，超过每 SM 65,536。这一版模型给两组 0 CTA/SM；降到 128 regs/thread 或把 138-reg 配置改为 384 threads 都能让模型给出 1 CTA。不要把“count × threads”当作充分条件。ATH 原失败格没有对应的 CUDA error code，不能据模型替当时的失败补写原因。实际排查先对上函数、目标、block、动态 shared 和 launch 返回状态。[设备上限与真实单位](../../hardware/nvidia/B300_hardware_datasheet.md#execution-limits) · [同一采集的理论资源限制](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#occupancy)

<a id="hash-oracle"></a>

### 找到已有 D 哈希，可以免验不同的卷积参数吗

这些 CUTLASS 缓存行把 operation、problem/layout、类型组和 A/B/C 三个输入摘要一起作为查找条件，另保存参考 D 摘要。固定 SIMT conv2d 的相邻两行形状和数据类型相同，均为 padding 1、stride 1、dilation 1、alpha=1、beta=0；一个关键字是 corr，另一个是 conv。卷积核是否翻转会改变实际运算，不能用其中一行给另一行做缓存命中。该文件记录的是参考工件，即使查到 D 也不能证明用户当前候选在该板卡已运行或通过。[相邻运算模式的真实缓存键](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L1-L3)

<a id="zero-fill"></a>

### 怎样初始化零，怎样检验输出槽未被意外写入

cudaMemset[Async] 的 count 是字节，值按 byte 重复。清零四个 float 需要 16 B；用字节 1 填它们得到 0x01010101，不能据此构造四个 1.0f。测试原位输出时可以先按目的 dtype 写入能区分未写区域的哨兵；异步初始化和消费若分属不同流，先建立事件依赖。masked grouped GEMM 尤其需要检查每个 expert 的无效行仍保持哨兵。[用空 expert 与未满平面验证原位写回](grouped-and-quantized-gemm.md)

[返回CUDA C++ 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

<a id="launch-config"></a>

### 设置函数的动态 shared 上限，是否等于本次实际分配

cudaFuncSetAttribute(kernel, cudaFuncAttributeMaxDynamicSharedMemorySize, B) 以字节为指定函数设置动态 shared 的 opt-in 上限。真正请求的动态字节是本次 <<<grid,block,dynamic_bytes,stream>>> 的第三项；静态与 driver 预留另算。即使函数选择了足够大的上限，仍要受每 SM 总容量、每 CTA 线程/寄存器和分配粒度限制。PreferredSharedMemoryCarveout 是共享内存/L1 划分偏好，不能用来证明某次发射取得某个固定容量。cudaOccupancyMaxActiveBlocksPerMultiprocessor 的输入则是具体函数、线程数和动态 shared，返回理论可驻留块数而非实测 occupancy。[真实 B300 的动态、预留和分配字节](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-resource-and-rollup-checks.md#resources)

<a id="copy-direction"></a>

### 拷贝 API 的方向、字节数与流分别决定什么

CUDA runtime 的普通一维 memcpy 接口依序接收 dst、src、字节数与 copy kind，Async 还带 stream。H2D、D2H 和 D2D 给出传输端点；Default 依地址属性判定，不能仅从变量名猜方向。复制 N 个 BF16 元素的逻辑载荷是 2N B，但不同流/引擎是否重叠、主机内存是否可以异步传输及实际总线用时不是这条调用能保证的。使用 CPU 端内存时核其注册/页锁定属性，消费/复用前对同流或跨流建立适当依赖。P2P 另要写清发起端与源/目的设备。[按发起端、方向和不同范围读 P2P](../../microbench/nvidia/B300/memory.md#p2p)

<a id="warp-and-block"></a>

### warp 内交换索引能否替代整个 CTA 的同步

__syncthreads() 让参与此 CTA 的线程会合并建立相应块内可见性。分支若不是整个 block 一致到达，就不能直接把它移入该分支。__syncwarp(mask) 的对象是该 warp 的指定成员，不能让其他 warp 的 producer 完成。__shfl_up_sync、__shfl_down_sync、__shfl_xor_sync 依次由较低 lane、较高 lane或异或索引取寄存器；传递数据的目标 lane 还必须活跃并参与同一交换。对部分 warp，应从真实活跃执行路径得到相容的成员掩码，而不是把满掩码当作固定输入。warp shuffle 交换寄存器，跨 warp 的 shared 汇总仍要块范围交接。[标量/四路 dot 的 warp 再到 shared 的实际步骤](vector-copy-tail.md)
