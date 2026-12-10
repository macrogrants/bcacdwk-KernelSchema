# 公开 B300 搬运与 UMMA 的静态地址

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="traffic-window"></a>

## LDGSTS 的原报告到底计了什么

第一轮 2 stage、16 KiB/SM 在途、148 CTA ×128 threads 的 LDGSTS，kernel replay、单 pass。报告实得 (17,226,318,080 + 5,102,848) B / 5,534,048 ns = 3113.710 GB/s。作者另用 CUDA event 的有效输入带宽，三个各 30 次样本的组中位数再平均为 3121.525 GB/s。固定修订中同报告定位到 12 个 LDGSTS 地址；上述物理总量属于整次 launch。

同份 LDGSTS 报告、action、PC 与作者 .cu；字节归整个 launch。[报告 PC 的 PTX 与源码落在哪里](../../../../programming/sass/b300-blockscaled-mma.md#report-source)

<a id="umma"></a>

## 发射一个 MMA 与完整 kernel 的时间窗如何分开

在第一轮单 SM、N256/D256 的报告中查函数 umma_1sm_m128n256k16_d256。作者 .cu 第 67 行对应第一个 UTCHMMA，70 行另有 255 个静态位置，71 行 UTCBAR 属 commit。2SM 是独立报告及函数。kernel event、active SM 数、每次 commit/wait 和原样本中位数必须各记分母。

同份 UMMA 报告、action、PC 与作者 .cu；逐 PC 动态计数缺。[报告 PC 的 PTX 与源码落在哪里](../../../../programming/sass/b300-blockscaled-mma.md#report-source)

[采集版 .cu 第20行](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L20) · [发布包与数据来源](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38)

编辑原证索引。[r11_b_pc.tsv](../../../../../r11_b_pc.tsv) · [r12_a_moral_reports.tsv](../../../../../r12_a_moral_reports.tsv) · [r12_a_moral_groups.tsv](../../../../../r12_a_moral_groups.tsv)
