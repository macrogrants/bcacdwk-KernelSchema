# 读者 B 从 FA4 Design 接手实现的第二次初答

独立冻结于 2026-12-04T16:44:53+00:00。接收位置 `/tmp/fit05_design_reader.HfNSDz/handoff`，本段只打开交付的 `task.md`、`notes.md`、`schema/{dispatch,root,packed_persistent,split_kv}.yaml`（选中 root 后阅读其正文）和 `wiki.json`。收到的根节点 v9，SHA256 29a052821a46ea39cb8f866aefecbe259b99e83ec1394ab190dcb3e5a1b152ff；wiki.json 为 159c8d397aef7c0683bb08ddd23f91d05114bfc888808ff64ec2e1e6237b17d1。未访问全文 Wiki、讨论目录、作者工作目录其余文件或原 TSV 的已算列，未调用 GPU。

## 实现决定

B=3，Q=[32,32,32]，KV=[512,384,256]，totalq=96，最大 K 的 W=ceil(512/128)=4<16，按目录 split_capacity=1。小批门槛未触发，选 root：静态紧凑调度，每个工作位置一对 CTA、两路独立 TMA loader、leading CTA 发 tcgen05 QK/PV、直接写 BF16 输出。物理提交 cpad=ceil((96+15*(3−1))/16)=8，有效查询块 3×2=6；后面填充 work 应跳过无 payload 动作。根节点第 386–389 行的 Require 使 K 与 V 各自维护 full/empty 代际。

根节点 line 187–190，两个独立四槽 SMEM 环相同寻址 slot=(2n+d)%4。选前四个 KV 块可见的请求/合法查询块。例如 KV=512、q=32 的 m=1 有四轮。n=0,d=0 时 slot=0，按 E70013 的 make_pipeline_state 约定，producer (slot=0,phase=1) acquire、consumer (0,0) wait。n=0,d=1 走槽 1，n=1 两个 half 走槽 2、3。n=2,d=0 第一次回绕到槽 0，producer (0,0)、consumer (0,1)，每四个 half 各翻转一次。LOAD_QK 只能在 MMA[0] 的旧 qk(0,0) 真正消费完、归还两 CTA 的 K 后重填该槽；LOAD_V 的许可分别取旧 pv(0,0) 对 V 的归还。两条归还不能串用。新 QK(2,0) 要等两个 CTA 的 qc 和新世代 kc 完成；PV(2,0) 要等 SOFTMAX 生成该 n 的 prob、新世代 vc 完成，以及适用的 previousy 归还。事务完成、发布可见再由 consumer 等对应 full phase，即可排除读取 slot 0 遗留 ready。指令发出不等于异步消费结束。

实际 CuTe DSL 4.6.1/L20D 上还须确认 cluster 对的参与者、leader、barrier 到达次数、TMA 字节（每成员/通道半片、K 与 V 各自的复制数）、tcgen05 累计完成和跨 CTA 可见性、首槽初态、短/空工作/页尾和最后一次 PV，以及 worker tail drain、cluster rendezvous 后才释放 512-column TMEM。每 CTA 384 threads，按已定 role 预算。核对编译器、driver 与资源限制/实际可启动性。本轮工作纸仅报告整目录结构与 root 一个四轮工作样本的有限检查；它不能证明其他工作、所有节点无死锁、全域数值正确或编译通过。

## 逐窗独立复算

从 `wiki.json::table_projection.selected_tsv` 解析唯一联合键 (fmha_fp8,2)，投影 SHA256 8955a5db9050e14c8cbbfc39e48bbdd609592c03eb5201d6ebfb4ae7786309d2，原表行 24。按 E40002 的 gpu__time_duration.sum（ns），每窗两个 launch：

| capture | 两个 launch (ns) | 和 (ns) |
| --- | --- | ---: |
| 0 | 24928 + 9440 | 34368 |
| 1 | 22784 + 9536 | 32320 |
| 2 | 22560 + 9344 | 31904 |
| 3 | 22496 + 8864 | 31360 |
| 4 | 22528 + 9472 | 32000 |

排序得到 31360、31904、32000、32320、34368 ns，中间元素 **32000 ns = 32.000 µs**。这是历史算子 fmha_fp8 的特定工况，仅累加同次 capture 内唯一 launch 的设备时长。E40002 记录 L20D、NCU 2025.4.1.0、预热两次、窗外恢复输入/驱逐 256 MiB、cache-control all、窗前采样 2032 MHz。该采样不能说明整个窗口恒频。

**可比。** 都是 L20D、FP8、16 Q 头/1 KV 头、维度 256、页 64、causal、window_left=-1、无 sink。
**不同与未知。** 历史行 B=8，Q 全是 1，KV=[4097,8193,16385,32769] 重复两遍，normal、return_lse=true；当前 B=3 多 token prefill 要求表述的是右对齐 causal、E4M3FN、原地写 BF16 out 并返回同一对象，无公开 LSE 输出。历史行仅标 FP8 与 return_lse，未明示精确 FP8 格式、HND/cache layout、BF16 inplace/alias、当前 wrapper、编译栈/driver、bmm1/bmm2 缩放、相同分布/同等验证。当前工作纸没有当前候选五窗、实现、运行环境实录或验收包。

**交给验证。** 按根 Contract 的 `KernelSchema@3d64ad35900a0e6a66d6f93da34108fbceba0daf:kernel_wiki/aka-four-problems-20261019/fa4_prefill/reference.py::Model.forward` 取得实际 oracle，保留 public ABI。将返回的 output 和调用后的原 out 分开核对 shape=(96,16,256)、BF16、同一对象/原地覆盖、两者 atol=0.06 和 rtol=0.04，保证其他可观察输入保持约定、workspace 是 scratch，验证尾页/无效页、因果边界、填充工作、不同节点及适用分支。完整 standalone callable 计时，按实际发生记录调度、复制和全部 kernel（此例无 split combine；其他分支若实际发生须计），分别报告端到端与 NCU 设备动作和。按设备/context/算子/输入区分，在各 capture 内以 (range_id,action_id) 去重，再求五窗中位，记录单位、缓存条件、预热、环境与离散度。仍需明确 CuTe DSL 执行通道、真实候选 hash、完整 Agate 各材料与执行结果；32 µs 不能替代它们。
