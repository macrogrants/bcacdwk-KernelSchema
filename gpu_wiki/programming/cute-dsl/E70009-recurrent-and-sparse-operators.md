# E70009　DSL 的 GDN 与 QSA 状态和稀疏地址

GDN 的新状态会被后续 chunk 消费。选 M64 时，一个完整 64-token 块仍可能有无效配对尾块；static_tma_full_chunks 只有 T%128==0 时可走。用 T=64 与 128 对照，分别核 token 输出、final_state 和补齐区。

适用条件为 CuTe DSL，对应旧算子和选择版本；按有效 token 范围与状态 dtype。

<a id="contract"></a>

## 输入和验证

QSA prefill 从给定 sparse index 收集有效的 KV，再 mask 无效项、归一并写实际输出。将非法项指向不同 V 哨兵，正确结果应保持；修改有效 V 则输出改变。图 replay 还要把 ticket/tbase 等可变状态复位，eager 一次通过不足以证多次 replay。

<a id="kda-stages"></a>

## KDA 中从 Tensor Memory 读部分积后，何时能写下一个 stage

在这个 chunkwise 例里，G/Q/K/V 的 TMA 各取对应 producer handle 的共享 stage，MMA 产生的中间值再沿 TMEM→寄存器的分片读回。向 shared 写入 pseudo-V 后要按该生产者的 handle 提交；消费 gate 或 K/Q 时使用其自己的 wait_and_advance 取得的 index。比如把 K 的 stage index 替给刚就绪的 G，即使两个 shared view 一样大，数据仍不是同一轮。后段读取已求出的 KK 逆矩阵与 QK 时，分别采用 inverse_dtype、io_dtype 的 atom。

<a id="qsa-prefill"></a>

## qsa_prefill

给定稀疏索引，先屏蔽无效项再做 softmax。原 BF16 FIT v3 验证在 eager 路径；capture/replay 还需单独复位 ticket/tbase 并复核输出。返回输出 tensor。

<a id="gdn-prefill"></a>

## gdn_prefill

已选 M64 kernel 的完整 64-token 块数为奇数时仍可能有无效尾块。static_tma_full_chunks 只在 T 可被 128 整除时成立；改动后必须检查 final_state。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `chunk_gated_delta_rule_fwd_h` | 入口要求 | `K_dim == 128` | `该分支的条件必须成立` |

## 相关条目

[GDN、KDA 的状态更新和写回](../cuda-cpp/E50009-recurrent-state-updates.md) · [SM120 的状态、copy 宽度和 TMA 代价](E70012-sm120-state-layout-and-copy-limits.md)
