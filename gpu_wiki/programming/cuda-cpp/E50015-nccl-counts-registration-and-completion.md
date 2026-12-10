# E50015　NCCL 元素数、注册与传输完成

ncclSend/Recv 的 count 用元素数，8 个 BF16 填 count=8；内存注册与网络插件的字节数为 16 B。配对 peer、communicator、dtype 和设备，再核 stream 的异步寿命。主机 API 返回成功后仍要等待已排入流的通信实际完成。

适用条件为 CUDA C++，NCCL NET plugin ABI 按修订和 vtable，stream、rank、device 对齐。

<a id="contract"></a>

## 输入和验证

NET v11 connect/accept 可成功而 communicator 仍为空，继续用同一 handle 重试。注册 buffer 后 isend/irecv 给空 request 表示当前未接收提交，须重试；非空 request 交 test，直到完成才消费结果。需要 iflush 时另交 flush request 并等它完成，再注销、复用或释放内存。

在 NVLS 路径中，绑定各 rank 的本地 backing 后还要将 multicast handle 映射到单独 VA 并授权。[multimem 指针合同与 16 B 写回](../ptx/E80004-barriers-fences-and-memory-orders.md#multimem-code-and-address)

<a id="net-connect-status"></a>

## connect 返回 ncclSuccess 并写回空 sendComm，下一步做什么

在该 net v11 接口中，这表示非阻塞连接本次尚未建成。保留 listen 交换得到的 handle，再次调用 connect，直到得到非空 sendComm。accept 的 recvComm 同理。若 sendDevComm/recvDevComm 指向有效对象，还应处理相应设备 offload 协议。不能用空 communicator 调 isend 或 irecv。

<a id="net-registration-and-flush"></a>

## request 为 NULL 与 test 报 done 有何差别

regMr 用 data、size、HOST/CUDA 类型和通信对象返回 mhandle，DMA-BUF 形式另需 fd 与 offset。isend/irecv 允许因暂不可执行而返回空 request，此时应重试提交；非空 request 交给 test 判断完成，若 size 非空还可得到字节数。接收后是否要 iflush 再等第二份 request，要看目标可见性和插件属性。

<a id="ep-equal-token"></a>

## NCCL EP 表里的 Dispatch 和 Combine 带宽可以合为一次 allreduce 吗

不能。原 EP 表按每 rank 128 tokens、每节点 8 GPU 分别报告两个方向：1/2/4/8 节点时，Dispatch 带宽为 224.3/76.7/53.6/48.8 GB/s，Combine 为 185.2/73.0/50.0/43.8 GB/s。比较时须按通信方向、rank 数和节点数分别对照；这些作者带宽也不含独立 B300 GEMM kernel 耗时。

<a id="nccl-calloc"></a>

## 元素数、类型宽度和总字节怎样换算

若每 rank 需要两个条目，nRanks=8 请求 16 个条目；所需字节另乘 sizeof(*ptr)。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `AutoTuner._create_tensor_like` | 入口要求 | `(d ∈ dims ∧ ¬(isinstance(d, StaticDim))) 下：isinstance(d, DynamicDim)` | `该分支的条件必须成立` |
| `AutoTuner._generate_optimization_profiles` | 入口要求 | `(spec ∈ tuning_config.dynamic_tensor_specs) 下：len(opt_shapes) > 0` | `该分支的条件必须成立` |
| `AutoTuner._generate_optimization_profiles` | 入口要求 | `(spec ∈ tuning_config.dynamic_tensor_specs) 下：len(spec.input_idx) == len(spec.dim_idx)` | `该分支的条件必须成立` |
| `AutoTuner._generate_optimization_profiles` | 入口要求 | `(spec ∈ tuning_config.dynamic_tensor_specs) 下：len(spec.tensor_initializers) == len(spec.input_idx)` | `该分支的条件必须成立` |

## 相关条目

[通信端点、信号、窗口与错误](E50016-transport-signals-windows-and-errors.md) · [NCCL 拓扑、协议和环境选项](E50029-nccl-topology-protocol-and-environment.md)
