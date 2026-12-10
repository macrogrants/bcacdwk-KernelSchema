# PPU001 · 访存工况

按数据源、目的层、工作集和并行度找工况。比较带宽时对齐逻辑载荷口径，比较指针链时对齐实际依赖访问数。 [Wiki 入口](../../../README.md)


<a id="access-patterns"></a>

### access patterns



**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-759a218082c0"></a>stride sweep | 1…32 FP32 elements | ppu001, ppu0015 · 项目说明：同 warp 不同地址命中同 bank 的 stride 实验；计有效 GB/s 与相对效率，未见实值。 · 测试配置 | [README.md L7](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/smem_bank_conflict/README.md#L7) |
| <a id="v-04bcdbeeb9f1"></a>allocation/copy strategies | 256KB–4MB working set | ppu001, ppu0015 · managed、zero-copy、pinned async、pageable sync；测例目的与范围，未发布数表。 · 测试配置 | [README.md L12](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/mem_strategy_bench/README.md#L12) |
| <a id="v-d2de10952226"></a>coalesced/strided device clocks | cycle counter cycles | ppu001, ppu0015 · 两种编译路径共享访问模式，不据此编造延迟。 · 测试配置 | [README.md L5](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/0_Introduction/clock/README.md#L5) |



**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-2489b325716d"></a>stride sweep | 1…32 FP32 elements | ppu001, ppu0015（库或项目条件）；项目说明：同 warp 不同地址命中同 bank 的 stride 实验；计有效 GB/s 与相对效率，未见实值。 | [README.md L7](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/smem_bank_conflict/README.md#L7) |
| <a id="v-b54b5e16f1fa"></a>allocation/copy strategies | 256KB–4MB working set | ppu001, ppu0015（库或项目条件）；managed、zero-copy、pinned async、pageable sync；测例目的与范围，未发布数表。 | [README.md L12](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/mem_strategy_bench/README.md#L12) |
| <a id="v-172a6cf987a2"></a>coalesced/strided device clocks | cycle counter cycles | ppu001, ppu0015（库或项目条件）；两种编译路径共享访问模式，不据此编造延迟。 | [README.md L5](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/0_Introduction/clock/README.md#L5) |



<a id="aiu-transfer"></a>

### aiu transfer



**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-906d6647af5f"></a>GMEM→SMEM→GMEM comparison | 2–32 KB | ppu001 · bf16、五种张量，逐线程 4-byte cp.async 对比按 warp 的 AIU bulk，README 指 ppu0015 不支持相关指令。 · 测试配置 | [README.md L5](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/aiu_throughput/README.md#L5) |



**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-395bea62fc0c"></a>GMEM→SMEM→GMEM comparison | 2–32 KB | ppu001（库或项目条件）；bf16、五种张量，逐线程 4-byte cp.async 对比按 warp 的 AIU bulk，README 指 ppu0015 不支持相关指令。 | [README.md L5](https://github.com/t-head/hggc-samples/blob/ff1a055950ba70c308bf27357acf9bd4f7b61719/Samples/5_Performance/aiu_throughput/README.md#L5) |
