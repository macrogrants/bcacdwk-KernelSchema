# E20052 FlashKDA 分相周期与整核时长

FlashKDA regular、N=1、756 行的统计报告 row_cycles=16,321.488、kernel_cycles=18,252.623。行内阶段占比要除行周期，prologue/epilogue 的百分比用整核周期；二者混用会重算或漏算工作。

**为什么行处理的阶段占比不能代入整次 kernel 的时长？**

<a id="row-phases"></a>

## FlashKDA：哪一段占用了行处理时间？

作者使用程序内 phase 仪表划分开销。 先匹配 B300 的输入 N 与 row group，比较同一行各阶段的 cycles 和份额，再用全核时窗核 prologue/epilogue。 六份 NCU 输入未随固定树发布，phase 数值只按作者的仪表解释。

| 实际输入 | 阶段 | cycles | 平均份额（%） | 份额最小 / 最大（%） |
| --- | --- | --- | --- | --- |
| b300，regular，N=1，756 行 | `akk_aqk` | 4477.631 | 27.434 | 27.425 / 27.448 |
| b300，regular，N=1，756 行 | `chunk_end_sync` | 72.241 | 0.443 | 0.442 / 0.443 |
| b300，regular，N=1，756 行 | `m_tiles` | 2316.62 | 14.194 | 14.171 / 14.216 |
| b300，regular，N=1，756 行 | `p1_p2` | 5421.265 | 33.216 | 33.199 / 33.247 |
| b300，regular，N=1，756 行 | `prep` | 3115.756 | 19.09 | 19.004 / 19.141 |
| b300，regular，N=1，756 行 | `u_o` | 466.754 | 2.86 | 2.85 / 2.878 |
| b300，regular，N=1，756 行 | `ut_w_chain` | 451.22 | 2.765 | 2.763 / 2.766 |
| b300，chunk_end，N=1，12 行 | `akk_aqk` | 6768.0 | 12.861 | 12.83 / 12.894 |
| b300，chunk_end，N=1，12 行 | `chunk_end_sync` | 31055.5 | 59.014 | 58.948 / 59.098 |
| b300，chunk_end，N=1，12 行 | `m_tiles` | 4605.139 | 8.751 | 8.707 / 8.795 |
| b300，chunk_end，N=1，12 行 | `p1_p2` | 5423.0 | 10.305 | 10.294 / 10.312 |
| b300，chunk_end，N=1，12 行 | `prep` | 3793.222 | 7.208 | 7.199 / 7.214 |
| b300，chunk_end，N=1，12 行 | `u_o` | 464.75 | 0.883 | 0.861 / 0.91 |
| b300，chunk_end，N=1，12 行 | `ut_w_chain` | 514.472 | 0.978 | 0.963 / 1.004 |
| b300，all，N=1，768 行 | `akk_aqk` | 4513.418 | 26.724 | 26.716 / 26.738 |
| b300，all，N=1，768 行 | `chunk_end_sync` | 556.354 | 3.294 | 3.286 / 3.302 |
| b300，all，N=1，768 行 | `m_tiles` | 2352.378 | 13.929 | 13.905 / 13.952 |
| b300，all，N=1，768 行 | `p1_p2` | 5421.292 | 32.1 | 32.085 / 32.129 |
| b300，all，N=1，768 行 | `prep` | 3126.342 | 18.511 | 18.429 / 18.559 |
| b300，all，N=1，768 行 | `u_o` | 466.723 | 2.764 | 2.753 / 2.781 |
| b300，all，N=1，768 行 | `ut_w_chain` | 452.209 | 2.678 | 2.677 / 2.678 |
| b300，regular，N=16，12096 行 | `akk_aqk` | 5533.927 | 27.572 | 27.559 / 27.582 |
| b300，regular，N=16，12096 行 | `chunk_end_sync` | 83.033 | 0.414 | 0.413 / 0.414 |
| b300，regular，N=16，12096 行 | `m_tiles` | 2864.018 | 14.27 | 14.264 / 14.273 |
| b300，regular，N=16，12096 行 | `p1_p2` | 6539.347 | 32.582 | 32.572 / 32.598 |
| b300，regular，N=16，12096 行 | `prep` | 3723.362 | 18.551 | 18.536 / 18.57 |
| b300，regular，N=16，12096 行 | `u_o` | 594.199 | 2.961 | 2.941 / 2.976 |
| b300，regular，N=16，12096 行 | `ut_w_chain` | 732.622 | 3.65 | 3.646 / 3.657 |
| b300，chunk_end，N=16，192 行 | `akk_aqk` | 9034.979 | 13.366 | 13.327 / 13.395 |
| b300，chunk_end，N=16，192 行 | `chunk_end_sync` | 39547.604 | 58.505 | 58.433 / 58.562 |
| b300，chunk_end，N=16，192 行 | `m_tiles` | 5815.938 | 8.604 | 8.578 / 8.617 |
| b300，chunk_end，N=16，192 行 | `p1_p2` | 6675.545 | 9.876 | 9.816 / 9.957 |
| b300，chunk_end，N=16，192 行 | `prep` | 4983.012 | 7.372 | 7.341 / 7.391 |
| b300，chunk_end，N=16，192 行 | `u_o` | 779.33 | 1.153 | 1.11 / 1.176 |
| b300，chunk_end，N=16，192 行 | `ut_w_chain` | 759.993 | 1.124 | 1.086 / 1.146 |
| b300，all，N=16，12288 行 | `akk_aqk` | 5588.631 | 26.852 | 26.839 / 26.861 |
| b300，all，N=16，12288 行 | `chunk_end_sync` | 699.667 | 3.362 | 3.359 / 3.365 |
| b300，all，N=16，12288 行 | `m_tiles` | 2910.142 | 13.982 | 13.977 / 13.986 |
| b300，all，N=16，12288 行 | `p1_p2` | 6541.475 | 31.43 | 31.422 / 31.443 |
| b300，all，N=16，12288 行 | `prep` | 3743.044 | 17.984 | 17.967 / 18.003 |
| b300，all，N=16，12288 行 | `u_o` | 597.092 | 2.869 | 2.851 / 2.882 |
| b300，all，N=16，12288 行 | `ut_w_chain` | 733.049 | 3.522 | 3.518 / 3.529 |
| b300，regular，N=128，96768 行 | `akk_aqk` | 6552.335 | 24.715 | 24.69 / 24.734 |
| b300，regular，N=128，96768 行 | `chunk_end_sync` | 104.731 | 0.395 | 0.394 / 0.396 |
| b300，regular，N=128，96768 行 | `m_tiles` | 3957.216 | 14.926 | 14.917 / 14.932 |
| b300，regular，N=128，96768 行 | `p1_p2` | 7626.961 | 28.768 | 28.748 / 28.801 |
| b300，regular，N=128，96768 行 | `prep` | 6774.093 | 25.551 | 25.486 / 25.59 |
| b300，regular，N=128，96768 行 | `u_o` | 776.376 | 2.928 | 2.921 / 2.936 |
| b300，regular，N=128，96768 行 | `ut_w_chain` | 720.34 | 2.717 | 2.714 / 2.72 |
| b300，chunk_end，N=128，1536 行 | `akk_aqk` | 12249.981 | 13.547 | 13.497 / 13.604 |
| b300，chunk_end，N=128，1536 行 | `chunk_end_sync` | 47784.36 | 52.844 | 52.714 / 52.94 |
| b300，chunk_end，N=128，1536 行 | `m_tiles` | 10077.431 | 11.144 | 11.128 / 11.167 |
| b300，chunk_end，N=128，1536 行 | `p1_p2` | 9151.445 | 10.12 | 10.086 / 10.139 |
| b300，chunk_end，N=128，1536 行 | `prep` | 8858.239 | 9.796 | 9.699 / 9.858 |
| b300，chunk_end，N=128，1536 行 | `u_o` | 1127.618 | 1.247 | 1.211 / 1.27 |
| b300，chunk_end，N=128，1536 行 | `ut_w_chain` | 1176.734 | 1.301 | 1.282 / 1.335 |
| b300，all，N=128，98304 行 | `akk_aqk` | 6641.361 | 24.141 | 24.119 / 24.161 |
| b300，all，N=128，98304 行 | `chunk_end_sync` | 849.725 | 3.089 | 3.085 / 3.093 |
| b300，all，N=128，98304 行 | `m_tiles` | 4052.844 | 14.732 | 14.722 / 14.739 |
| b300，all，N=128，98304 行 | `p1_p2` | 7650.781 | 27.81 | 27.788 / 27.842 |
| b300，all，N=128，98304 行 | `prep` | 6806.658 | 24.742 | 24.681 / 24.776 |
| b300，all，N=128，98304 行 | `u_o` | 781.864 | 2.842 | 2.837 / 2.848 |
| b300，all，N=128，98304 行 | `ut_w_chain` | 727.471 | 2.644 | 2.643 / 2.646 |

