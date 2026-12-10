# E50029　NCCL 拓扑、协议和环境选项

NCCL 拓扑选型先确定 rank 到 GPU/NIC、PCIe/NVLink/网络可达性，之后才有算法、协议（如 Simple/LL/LL128）、channel 与 plugin 的候选。环境选项限制候选；实际使用的路径需要该 communicator 初始化与该次 collective 的选择。

适用条件为 CUDA C++，NCCL 该版本与拓扑；取到默认值与实际选中的通道分开。

<a id="contract"></a>

## 输入和验证

对照相同 rank 数、消息字节、进程/GPU 绑定和传输方向；改变单个选项并保存初始化输出及实际运行结果。注册 MR 成功和数据已能在远端消费分属不同边界。

<a id="tuner-ring-simple"></a>

## 示例 tuner 没有命中配置时偏好哪个协议

固定示例在找不到配置文件或没有匹配 collective 规则时偏好 Ring/Simple。文件指定的算法/协议改动 cost，channel=-1 表示沿用默认。插件是否真的返回该配置还要对照运行中的 ABI、可用算法和消息/拓扑，规则不是运行时间。

<a id="nccl-env"></a>

## 环境键怎样进入默认值与覆盖

调试通信路径时记录环境键、是否设置以及该版本实际读取的缺省值。一个键被查询不能证明某个传输后端已经选用。

<a id="environment"></a>

## 环境选项的默认值

NCCL_PARAM 的三个参数是访问器后缀、环境键后缀、默认值。此版未设置 NCCL_IB_DISABLE 时取 0，NCCL_IB_MERGE_NICS=1、NCCL_IB_MERGE_VFS=1、NCCL_GIN_ENABLE=1；NCCL_GIN_TYPE 默认 −1。负值常留给后续选择，具体含义仍由消费者决定。IB merge 被禁用而要求合并多个 NIC 时不能沿该虚拟设备配置继续。[网络、拓扑和协议的各键值](E50029-environment.tsv)

## 相关条目

[NCCL 元素数、注册与传输完成](E50015-nccl-counts-registration-and-completion.md) · [通信端点、信号、窗口与错误](E50016-transport-signals-windows-and-errors.md)
