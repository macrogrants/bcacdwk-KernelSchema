# E50016　通信端点、信号、窗口与错误

NIXL GPUNetIO（`05e4243f`）准备请求时通过 `customParam` 指定 stream：为空则从内部池选取，否则按 `uintptr_t` 恢复调用者 stream。`postXfer` 在选定流提交 read/write 后返回 `IN_PROG`。该版 `checkXfer` 遇到第一个已完成的环槽即返回，不能由此推断多段传输已全部完成；调用者测试须先轮询、release 并同步 stream，最后再 deregister。

适用条件为 CUDA C++，具体库/transport ABI；同步完成、submit 与 host 返回各查。

<a id="contract"></a>

## 输入和验证

NCCL GIN（`1933fdd6`）的 all-to-all 使用对称窗口：令 `signalIndex = blockIdx.x`，各接收 CTA 等待初始 `signalValue + nRanks` 后依次执行 flush 与 release barrier，host 须待对应 stream 完成后再注销窗口。NVSHMEM 的 signal/wait、`quiet` 与各 API 作用域需分别核对；切换 transport 时不可沿用原请求的完成保证。

<a id="collective-errors"></a>

## 调用失败后从哪里退出

已分配通信缓冲后再注册失败，走 fail 清理路径。CUDA runtime 的错误类型与 ncclResult_t 分开保留。

<a id="nixl-stream-attached"></a>

## 在应用 stream 外提交 NIXL RDMA，何时能覆盖缓冲

GPUNetIO 的 stream-attached 路径在 createXferRequest 的 extra_params.customParam 传已有 stream，可以按该流与应用前后任务排序。未传 stream 时在准备请求阶段从内部 pool 选通信 stream，postXfer 随后在选定的流提交，应用须使用实际进度/完成机制建立依赖，不能用任意其他流的局部顺序代替。该版本支持一张 NIC 和一个 GPU；oob_interface 是连接控制用的网口，cuda_streams 配内部池。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `NixlBuffer.__init__` | 入口要求 | `nixl_agent.register_memory(self.reg_descs) is not None` | `该分支的条件必须成立` |

## 相关条目

[NCCL 元素数、注册与传输完成](E50015-nccl-counts-registration-and-completion.md) · [原子顺序、作用域和返回值](E50014-atomic-order-and-memory-scope.md)
