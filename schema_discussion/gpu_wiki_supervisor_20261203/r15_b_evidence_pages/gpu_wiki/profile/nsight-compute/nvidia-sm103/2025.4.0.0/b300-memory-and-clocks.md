# B300 · 物理读写、TMA 与各级时钟

这批报告均采自同一公开研究，collector 2025.4.0.0、importer 2025.4.1.0。C1/C2/C3 指三个独立 campaign，G 指 GEMM 或校准部分；相同编号在不同 campaign 中仍是不同 action。链接可打开对应报告 SHA、函数及输入。

<a id="dram-bytes-read-avg-field"></a>

## `dram__bytes_read.avg`

DRAM 接口读取字节。原 rollup 为 各计量实例的平均。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 269161220.00 byte；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 269157188.00 byte；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 269159376.00 byte；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 269156748.00 byte；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 269173692.00 byte；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 269157724.00 byte。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 269176768.00 byte；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 269178924.00 byte；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 269156976.00 byte；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 269158620.00 byte；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 269156640.00 byte；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 269178388.00 byte。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 269163588.00 byte；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 269158888.00 byte；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 269156676.00 byte；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 269156628.00 byte；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 269158904.00 byte；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 269178384.00 byte。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 680464.00 byte；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 959600.00 byte；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 926196.00 byte；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 54717880.00 byte；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 32092500.00 byte；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 18186608.00 byte；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 16837456.00 byte；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 8527928.00 byte；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 4329020.00 byte；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 269157864.00 byte。

<a id="dram-bytes-read-max-field"></a>

## `dram__bytes_read.max`

DRAM 接口读取字节。原 rollup 为 各计量实例的最大值。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 287119872.00 byte；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 287115008.00 byte；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 287117312.00 byte；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 287114496.00 byte；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 287139584.00 byte；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 287115008.00 byte。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 287140096.00 byte；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 287141632.00 byte；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 287114752.00 byte；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 287117056.00 byte；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 287114496.00 byte；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 287141632.00 byte。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 287124992.00 byte；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 287116800.00 byte；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 287114240.00 byte；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 287114240.00 byte；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 287118080.00 byte；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 287142656.00 byte。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 760064.00 byte；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 1082880.00 byte；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 1036544.00 byte；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 59428096.00 byte；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 34472960.00 byte；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 19679488.00 byte；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 18046464.00 byte；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 9120000.00 byte；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 4642304.00 byte；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 287117056.00 byte。

<a id="dram-bytes-read-min-field"></a>

## `dram__bytes_read.min`

DRAM 接口读取字节。原 rollup 为 各计量实例的最小值。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 143558144.00 byte；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 143557120.00 byte；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 143557632.00 byte；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 143556608.00 byte；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 143565312.00 byte；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 143557120.00 byte。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 143566336.00 byte；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 143567872.00 byte；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 143556608.00 byte；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 143557120.00 byte；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 143556608.00 byte；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 143567360.00 byte。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 143558656.00 byte；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 143557120.00 byte；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 143556608.00 byte；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 143556608.00 byte；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 143557632.00 byte；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 143567872.00 byte。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 260864.00 byte；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 358912.00 byte；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 331776.00 byte；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 23610880.00 byte；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 15272960.00 byte；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 7953152.00 byte；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 8477952.00 byte；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 4399616.00 byte；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 2258944.00 byte；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 143556608.00 byte。

<a id="dram-bytes-read-sum-field"></a>

## `dram__bytes_read.sum`

DRAM 接口读取字节。原 rollup 为 所有实例的总和。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 17226318080.00 byte；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 17226060032.00 byte；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 17226200064.00 byte；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 17226031872.00 byte；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 17227116288.00 byte；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 17226094336.00 byte。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 17227313152.00 byte；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 17227451136.00 byte；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 17226046464.00 byte；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 17226151680.00 byte；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 17226024960.00 byte；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 17227416832.00 byte。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 17226469632.00 byte；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 17226168832.00 byte；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 17226027264.00 byte；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 17226024192.00 byte；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 17226169856.00 byte；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 17227416576.00 byte。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 43549696.00 byte；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 61414400.00 byte；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 59276544.00 byte；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 3501944320.00 byte；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 2053920000.00 byte；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 1163942912.00 byte；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 1077597184.00 byte；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 545787392.00 byte；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 277057280.00 byte；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 17226103296.00 byte。

