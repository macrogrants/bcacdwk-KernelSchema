# RTX-5080 硬件与适用口径

GB203 的数据来自 Jarmusch 等报告的 RTX GeForce 5080。片上容量、独立链吞吐和测量时钟各有自己的原表或采样区间。 [Wiki 入口](../../README.md)


<a id="compute"></a>

### 执行单元与算术精度



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-9585789e99b7"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 =  | =FP32 per SM | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=4 |
| <a id="aaron-jarmus-08d5a5321bc8"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 =  | =FP64 per SM | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=6 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-0b16d3c38c28"></a>FP32 per SM | Unified INT32/FP32 Unit | GB203；Jarmusch 等；GB203 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 4 td 3 |
| <a id="v-68c8f8b26dc2"></a>FP64 per SM | 2 | GB203；Jarmusch 等；GB203 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 6 td 3 |



<a id="execution-limits"></a>

### 执行资源与启动上限



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-8210ad175195"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 =  | =GPU Name | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=3 |
| <a id="aaron-jarmus-b5d57a9a9f1d"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 =  | =INT32 per SM | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=5 |
| <a id="aaron-jarmus-4bcfe76fe38a"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 =  | =tensor cores | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=7 |
| <a id="aaron-jarmus-9d914e683a4b"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 =  | =Transformer Engine | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=8 |
| <a id="aaron-jarmus-7c06f21b7799"></a>S5.T4 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 (5th-Gen) =  | =Supported Datatypes | [原文](https://arxiv.org/html/2507.10789v2#S5.T4)  tr=2 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-2c2f6ece5faa"></a>GPU Name | RTX GeForce 5080 | GB203；Jarmusch 等；GB203 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 3 td 3 |
| <a id="v-2b21ce0717e8"></a>INT32 per SM | Unified INT32/FP32 Unit | GB203；Jarmusch 等；GB203 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 5 td 3 |
| <a id="v-22217ad5cb7b"></a>tensor cores | 5th gen (supports FP4 and FP6) | GB203；Jarmusch 等；GB203 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 7 td 3 |
| <a id="v-9d56082adcf6"></a>Transformer Engine | 2nd gen | GB203；Jarmusch 等；GB203 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 8 td 3 |
| <a id="v-14a3b66a7774"></a>Supported Datatypes | FP4, FP6, FP8, INT8, FP16, BF16, TF32, FP64 | GB203 (5th-Gen)；Jarmusch 等；GB203 (5th-Gen) | [原文](https://arxiv.org/html/2507.10789v2#S5.T4)  tr 2 td 2 |



<a id="identity"></a>

### 芯片与实例身份



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-25b17869aad2"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 =  | =Architecture | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=2 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-b5551163ae83"></a>Architecture | Blackwell | GB203；Jarmusch 等；GB203 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 2 td 3 |



<a id="memory"></a>

### 显存与带宽



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-4b37196dc272"></a>S3.T2 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 unified 256 =  | Memory Unit L0 i-cache Register File Size (KB/SM)=Global Memory (GB) | [原文](https://arxiv.org/html/2507.10789v2#S3.T2)  tr=7 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-fcae4e5e6873"></a>Global Memory (GB) | 16 (GDDR7) GB | GB203；Jarmusch 等；GB203 | [原文](https://arxiv.org/html/2507.10789v2#S3.T2)  tr 7 td 3 |



<a id="on-chip-memory"></a>

### 片上存储


论文写 MB/SM 的 L2 数字能否再乘 SM 数？

<a id="reading-paper"></a>

Jarmusch 等表 II 的 GH100、GB203 是两个独立列，L0 i-cache 和寄存器各有两格。L2 原表单位写 MB/SM，正文按设备讨论容量。保留原标签。表 IV 列 GB203 有 tcgen05，图注又称 sm_120a 尚不支持。另一篇 B200 论文表 VI 将 FP4、FP6 的 C/D 列作 FP16，正文 §VI.B 却称采用 .f32 输出和 FP32 accumulation。 重建列名属于提取更正。两篇各自的表内/正文冲突保留署名，B200 数值仅按该论文原操作身份，正式数值精度需同构建 descriptor、SASS 与输出。


**Aaron Jarmusch 等论文的固定行**

[原文](https://arxiv.org/html/2507.10789v2#S3.T2)

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-fa0c34b3c4c7"></a>S3.T2 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 unified 256 =  | Memory Unit L0 i-cache Register File Size (KB/SM)=L1 cache Size (KB/SM) | tr=4 |
| <a id="aaron-jarmus-ddfe5c8fbbd6"></a>S3.T2 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 unified 256 =  | Memory Unit L0 i-cache Register File Size (KB/SM)=Shared Memory Size (KB/SM) | tr=5 |
| <a id="aaron-jarmus-d0cb21372bb2"></a>S3.T2 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 unified 256 =  | Memory Unit L0 i-cache Register File Size (KB/SM)=L2 Cache (Size MB/SM) | tr=6 |



**论文作者卡档或支持表**

适用范围：GB203；Jarmusch 等；GB203 · [原文](https://arxiv.org/html/2507.10789v2#S3.T2)

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-f2d877329d45"></a>L0 i-cache | unified | tr 2 td 3 |
| <a id="v-df6f1fd480b3"></a>Register File Size (KB/SM) | 256 KB/SM | tr 3 td 3 |
| <a id="v-7cc081d14068"></a>L1 cache Size (KB/SM) | 128 (unified) KB/SM | tr 4 td 3 |
| <a id="v-88be887ffaf8"></a>Shared Memory Size (KB/SM) | (unified) KB/SM | tr 5 td 3 |
| <a id="v-c8f356cebdaa"></a>L2 Cache (Size MB/SM) | 65 (1 partition) MB/SM | tr 6 td 3 |



<a id="tensor-core"></a>

### 矩阵计算与乘加



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-ce2951c222b8"></a>S5.T4 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GB203 (5th-Gen) =  | =MMA Instructions | [原文](https://arxiv.org/html/2507.10789v2#S5.T4)  tr=3 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-ef5b93208fc4"></a>MMA Instructions | mma, wmma, tcgen05 | GB203 (5th-Gen)；Jarmusch 等；GB203 (5th-Gen) | [原文](https://arxiv.org/html/2507.10789v2#S5.T4)  tr 3 td 2 |
