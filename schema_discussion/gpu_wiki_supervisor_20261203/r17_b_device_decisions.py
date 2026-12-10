"""Decision rows from the checked consumers of cudaGetDevice/current_device."""
import re
from r17_b_compact import D,tab
rows=[
('device-ordinal-default',(1,18,19,20,21,47,48),'调用者省略设备，还是显式指定设备？','NCCL 的 PyTorch 包装器在未指定设备或 CUDA device 没有 index 时取线程当前 ordinal；显式有 index 的 CUDA device 用自己的 index，非 CUDA 设备会被拒绝。FlashInfer 的 trace_apply 也把 None、int 和已有 device 分开。NCCL EP 无 torch 的路径另试可见列表第一项，解析失败取 0。',18,145,160),
('device-visible-list',(0,3),'可见设备重排后，子进程应选哪个标识？','QuACK 用逻辑 ordinal 索引父进程的 CUDA_VISIBLE_DEVICES，越界返回 None；未设列表时返回 ordinal 的字符串。tune_ex2_emu 的 nvidia-smi 选择器遇越界改取 entries[0]。同一逻辑编号不能直接当作全机编号。',3,48,59),
('device-count-query',(2,17,31,50),'给 SM 数查询函数传 1 会固定查询 GPU 1 吗？','这些 CUTLASS 修订先将 cudaGetDevice 的输出写回形参 device_id，然后才取 cudaDevAttrMultiProcessorCount。如果线程当前设备为 0，即使传入 1 也查询 0；设备或属性查询失败返回 0。FlashAttention 的 split-K 扫描也从当前设备属性取 SM 数。',17,63,80),
('device-cta-budget',(32,),'SM 数怎样进入注意力调度？','HPC-OPS 用当前设备 SM 数乘 kMaxCtaPerSm 作可调度 CTA 上限。按 64-token 最小 tile 得最坏任务数 batch×KV heads×ceil(max_seqlen/64)，每 CTA 的任务上界还与 min_process_len/64 比较。',32,539,550),
('device-l2-sizing',(4,39,55),'buffer 或 autotune 输入上限是由哪种显存量决定？','FlashInfer 的 L2 查询在未传 device_id 时用当前设备。QuACK 取 ceil(target_ratio×L2_bytes/tensor_bytes)，再以空闲显存的一半和 min/max_buffers 限制轮换数量。FFPA 的序列扫描则按设备总显存：至少 48 GiB 保留全部默认长度，否则只留小于 16,384 的项。',55,139,145),
('device-local-resource',(6,13,14,35,36,37,45),'哪些对象应跟随创建时的当前设备？','STF 逐设备设置默认 mempool，pdgemm 按设备号缓存 cuBLAS handle，green-context 测试把当前设备与每个上下文 8 SM 同传。FlashInfer 的两处 MoE workspace 在当前设备分配 int8 缓冲，TVM FFI 以 (kDLCUDA, ordinal) 取 stream，通信控制张量在当前设备分配 uint32。更换 ordinal 时也要更换相应资源。',37,340,347),
('device-restore',(8,9,10,11,12,15,16,24,30),'正常路径恢复了设备，提前返回也会恢复吗？','STF 的 activate/deactivate 测试分别比较切换前、切到 1、恢复后的 ordinal，还用递归验证 runtime ordinal 与 driver context 都恢复。NCCL blocking group 成功后恢复。commDeregister 的 handle 缺失或引用仍在会早于恢复位置返回；reg 为空则在切换前退出。',30,171,193),
('device-error-state',(22,23,28),'设备查询失败会得到零值、错误还是仅日志？','NCCL 的能力 helper 任一查询失败均返回 0，成功才计算 major×10+minor。Inspector 在 ordinal 获取失败时返回 inspectorCudaError，成功才填写通信信息并继续找 driver 句柄。debug 日志在 TRACE/CALL 组合跳过这次查询；普通日志路径有意忽略查询状态。',28,18,26),
('device-fabric-gate',(29,40),'拿到 ordinal 就能启用 fabric 吗？','NCCL 把 runtime ordinal 转为 CUdevice，再查 fabric handle 支持，任一 rank 的 fabric state 未完成也提前成功返回，不启用该路径。FlashInfer 的 support_nvlink 改用 NVML 逐链检查 P2P 能力和 active 状态；CUDA 可见设备顺序与 NVML 编号是否一致需单独配准。',29,20,35),
('device-nvshmem-allocation',(41,42,43,44),'显式请求其他 GPU 上的 NVSHMEM 张量会怎样？','FlashInfer 把无 index 的设备解析为当前设备，再将请求 index 和当前值比较。不同就抛 ValueError；相同才把 shape 和 dtype 交给 nvshmem.core.tensor。',43,72,88),
('device-backend',(46,53,58,59),'不同入口怎样拿当前设备做后端筛选？','FlashInfer TRT-LLM MoE 在 major<10 时返回 false，并继续筛权重与激活格式；FFPA 的基础可用性还区分 CUDA device 与 major≥8。其命令行在 cute_forward_available 为假时报告检测到的设备并退出。另一个分布式测试在无 CUDA 时改走 CPU/Gloo，有 CUDA 时选当前设备/NCCL。',46,108,124),
('device-display',(5,33,34,38,49,51,52,54,56,57),'设备名字、算力字符串和日志中的编号各能说明什么？','STF 绘图按 ordinal 索引颜色，先检查索引小于颜色数。几套 benchmark 用当前设备记名称、rank 或缓存元数据：FlashInfer 名称查询异常时写 unknown，FFPA 无 CUDA 时显示 CUDA Unavailable。LeetCUDA 仅在显示名含 Laptop 时附加 WSL2；实际 capability 单查 (major,minor)，FFPA 构建参数将二者拼作字符串。',51,68,80),
('device-nvtx-peer',(27,),'NVTX 的 devicePeer 是运行时切换吗？','该头的 devicePeer 是权限描述中的设备编号槽，允许传具体 ordinal 或 NVTX_MEM_CUDA_PEER_ALL_DEVICES；这里只定义注释和参数，没有调用 cudaGetDevice 或切换设备。',27,122,128)]
def load():
    sites=list(tab(D/'r17_b_device_sites.tsv'));assert len(sites)==60
    allids={n for _,ids,*_ in rows for n in ids};assert allids|{7,25,26}==set(range(len(sites)))
    mapped={sites[i]['url']:slug for slug,ids,*_ in rows for i in ids}
    return sites,mapped
def article():
    sites,_=load();out=['','### 当前设备被后续哪一步消费','','| 改一个输入 | 从调用端可以确定的行为 |','|---|---|']
    for slug,ids,question,answer,i,lo,hi in rows:
        base=sites[i]['url'].split('#')[0];file=base.rsplit('/',1)[-1]
        out.append(f'| <a id="{slug}"></a>{question} | {answer} [{file} L{lo}–{hi}]({base}#L{lo}-L{hi}) |')
    return out+['']
