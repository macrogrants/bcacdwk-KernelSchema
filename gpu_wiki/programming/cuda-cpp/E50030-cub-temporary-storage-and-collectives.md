# E50030　CUB 临时存储与集合算法调用

CUB 的 DeviceScan/DeviceReduce 等先以 d_temp_storage=nullptr 查询所需字节，分配后用相同类型、元素数、stream 和 policy 实际发射，等待该 stream 再读结果。缓存可复用到足够容量且上次工作已结束时；重叠执行不能复用同一可写区。

适用条件为 CUDA C++，CCCL/CUB 具体 policy、类型、tile 与版本，host 申请/发射分开。

<a id="contract"></a>

## 输入和验证

BlockLoad/Store/Scan 是 CTA 集合操作，参与线程和 TempStorage 对应同一 block。尾块要传真实 valid_items 或屏蔽无效加载，在 shared 临时区给下一集合操作重用前执行该调用要求的同步。

<a id="scan"></a>

## 两次调用与含初值的 scan

InclusiveSum 对 [2,3,5] 写 [2,5,10]；ExclusiveSum 将 0 作为初值写 [0,2,5]。先准备 3 项输入/输出与 stream，再以空 workspace 调用对应 DeviceScan 取得 bytes，cudaMalloc 至少该字节数，用相同参数再调用，等待 stream 后比较三个位置。元素数为 3，临时存储按字节分配。

<a id="radix-double-buffer"></a>

## DeviceRadixSort 排完后读谁，部分位在哪一步截取

CCCL `87686768` 的 `DeviceRadixSort::SortPairs` `DoubleBuffer` 重载需要 key 和 value 各配两份可容纳 `num_items` 的缓冲，四个 `Current` / `Alternate` 对应的 `num_items` 区间须两两不重叠。先用空临时区查询字节数，再以足够工作区和相同参数发起排序；在目标 stream 同步后，必须从 `keys.Current()` 与 `values.Current()` 读取最终结果（重载内部会按实际执行的 pass 数翻转 `selector`，若直接读初始指针或固定读 `Alternate()`，可能读到中间趟数据）。

升序先把 key 变成可按无符号位比较的编码：无符号整数照用，带符号整数翻符号位，正浮点翻符号位，负浮点翻全部位。降序再取反。接着才限制 `[begin_bit,end_bit)`，输出恢复原 key。以 int8 的 −1 (0xff) 和 +1 (0x01) 只排位区间 [7,8) 为例，变换后分别为 0x7f 与 0x81，得到 −1、+1。若直接截原始符号位，会排出相反顺序。完整浮点升序将正负零视为相等并稳定。给带标签的 `+0(a),−1(b),−0(c),+0(d)`，输出标签为 **b,a,c,d**；零组保留原先次序。该输入展示比较规则，设备实测须用相应 stream 和 Current() 读回 key/payload。

固定 CCCL 头的 float keys / int payload、32 位全范围、DoubleBuffer 重载已用 CUDA 13.1.115、sm_90 编为设备对象；标签顺序来自稳定性与零值合同，未在设备运行这次排序。

## 相关条目

[Thrust 迭代器与 policy 重载](E50019-thrust-iterator-and-policy-overloads.md) · [库操作的形状、容量与返回值](E50025-library-api-arguments-and-results.md)
