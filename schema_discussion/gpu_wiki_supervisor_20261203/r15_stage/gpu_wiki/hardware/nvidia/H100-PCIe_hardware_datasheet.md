# H100-PCIe 硬件与适用口径

Jarmusch 等使用 GH100 PCIe 与 GB203 对照；原作者的功耗、缓存工作集和测量方法各有对应的 GPU 列。 [Wiki 入口](../../README.md)


<a id="compute"></a>

### 执行单元与算术精度



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-f0023a1f7d64"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 =  | =FP32 per SM | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=4 |
| <a id="aaron-jarmus-313a1f73df08"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 =  | =FP64 per SM | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=6 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-a1c0db81178d"></a>FP32 per SM | 128 | GH100；Jarmusch 等；GH100 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 4 td 2 |
| <a id="v-2032f52bd1b7"></a>FP64 per SM | 64 | GH100；Jarmusch 等；GH100 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 6 td 2 |



<a id="execution-limits"></a>

### 执行资源与启动上限



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-48504552015f"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 =  | =GPU Name | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=3 |
| <a id="aaron-jarmus-01cd5db2f340"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 =  | =INT32 per SM | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=5 |
| <a id="aaron-jarmus-a1aaed5da1b6"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 =  | =tensor cores | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=7 |
| <a id="aaron-jarmus-19c461815e1d"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 =  | =Transformer Engine | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=8 |
| <a id="aaron-jarmus-54daf8f8c624"></a>S5.T4 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 (4th-Gen) =  | =Supported Datatypes | [原文](https://arxiv.org/html/2507.10789v2#S5.T4)  tr=2 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-418d21fe54ff"></a>GPU Name | H100 PCIe | GH100；Jarmusch 等；GH100 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 3 td 2 |
| <a id="v-aa453de7fbc4"></a>INT32 per SM | 64 | GH100；Jarmusch 等；GH100 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 5 td 2 |
| <a id="v-3b76f59c1550"></a>tensor cores | 4th gen | GH100；Jarmusch 等；GH100 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 7 td 2 |
| <a id="v-53f44820ff97"></a>Transformer Engine | 1st gen | GH100；Jarmusch 等；GH100 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 8 td 2 |
| <a id="v-d4912a0e8bd9"></a>Supported Datatypes | FP8, INT8, FP16, BF16, TF32, FP64 | GH100 (4th-Gen)；Jarmusch 等；GH100 (4th-Gen) | [原文](https://arxiv.org/html/2507.10789v2#S5.T4)  tr 2 td 3 |



<a id="identity"></a>

### 芯片与实例身份



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-04fabe6a3e47"></a>S3.T1 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 =  | =Architecture | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr=2 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-a3d5726d50a4"></a>Architecture | Hopper | GH100；Jarmusch 等；GH100 | [原文](https://arxiv.org/html/2507.10789v2#S3.T1)  tr 2 td 2 |



<a id="memory"></a>

### 显存与带宽



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-efbbbc232478"></a>S3.T2 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Memory Unit L0 i-cache Register File Size (KB/SM) = ；GH100 separate partition 256 =  | Memory Unit L0 i-cache Register File Size (KB/SM)=Global Memory (GB) | [原文](https://arxiv.org/html/2507.10789v2#S3.T2)  tr=7 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-663c7cb90b54"></a>Global Memory (GB) | 80 (HBM2e) GB | GH100；Jarmusch 等；GH100 | [原文](https://arxiv.org/html/2507.10789v2#S3.T2)  tr 7 td 2 |



<a id="on-chip-memory"></a>

### 片上存储



**Aaron Jarmusch 等论文的固定行**

[原文](https://arxiv.org/html/2507.10789v2#S3.T2)

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-511f15aae93a"></a>S3.T2 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Memory Unit L0 i-cache Register File Size (KB/SM) = ；GH100 separate partition 256 =  | Memory Unit L0 i-cache Register File Size (KB/SM)=L1 cache Size (KB/SM) | tr=4 |
| <a id="aaron-jarmus-f04d9a035331"></a>S3.T2 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Memory Unit L0 i-cache Register File Size (KB/SM) = ；GH100 separate partition 256 =  | Memory Unit L0 i-cache Register File Size (KB/SM)=Shared Memory Size (KB/SM) | tr=5 |
| <a id="aaron-jarmus-fdc84e8e155c"></a>S3.T2 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | Memory Unit L0 i-cache Register File Size (KB/SM) = ；GH100 separate partition 256 =  | Memory Unit L0 i-cache Register File Size (KB/SM)=L2 Cache (Size MB/SM) | tr=6 |



**论文作者卡档或支持表**

适用范围：GH100；Jarmusch 等；GH100 · [原文](https://arxiv.org/html/2507.10789v2#S3.T2)

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-e9911d3284f2"></a>L0 i-cache | separate partition | tr 2 td 2 |
| <a id="v-2cdb6e9121ed"></a>Register File Size (KB/SM) | 256 KB/SM | tr 3 td 2 |
| <a id="v-b2dfdc6e92fc"></a>L1 cache Size (KB/SM) | 256 (unified) KB/SM | tr 4 td 2 |
| <a id="v-9b711de2d84f"></a>Shared Memory Size (KB/SM) | 228 (unified) KB/SM | tr 5 td 2 |
| <a id="v-d2be960231d8"></a>L2 Cache (Size MB/SM) | 50 (2 partitions) MB/SM | tr 6 td 2 |



<a id="tensor-core"></a>

### 矩阵计算与乘加



**Aaron Jarmusch 等论文的固定行**

| 版本与原卡 | 字段与结果 | 原操作数及条件 | 署名来源，CC BY 4.0 |
| --- | --- | --- | --- |
| <a id="aaron-jarmus-af806eee19bd"></a>S5.T4 · 2507.10789v2 · RTX GeForce 5080 / H100 PCIe (per row) | GH100 (4th-Gen) =  | =MMA Instructions | [原文](https://arxiv.org/html/2507.10789v2#S5.T4)  tr=3 |



**论文作者卡档或支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-eb5c57a356a6"></a>MMA Instructions | mma, wmma, wgmma | GH100 (4th-Gen)；Jarmusch 等；GH100 (4th-Gen) | [原文](https://arxiv.org/html/2507.10789v2#S5.T4)  tr 3 td 3 |