<a id="dram-bytes-write-avg-field"></a>

## `dram__bytes_write.avg`

DRAM 接口写入字节。原 rollup 为 各计量实例的平均。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 79732.00 byte；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 83948.00 byte；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 82356.00 byte；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 80216.00 byte；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 80868.00 byte；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 81460.00 byte。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 82752.00 byte；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 83400.00 byte；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 80128.00 byte；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 80864.00 byte；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 80184.00 byte；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 82868.00 byte。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 83548.00 byte；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 80624.00 byte；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 83032.00 byte；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 82208.00 byte；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 83304.00 byte；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 83528.00 byte。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 1053392.00 byte；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 1060132.00 byte；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 1058804.00 byte；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 4257788.00 byte；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 4277340.00 byte；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 4254888.00 byte；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 1125868.00 byte；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 1066868.00 byte；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 1072028.00 byte；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 86064.00 byte。

<a id="dram-bytes-write-max-field"></a>

## `dram__bytes_write.max`

DRAM 接口写入字节。原 rollup 为 各计量实例的最大值。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 90624.00 byte；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 96768.00 byte；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 91136.00 byte；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 91904.00 byte；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 93440.00 byte；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 94464.00 byte。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 94720.00 byte；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 94208.00 byte；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 90880.00 byte；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 93696.00 byte；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 94464.00 byte；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 93952.00 byte。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 97024.00 byte；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 93952.00 byte；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 94208.00 byte；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 91904.00 byte；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 94720.00 byte；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 95488.00 byte。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 1149952.00 byte；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 1165568.00 byte；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 1167616.00 byte；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 4549376.00 byte；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 4569344.00 byte；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 4558592.00 byte；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 1208320.00 byte；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 1155328.00 byte；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 1154048.00 byte；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 97536.00 byte。

<a id="dram-bytes-write-min-field"></a>

## `dram__bytes_write.min`

DRAM 接口写入字节。原 rollup 为 各计量实例的最小值。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 38912.00 byte；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 45056.00 byte；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 43264.00 byte；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 41984.00 byte；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 40448.00 byte；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 41728.00 byte。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 39936.00 byte；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 43776.00 byte；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 39936.00 byte；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 43008.00 byte；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 39424.00 byte；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 42752.00 byte。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 42496.00 byte；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 39424.00 byte；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 44032.00 byte；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 43264.00 byte；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 40704.00 byte；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 42752.00 byte。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 445952.00 byte；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 448256.00 byte；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 408320.00 byte；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 2272000.00 byte；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 2275072.00 byte；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 2260736.00 byte；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 598784.00 byte；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 574208.00 byte；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 574976.00 byte；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 44288.00 byte。

<a id="dram-bytes-write-sum-field"></a>

## `dram__bytes_write.sum`

DRAM 接口写入字节。原 rollup 为 所有实例的总和。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-copy-campaigns.md#campaign-1-ncu-00-ldgsts-s2-bif16) 5102848.00 byte；[C1-01](b300-copy-campaigns.md#campaign-1-ncu-01-tma-s2-bif16) 5372672.00 byte；[C1-02](b300-copy-campaigns.md#campaign-1-ncu-02-tma-s4-bif32) 5270784.00 byte；[C1-03](b300-copy-campaigns.md#campaign-1-ncu-03-ldgsts-s4-bif32) 5133824.00 byte；[C1-04](b300-copy-campaigns.md#campaign-1-ncu-04-ldgsts-s8-bif64) 5175552.00 byte；[C1-05](b300-copy-campaigns.md#campaign-1-ncu-05-tma-s8-bif64) 5213440.00 byte。