<a id="whole-kernel"></a>

## 整核时间与行间差异

| 输入与行数 | kernel/row 的窗口与前后处理 |
| --- | --- |
| b300，regular，N=1，756 行 | certain_part_percent=27.434 %，epilogue_percent_of_kernel=3.787 %，kernel_cycles=18252.623 cycles，prefix_proxy_percent=46.524 %，prologue_percent_of_kernel=6.793 %，row_cycles=16321.488，row_spread_percent=0.201 % |
| b300，chunk_end，N=1，12 行 | certain_part_percent=12.861 %，epilogue_percent_of_kernel=1.757 %，kernel_cycles=54933.611 cycles，prefix_proxy_percent=20.069 %，prologue_percent_of_kernel=2.447 %，row_cycles=52624.083，row_spread_percent=0.464 % |
| b300，all，N=1，768 行 | certain_part_percent=26.724 %，epilogue_percent_of_kernel=3.695 %，kernel_cycles=18825.764 cycles，prefix_proxy_percent=45.236 %，prologue_percent_of_kernel=6.595 %，row_cycles=16888.716，row_spread_percent=0.202 % |
| b300，regular，N=16，12096 行 | certain_part_percent=27.572 %，epilogue_percent_of_kernel=3.665 %，kernel_cycles=22429.881 cycles，prefix_proxy_percent=46.124 %，prologue_percent_of_kernel=6.854 %，row_cycles=20070.508，row_spread_percent=0.048 % |
| b300，chunk_end，N=16，192 行 | certain_part_percent=13.366 %，epilogue_percent_of_kernel=1.665 %，kernel_cycles=70330.179 cycles，prefix_proxy_percent=20.738 %，prologue_percent_of_kernel=2.222 %，row_cycles=67596.401，row_spread_percent=0.017 % |
| b300，all，N=16，12288 行 | certain_part_percent=26.852 %，epilogue_percent_of_kernel=3.57 %，kernel_cycles=23178.323 cycles，prefix_proxy_percent=44.836 %，prologue_percent_of_kernel=6.635 %，row_cycles=20813.1，row_spread_percent=0.044 % |
| b300，regular，N=128，96768 行 | certain_part_percent=24.715 %，epilogue_percent_of_kernel=3.967 %，kernel_cycles=29618.732 cycles，prefix_proxy_percent=50.266 %，prologue_percent_of_kernel=6.522 %，row_cycles=26512.052，row_spread_percent=0.224 % |
| b300，chunk_end，N=128，1536 行 | certain_part_percent=13.547 %，epilogue_percent_of_kernel=2.109 %，kernel_cycles=95053.431 cycles，prefix_proxy_percent=23.343 %，prologue_percent_of_kernel=2.76 %，row_cycles=90425.809，row_spread_percent=0.343 % |
| b300，all，N=128，98304 行 | certain_part_percent=24.141 %，epilogue_percent_of_kernel=3.877 %，kernel_cycles=30641.149 cycles，prefix_proxy_percent=48.883 %，prologue_percent_of_kernel=6.34 %，row_cycles=27510.704，row_spread_percent=0.207 % |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [FlashKDA 两种函数的寄存器与 CTA 驻留](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#other-captures)
