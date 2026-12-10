# 读warp探针的条件

按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。 [返回主题](warp-collectives.md#cluster-dsmem) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## cluster 间读写的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-161d70fcc9a6"></a>data/idioms/cluster_dsmem.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 dsmem.jsonl, cluster_bulk.jsonl, memory.md, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/cluster_dsmem.md` `2` |
| <a id="v-1c30035b97b8"></a>data/idioms/cluster_dsmem.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/cluster_dsmem.md` `4` |
| <a id="v-72776d3dc449"></a>data/idioms/cluster_dsmem.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/cluster_dsmem.md` `5` |
| <a id="v-b3ca6004743d"></a>data/idioms/cluster_dsmem.md | 核对 CTA 组坐标、分布式共享地址、到达等待、远端读写与资源协同。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, ptxas 13.2, compute_103a, sm_103a]；[2, 2, 13.2, 13.2] | `get p:data/idioms/cluster_dsmem.md` `10` |
| <a id="v-3e63d2ee2128"></a>data/idioms/cluster_dsmem.md | 未做多生产/消费者弱序试验，cluster2/4/8 的资源匹配开销曲线也缺。；[2/4/8] | `get p:data/idioms/cluster_dsmem.md` `68` |
| <a id="v-9b3635fa3f35"></a>data/idioms/cluster_dsmem.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/cluster_dsmem.md` `72` |

## elect sync的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-8c2e40d90c5e"></a>data/idioms/elect_sync.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/elect_sync.md` `3` |
| <a id="v-8af132a32399"></a>data/idioms/elect_sync.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/elect_sync.md` `4` |
| <a id="v-48efe25a01df"></a>data/idioms/elect_sync.md | 检验当选谓词、活动 lane、结果依赖时延与单发异步操作。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, ptxas V13.2.51, compute_103a]；[10.3, 148 SM, 233472 B, 13.2, 0] | `get p:data/idioms/elect_sync.md` `9` |
| <a id="v-ee6064d01366"></a>data/idioms/elect_sync.md | 原页此处自报本族范围内无另列缺项。 | `get p:data/idioms/elect_sync.md` `47` |
| <a id="v-492954c67ae0"></a>data/idioms/elect_sync.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/elect_sync.md` `51` |

## named barrier的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-dd63fb909aa6"></a>data/idioms/named_barrier.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/named_barrier.md` `3` |
| <a id="v-d01ba932b1a1"></a>data/idioms/named_barrier.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/named_barrier.md` `4` |
| <a id="v-b46eee782a1c"></a>data/idioms/named_barrier.md | 按命名 ID、参与线程数、阻塞/只到达与生产消费角色计量。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, ptxas 13.2.51, compute_103a]；[13.2, 13.2, 16, 0.] | `get p:data/idioms/named_barrier.md` `9` |
| <a id="v-bf856e38f703"></a>data/idioms/named_barrier.md | 退出生产者影响到达计数属于外在行为推断，内部计数机制未直接观测。 | `get p:data/idioms/named_barrier.md` `50` |
| <a id="v-a553f4a05c91"></a>data/idioms/named_barrier.md | 每 CTA 的 16 个命名 barrier 没覆盖跨 CTA 的 DSMEM 同步。；[16] | `get p:data/idioms/named_barrier.md` `51` |
| <a id="v-492e0042e871"></a>data/idioms/named_barrier.md | 周期来自 clock64 的摊销；未采命名屏障专用 NCU 计数。 | `get p:data/idioms/named_barrier.md` `52` |
| <a id="v-082e3349c138"></a>data/idioms/named_barrier.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/named_barrier.md` `56` |

## warp reduction的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-34bcbdcfd250"></a>data/idioms/warp_reduction.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/warp_reduction.md` `2` |
| <a id="v-7d1559734ce0"></a>data/idioms/warp_reduction.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/warp_reduction.md` `3` |
| <a id="v-a498e9553dc6"></a>data/idioms/warp_reduction.md | warp 内归约、shuffle、投票与匹配，以及 router 负对照。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, ncu 2026.1]；[13.2, 2026.1] | `get p:data/idioms/warp_reduction.md` `7` |
| <a id="v-b9d7fc6e2eb5"></a>data/idioms/warp_reduction.md | router 占整 MoE 的绝对时间百分比缺 grouped/batched GEMM 完整样例。 | `get p:data/idioms/warp_reduction.md` `52` |
| <a id="v-e13581043b12"></a>data/idioms/warp_reduction.md | 对不符合收敛掩码和已退出 lane 的错误用法这里只给合同边界，没有共享 GPU 上直接运行的结论。 | `get p:data/idioms/warp_reduction.md` `53` |
| <a id="v-03e69d8ad2e5"></a>data/idioms/warp_reduction.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/warp_reduction.md` `57` |

## sync的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-97d528a6041f"></a>sched5_gpu_log._schema | GPU5 门禁，计算进程为零、util=0%、占用显存小于 1024 MiB；前后均检查。 | `get s:sched5_gpu_log._schema` |
| <a id="v-eabcd3b9c127"></a>sched_issue._schema | GPU2 独占，grid=1，nrep=64000，nunit=400；contained=false 表示下界。 | `get s:sched_issue._schema` |