**campaign-2**　[C2-00](b300-copy-campaigns.md#campaign-2-ncu-00-ldgsts-s2-bif16) 5296128.00 byte；[C2-01](b300-copy-campaigns.md#campaign-2-ncu-01-tma-s2-bif16) 5337600.00 byte；[C2-02](b300-copy-campaigns.md#campaign-2-ncu-02-tma-s4-bif32) 5128192.00 byte；[C2-03](b300-copy-campaigns.md#campaign-2-ncu-03-ldgsts-s4-bif32) 5175296.00 byte；[C2-04](b300-copy-campaigns.md#campaign-2-ncu-04-ldgsts-s8-bif64) 5131776.00 byte；[C2-05](b300-copy-campaigns.md#campaign-2-ncu-05-tma-s8-bif64) 5303552.00 byte。

**campaign-3**　[C3-00](b300-copy-campaigns.md#campaign-3-ncu-00-ldgsts-s2-bif16) 5347072.00 byte；[C3-01](b300-copy-campaigns.md#campaign-3-ncu-01-tma-s2-bif16) 5159936.00 byte；[C3-02](b300-copy-campaigns.md#campaign-3-ncu-02-tma-s4-bif32) 5314048.00 byte；[C3-03](b300-copy-campaigns.md#campaign-3-ncu-03-ldgsts-s4-bif32) 5261312.00 byte；[C3-04](b300-copy-campaigns.md#campaign-3-ncu-04-ldgsts-s8-bif64) 5331456.00 byte；[C3-05](b300-copy-campaigns.md#campaign-3-ncu-05-tma-s8-bif64) 5345792.00 byte。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 67417088.00 byte；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 67848448.00 byte；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 67763456.00 byte；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 272498432.00 byte；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 273749760.00 byte；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 272312832.00 byte；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 72055552.00 byte；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 68279552.00 byte；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 68609792.00 byte；[G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) 5508096.00 byte。

<a id="sm-cycles-elapsed-avg-per-second-field"></a>

## `sm__cycles_elapsed.avg.per_second`

按 elapsed 窗换算的 SM 时钟率。原 rollup 为 各计量实例的平均。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) 2019172692.19 hz；[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) 2018996889.91 hz。

**campaign-2**　[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) 2018117254.17 hz；[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) 2018081179.38 hz。

**campaign-3**　[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) 2019220537.89 hz；[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) 2019462981.41 hz。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 1822162359.62 hz；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 1830701109.34 hz；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 1835075869.36 hz；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 1877975379.90 hz；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 1836132797.05 hz；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 1842309548.27 hz；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 1896799386.15 hz；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 1880973964.47 hz；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 1853457340.64 hz。

<a id="sm-cycles-elapsed-max-per-second-field"></a>

## `sm__cycles_elapsed.max.per_second`

按 elapsed 窗换算的 SM 时钟率。原 rollup 为 各计量实例的最大值。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) 2032489097.88 hz；[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) 2032490728.67 hz。

**campaign-2**　[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) 2030400107.14 hz；[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) 2030377579.19 hz。

**campaign-3**　[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) 2032492941.43 hz；[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) 2032489845.79 hz。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 1840898378.58 hz；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 1849848714.07 hz；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 1851592804.50 hz；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 1885566994.28 hz；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 1844431570.34 hz；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 1853547455.51 hz；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 1903602746.53 hz；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 1890362256.96 hz；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 1863328187.58 hz。

<a id="sm-cycles-elapsed-min-per-second-field"></a>

## `sm__cycles_elapsed.min.per_second`

按 elapsed 窗换算的 SM 时钟率。原 rollup 为 各计量实例的最小值。比较不同 rollup 时先确认计量实例与窗口。

**campaign-1**　[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) 1920013114.01 hz；[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) 1919895433.64 hz。

**campaign-2**　[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) 1916085909.43 hz；[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) 1915784971.49 hz。

**campaign-3**　[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) 1919865327.38 hz；[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) 1919751422.74 hz。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 1801871229.26 hz；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 1809237897.13 hz；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 1817069918.54 hz；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 1867608028.53 hz；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 1826174453.31 hz；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 1830592413.36 hz；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 1891286813.37 hz；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 1871764976.35 hz；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 1844208945.26 hz。

<a id="sm-cycles-elapsed-sum-per-second-field"></a>

## `sm__cycles_elapsed.sum.per_second`

按 elapsed 窗换算的 SM 时钟率。原 rollup 为 所有实例的总和。总和时钟不能当作单 SM 核心时钟。

