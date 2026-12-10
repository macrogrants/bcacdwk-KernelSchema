# FlashKDA：哪一段占用了行处理时间？

作者使用程序内 phase 仪表划分开销。先匹配 B300 的输入 N 与 row group，比较同一行各阶段的 cycles 和份额，再用全核时窗核 prologue/epilogue。六份 NCU 输入未随固定树发布，phase 数值只按作者的仪表解释。[固定发布版本](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) [返回主题](instructions.md#flashkda-phase) · [Wiki 入口](../../../README.md)

## 阶段周期及占行窗的份额

| 实际输入 | 阶段 | cycles | 平均份额（%） | 份额最小 / 最大（%） |
| --- | --- | --- | --- | --- |
| <a id="v-afa08da8eb7a"></a>b300，regular，N=1，756 行 | `akk_aqk` | 4477.631 | 27.434 | 27.425 / 27.448 |
| <a id="v-a8f355458ac5"></a>b300，regular，N=1，756 行 | `chunk_end_sync` | 72.241 | 0.443 | 0.442 / 0.443 |
| <a id="v-82e5a6a832b3"></a>b300，regular，N=1，756 行 | `m_tiles` | 2316.62 | 14.194 | 14.171 / 14.216 |
| <a id="v-803d30205b04"></a>b300，regular，N=1，756 行 | `p1_p2` | 5421.265 | 33.216 | 33.199 / 33.247 |
| <a id="v-44cc7e0cd571"></a>b300，regular，N=1，756 行 | `prep` | 3115.756 | 19.09 | 19.004 / 19.141 |
| <a id="v-7a729c0d5e9c"></a>b300，regular，N=1，756 行 | `u_o` | 466.754 | 2.86 | 2.85 / 2.878 |
| <a id="v-0d60c3e2131e"></a>b300，regular，N=1，756 行 | `ut_w_chain` | 451.22 | 2.765 | 2.763 / 2.766 |
| <a id="v-a4e786fd86e1"></a>b300，chunk_end，N=1，12 行 | `akk_aqk` | 6768.0 | 12.861 | 12.83 / 12.894 |
| <a id="v-b46afb39719c"></a>b300，chunk_end，N=1，12 行 | `chunk_end_sync` | 31055.5 | 59.014 | 58.948 / 59.098 |
| <a id="v-d71ab23367c7"></a>b300，chunk_end，N=1，12 行 | `m_tiles` | 4605.139 | 8.751 | 8.707 / 8.795 |
| <a id="v-767a969ae58e"></a>b300，chunk_end，N=1，12 行 | `p1_p2` | 5423.0 | 10.305 | 10.294 / 10.312 |
| <a id="v-a31d7a212c7c"></a>b300，chunk_end，N=1，12 行 | `prep` | 3793.222 | 7.208 | 7.199 / 7.214 |
| <a id="v-d4d048a5578c"></a>b300，chunk_end，N=1，12 行 | `u_o` | 464.75 | 0.883 | 0.861 / 0.91 |
| <a id="v-5e463b7db076"></a>b300，chunk_end，N=1，12 行 | `ut_w_chain` | 514.472 | 0.978 | 0.963 / 1.004 |
| <a id="v-aa798af045d5"></a>b300，all，N=1，768 行 | `akk_aqk` | 4513.418 | 26.724 | 26.716 / 26.738 |
| <a id="v-3f263d92b1aa"></a>b300，all，N=1，768 行 | `chunk_end_sync` | 556.354 | 3.294 | 3.286 / 3.302 |
| <a id="v-b962094044ff"></a>b300，all，N=1，768 行 | `m_tiles` | 2352.378 | 13.929 | 13.905 / 13.952 |
| <a id="v-a9397e123da4"></a>b300，all，N=1，768 行 | `p1_p2` | 5421.292 | 32.1 | 32.085 / 32.129 |
| <a id="v-07303e7cf8ac"></a>b300，all，N=1，768 行 | `prep` | 3126.342 | 18.511 | 18.429 / 18.559 |
| <a id="v-9f208c116940"></a>b300，all，N=1，768 行 | `u_o` | 466.723 | 2.764 | 2.753 / 2.781 |
| <a id="v-4c695d4cced3"></a>b300，all，N=1，768 行 | `ut_w_chain` | 452.209 | 2.678 | 2.677 / 2.678 |
| <a id="v-e51c5d81f72f"></a>b300，regular，N=16，12096 行 | `akk_aqk` | 5533.927 | 27.572 | 27.559 / 27.582 |
| <a id="v-c3c7d6c73b2d"></a>b300，regular，N=16，12096 行 | `chunk_end_sync` | 83.033 | 0.414 | 0.413 / 0.414 |
| <a id="v-67581f4303a2"></a>b300，regular，N=16，12096 行 | `m_tiles` | 2864.018 | 14.27 | 14.264 / 14.273 |
| <a id="v-fc5c8a01a25c"></a>b300，regular，N=16，12096 行 | `p1_p2` | 6539.347 | 32.582 | 32.572 / 32.598 |
| <a id="v-46fa17eb6c8d"></a>b300，regular，N=16，12096 行 | `prep` | 3723.362 | 18.551 | 18.536 / 18.57 |
| <a id="v-31e8aaf7e7df"></a>b300，regular，N=16，12096 行 | `u_o` | 594.199 | 2.961 | 2.941 / 2.976 |
| <a id="v-bc617621b964"></a>b300，regular，N=16，12096 行 | `ut_w_chain` | 732.622 | 3.65 | 3.646 / 3.657 |
| <a id="v-0f63d598ce09"></a>b300，chunk_end，N=16，192 行 | `akk_aqk` | 9034.979 | 13.366 | 13.327 / 13.395 |
| <a id="v-b2eb17b08b94"></a>b300，chunk_end，N=16，192 行 | `chunk_end_sync` | 39547.604 | 58.505 | 58.433 / 58.562 |
| <a id="v-66913663f3a6"></a>b300，chunk_end，N=16，192 行 | `m_tiles` | 5815.938 | 8.604 | 8.578 / 8.617 |
| <a id="v-608d8ea1b172"></a>b300，chunk_end，N=16，192 行 | `p1_p2` | 6675.545 | 9.876 | 9.816 / 9.957 |
| <a id="v-60791683580f"></a>b300，chunk_end，N=16，192 行 | `prep` | 4983.012 | 7.372 | 7.341 / 7.391 |
| <a id="v-debc1275727a"></a>b300，chunk_end，N=16，192 行 | `u_o` | 779.33 | 1.153 | 1.11 / 1.176 |
| <a id="v-0aaae108f3ec"></a>b300，chunk_end，N=16，192 行 | `ut_w_chain` | 759.993 | 1.124 | 1.086 / 1.146 |
| <a id="v-12708d6410cf"></a>b300，all，N=16，12288 行 | `akk_aqk` | 5588.631 | 26.852 | 26.839 / 26.861 |
| <a id="v-c6d7ef614e68"></a>b300，all，N=16，12288 行 | `chunk_end_sync` | 699.667 | 3.362 | 3.359 / 3.365 |
| <a id="v-f25da59a8f32"></a>b300，all，N=16，12288 行 | `m_tiles` | 2910.142 | 13.982 | 13.977 / 13.986 |
| <a id="v-7de5ba7e3503"></a>b300，all，N=16，12288 行 | `p1_p2` | 6541.475 | 31.43 | 31.422 / 31.443 |
| <a id="v-e1073244cac8"></a>b300，all，N=16，12288 行 | `prep` | 3743.044 | 17.984 | 17.967 / 18.003 |
| <a id="v-fd173d19c898"></a>b300，all，N=16，12288 行 | `u_o` | 597.092 | 2.869 | 2.851 / 2.882 |
| <a id="v-abbfa6ad8d21"></a>b300，all，N=16，12288 行 | `ut_w_chain` | 733.049 | 3.522 | 3.518 / 3.529 |
| <a id="v-fb3bd53e0709"></a>b300，regular，N=128，96768 行 | `akk_aqk` | 6552.335 | 24.715 | 24.69 / 24.734 |
| <a id="v-3ef3f1b6e507"></a>b300，regular，N=128，96768 行 | `chunk_end_sync` | 104.731 | 0.395 | 0.394 / 0.396 |
| <a id="v-97ad38e32707"></a>b300，regular，N=128，96768 行 | `m_tiles` | 3957.216 | 14.926 | 14.917 / 14.932 |
| <a id="v-a14550145fbc"></a>b300，regular，N=128，96768 行 | `p1_p2` | 7626.961 | 28.768 | 28.748 / 28.801 |
| <a id="v-41b099d1b8d8"></a>b300，regular，N=128，96768 行 | `prep` | 6774.093 | 25.551 | 25.486 / 25.59 |
| <a id="v-d9e9d4d7c7aa"></a>b300，regular，N=128，96768 行 | `u_o` | 776.376 | 2.928 | 2.921 / 2.936 |
| <a id="v-a6f4a8bfd36f"></a>b300，regular，N=128，96768 行 | `ut_w_chain` | 720.34 | 2.717 | 2.714 / 2.72 |
| <a id="v-8d3eb7165956"></a>b300，chunk_end，N=128，1536 行 | `akk_aqk` | 12249.981 | 13.547 | 13.497 / 13.604 |
| <a id="v-0fe812f81d95"></a>b300，chunk_end，N=128，1536 行 | `chunk_end_sync` | 47784.36 | 52.844 | 52.714 / 52.94 |
| <a id="v-38bcb91015e5"></a>b300，chunk_end，N=128，1536 行 | `m_tiles` | 10077.431 | 11.144 | 11.128 / 11.167 |
| <a id="v-468404db1e8f"></a>b300，chunk_end，N=128，1536 行 | `p1_p2` | 9151.445 | 10.12 | 10.086 / 10.139 |
| <a id="v-7584d5ee6d61"></a>b300，chunk_end，N=128，1536 行 | `prep` | 8858.239 | 9.796 | 9.699 / 9.858 |
| <a id="v-d3e5d4480ac3"></a>b300，chunk_end，N=128，1536 行 | `u_o` | 1127.618 | 1.247 | 1.211 / 1.27 |
| <a id="v-dbff194c933d"></a>b300，chunk_end，N=128，1536 行 | `ut_w_chain` | 1176.734 | 1.301 | 1.282 / 1.335 |
| <a id="v-bcfb39b55d05"></a>b300，all，N=128，98304 行 | `akk_aqk` | 6641.361 | 24.141 | 24.119 / 24.161 |
| <a id="v-1d97bc36a955"></a>b300，all，N=128，98304 行 | `chunk_end_sync` | 849.725 | 3.089 | 3.085 / 3.093 |
| <a id="v-254a44ae830b"></a>b300，all，N=128，98304 行 | `m_tiles` | 4052.844 | 14.732 | 14.722 / 14.739 |
| <a id="v-4447ed8adac8"></a>b300，all，N=128，98304 行 | `p1_p2` | 7650.781 | 27.81 | 27.788 / 27.842 |
| <a id="v-ff3fafdbbd0c"></a>b300，all，N=128，98304 行 | `prep` | 6806.658 | 24.742 | 24.681 / 24.776 |
| <a id="v-39feca4eb252"></a>b300，all，N=128，98304 行 | `u_o` | 781.864 | 2.842 | 2.837 / 2.848 |
| <a id="v-909e8e533235"></a>b300，all，N=128，98304 行 | `ut_w_chain` | 727.471 | 2.644 | 2.643 / 2.646 |

## 整核时间与行间差异

[作者决策记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json)

| 输入与行数 | kernel/row 的窗口与前后处理 | 固定原件 |
| --- | --- | --- |
| <a id="v-7cfdf1f7eea8"></a>b300，regular，N=1，756 行 | certain_part_percent=27.434 %；epilogue_percent_of_kernel=3.787 %；kernel_cycles=18252.623 cycles；prefix_proxy_percent=46.524 %；prologue_percent_of_kernel=6.793 %；row_cycles=16321.488；row_spread_percent=0.201 % | `/phase_profile/cells/9` |
| <a id="v-fc857f509b1a"></a>b300，chunk_end，N=1，12 行 | certain_part_percent=12.861 %；epilogue_percent_of_kernel=1.757 %；kernel_cycles=54933.611 cycles；prefix_proxy_percent=20.069 %；prologue_percent_of_kernel=2.447 %；row_cycles=52624.083；row_spread_percent=0.464 % | `/phase_profile/cells/10` |
| <a id="v-7e6cb3454781"></a>b300，all，N=1，768 行 | certain_part_percent=26.724 %；epilogue_percent_of_kernel=3.695 %；kernel_cycles=18825.764 cycles；prefix_proxy_percent=45.236 %；prologue_percent_of_kernel=6.595 %；row_cycles=16888.716；row_spread_percent=0.202 % | `/phase_profile/cells/11` |
| <a id="v-0d546a841356"></a>b300，regular，N=16，12096 行 | certain_part_percent=27.572 %；epilogue_percent_of_kernel=3.665 %；kernel_cycles=22429.881 cycles；prefix_proxy_percent=46.124 %；prologue_percent_of_kernel=6.854 %；row_cycles=20070.508；row_spread_percent=0.048 % | `/phase_profile/cells/12` |
| <a id="v-9b76378b1519"></a>b300，chunk_end，N=16，192 行 | certain_part_percent=13.366 %；epilogue_percent_of_kernel=1.665 %；kernel_cycles=70330.179 cycles；prefix_proxy_percent=20.738 %；prologue_percent_of_kernel=2.222 %；row_cycles=67596.401；row_spread_percent=0.017 % | `/phase_profile/cells/13` |
| <a id="v-8ebf437fcb76"></a>b300，all，N=16，12288 行 | certain_part_percent=26.852 %；epilogue_percent_of_kernel=3.57 %；kernel_cycles=23178.323 cycles；prefix_proxy_percent=44.836 %；prologue_percent_of_kernel=6.635 %；row_cycles=20813.1；row_spread_percent=0.044 % | `/phase_profile/cells/14` |
| <a id="v-0779a6e24101"></a>b300，regular，N=128，96768 行 | certain_part_percent=24.715 %；epilogue_percent_of_kernel=3.967 %；kernel_cycles=29618.732 cycles；prefix_proxy_percent=50.266 %；prologue_percent_of_kernel=6.522 %；row_cycles=26512.052；row_spread_percent=0.224 % | `/phase_profile/cells/15` |
| <a id="v-888cb257dbe3"></a>b300，chunk_end，N=128，1536 行 | certain_part_percent=13.547 %；epilogue_percent_of_kernel=2.109 %；kernel_cycles=95053.431 cycles；prefix_proxy_percent=23.343 %；prologue_percent_of_kernel=2.76 %；row_cycles=90425.809；row_spread_percent=0.343 % | `/phase_profile/cells/16` |
| <a id="v-329b65b6e42d"></a>b300，all，N=128，98304 行 | certain_part_percent=24.141 %；epilogue_percent_of_kernel=3.877 %；kernel_cycles=30641.149 cycles；prefix_proxy_percent=48.883 %；prologue_percent_of_kernel=6.34 %；row_cycles=27510.704；row_spread_percent=0.207 % | `/phase_profile/cells/17` |
