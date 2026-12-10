# B300 · 互连报告的结构字段

这批报告均采自同一公开研究，collector 2025.4.0.0、importer 2025.4.1.0。C1/C2/C3 指三个独立 campaign，G 指 GEMM 或校准部分；相同编号在不同 campaign 中仍是不同 action。链接可打开对应报告 SHA、函数及输入。

<a id="c2clink-enabled-mask-field"></a>

## `c2clink__enabled_mask`

已启用链路的位掩码（每个置位表示一项）。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="c2clink-present-field"></a>

## `c2clink__present`

该类链路在本报告中的存在标识。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-bandwidth-field"></a>

## `nvlink__bandwidth`

原报告的链路带宽结构属性。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-count-logical-field"></a>

## `nvlink__count_logical`

逻辑链路数量字段。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-count-physical-field"></a>

## `nvlink__count_physical`

物理链路数量字段。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-dev0type-field"></a>

## `nvlink__dev0type`

端点 0 的类型。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-dev1type-field"></a>

## `nvlink__dev1type`

端点 1 的类型。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-enabled-mask-field"></a>

## `nvlink__enabled_mask`

已启用链路的位掩码（每个置位表示一项）。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `262143.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-is-direct-link-field"></a>

## `nvlink__is_direct_link`

是否直连。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-is-nvswitch-connected-field"></a>

## `nvlink__is_nvswitch_connected`

是否通过 NVSwitch。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-max-count-field"></a>

## `nvlink__max_count`

可表示的链路数上限。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `18.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-peer-access-field"></a>

## `nvlink__peer_access`

peer 访问能力标识。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-peer-atomic-field"></a>

## `nvlink__peer_atomic`

peer 原子能力标识。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-system-access-field"></a>

## `nvlink__system_access`

系统访问能力标识。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="nvlink-system-atomic-field"></a>

## `nvlink__system_atomic`

系统原子能力标识。零或空的 raw rollup 不能代替端点矩阵和一次真实 P2P 传输。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

[返回B300 专题](b300-bf16-gemm.md#metrics) · [GPU Wiki 目录](../../../../README.md)