**campaign-1**　[C1-00](b300-umma-campaigns.md#campaign-1-ncu-00-umma-1sm-n256-d256) 298837558443.87 hz；[C1-01](b300-umma-campaigns.md#campaign-1-ncu-01-umma-2sm-n256-d256) 298811539706.07 hz。

**campaign-2**　[C2-00](b300-umma-campaigns.md#campaign-2-ncu-00-umma-1sm-n256-d256) 298681353617.31 hz；[C2-01](b300-umma-campaigns.md#campaign-2-ncu-01-umma-2sm-n256-d256) 298676014547.71 hz。

**campaign-3**　[C3-00](b300-umma-campaigns.md#campaign-3-ncu-00-umma-1sm-n256-d256) 298844639608.29 hz；[C3-01](b300-umma-campaigns.md#campaign-3-ncu-01-umma-2sm-n256-d256) 298880521249.25 hz。

**gemm-profile-hot**　[G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) 269680029223.23 hz；[G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) 270943764183.06 hz；[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) 271591228665.63 hz；[G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) 277940356224.60 hz；[G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) 271747653963.15 hz；[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) 272661813143.93 hz；[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) 280726309149.57 hz；[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) 278384146741.99 hz；[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) 274311686415.22 hz。

<a id="l1tex-m-xbar2l1tex-read-bytes-mem-global-op-tma-ld-avg-field"></a>

## `l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.avg`

global TMA 从 L2 流经 L1TEX 的读取字节。原 rollup 为 各计量实例的平均。比较不同 rollup 时先确认计量实例与窗口。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `10882518.49` byte | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) |
| `7255012.32` byte | [G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `87060147.89` byte | [G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) |
| `58040098.59` byte | [G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |
| `9068765.41` byte | [G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `116391936.00` byte | [G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |

<a id="l1tex-m-xbar2l1tex-read-bytes-mem-global-op-tma-ld-max-field"></a>

## `l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.max`

global TMA 从 L2 流经 L1TEX 的读取字节。原 rollup 为 各计量实例的最大值。比较不同 rollup 时先确认计量实例与窗口。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `11010048.00` byte | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) |
| `8388608.00` byte | [G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `88080384.00` byte | [G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) |
| `58720256.00` byte | [G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |
| `10485760.00` byte | [G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `116391936.00` byte | [G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |

<a id="l1tex-m-xbar2l1tex-read-bytes-mem-global-op-tma-ld-min-field"></a>

## `l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.min`

global TMA 从 L2 流经 L1TEX 的读取字节。原 rollup 为 各计量实例的最小值。比较不同 rollup 时先确认计量实例与窗口。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `9437184.00` byte | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) |
| `6291456.00` byte | [G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `0.00` byte | [G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `84934656.00` byte | [G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) |
| `54525952.00` byte | [G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |
| `116391936.00` byte | [G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |

<a id="l1tex-m-xbar2l1tex-read-bytes-mem-global-op-tma-ld-sum-field"></a>

## `l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum`

global TMA 从 L2 流经 L1TEX 的读取字节。原 rollup 为 所有实例的总和。比较不同 rollup 时先确认计量实例与窗口。

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1610612736.00` byte | [G-00](b300-bf16-launch-comparison.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta)、[G-06](b300-bf16-launch-comparison.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) |
| `1073741824.00` byte | [G-01](b300-bf16-launch-comparison.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256)、[G-02](b300-bf16-launch-comparison.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported)、[G-07](b300-bf16-launch-comparison.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) |
| `12884901888.00` byte | [G-03](b300-bf16-launch-comparison.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) |
| `8589934592.00` byte | [G-04](b300-bf16-launch-comparison.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256)、[G-05](b300-bf16-launch-comparison.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) |
| `1342177280.00` byte | [G-08](b300-bf16-launch-comparison.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) |
| `17226006528.00` byte | [G-cal](b300-tma-byte-calibration.md#gemm-profile-hot-calibration-tma-stream) |

[返回B300 专题](b300-bf16-gemm.md#metrics) · [GPU Wiki 目录](../../../../README.md)
