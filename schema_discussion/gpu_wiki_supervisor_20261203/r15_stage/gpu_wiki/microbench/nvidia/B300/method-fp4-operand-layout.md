# fp4 operand layout 的探针判断

以下各项按具名操作、来源修订和出现该结果的工况列出。 [返回主题](instructions.md#fp4-operand-layout) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-481d914f65bd"></a>A/B 均以 FP4 的 K-major、8×32 元素 INTER 核心打包；字节与半字节由元素偏移除二/取低位得到，16384 输出全对 | 方法类别见本行报告方法/试验名；纯CUDA重实现+cute对拍+端到端MMA | `get f:fp4_operand_layout/M901` |
| <a id="v-d87825c3292e"></a>早期 SW128 必需的判断被复核纠正；误用 BF16 的 8×8 粒度才引起 K 配对别名 | 负对照；端到端 MMA 反证 | `get f:fp4_operand_layout/M906` |
| <a id="v-d9c280d9de6c"></a>FP4 INTER 的描述符地址按 16B 编码，字节跨度 LBO=(MN/8)×128、SBO=128，layout=0 | 方法类别见本行报告方法/试验名；端到端 MMA | `get f:fp4_operand_layout/M902` |
| <a id="v-66100be02241"></a>相同 16B chunk 随元素位宽对应不同 K 跨度，FP4 需其自身布局原子 | 负对照；转录诊断 + 端到端反证 | `get f:fp4_operand_layout/M903` |
| <a id="v-09a440accbc4"></a>NVFP4 block16 的 scale 依 MN%32、MN/32、K 块分别定 datapath、列、字节；四个分区复制时 16384 全对，只写一个分区仅 25% | 方法类别见本行报告方法/试验名；端到端 MMA + 负对照 · [4 warp] | `get f:fp4_operand_layout/M904` |
| <a id="v-634bfdf0aa68"></a>M128N128 的 NVF4/MXF4 编码各为 0x08200480/0x08a00480，差异在 bit23；两个 SF ID 来自 TMEM 地址高位 | 与规格/库对照；vendor lib一次性对拍 + 端到端 MMA · [M128N128] | `get f:fp4_operand_layout/M907` |
| <a id="v-1c1951fc6a54"></a>BF16 B 的 MN-major SW128 在 N64–512、K16–128 所试组合中，SBO=N，N&gt;64 时 LBO=0x40 否则 0，layout=2 | 与规格/库对照；vendor lib make_umma_desc&lt;MN&gt; 跨配置对拍 | `get f:fp4_operand_layout/M908` |
| <a id="v-7018b5cc79f3"></a>端到端示例的原生 NVFP4 路线用 K64 INTER、四 warp 复制 scale、idesc 0x08200480，再发 group1 block16 MMA | 方法类别见本行报告方法/试验名；端到端 MMA · [K=64, 4 warp] | `get f:fp4_operand_layout/M905` |
