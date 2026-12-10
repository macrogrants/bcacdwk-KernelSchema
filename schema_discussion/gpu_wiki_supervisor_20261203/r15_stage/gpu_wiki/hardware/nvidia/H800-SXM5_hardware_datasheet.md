# H800-SXM5 硬件与适用口径

H800 SXM5 项目的工作负载估算依赖它的实际时钟与运行形状。频率改变时应重算依赖该时钟的上界。 [Wiki 入口](../../README.md)


<a id="execution-limits"></a>

### 执行资源与启动上限



**固定软件选型或实现条件**

适用范围：H800 SXM5（库或项目条件）；作者 MLA roofline 分析；频率依具体运行，计算原段；不跨作额定或发布规格。 · 证据：[20250422-new-kernel-deep-dive.md L13](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/docs/20250422-new-kernel-deep-dive.md#L13)

| 参数或技术问题 | 值与原单位 |
| --- | --- |
| <a id="v-25914dfb593b"></a>author nominal compute basis | 990 TFlops |
| <a id="v-9b412c010ae7"></a>reported throttled clock | ~1600 MHz |
| <a id="v-dd50077d65e7"></a>practical peak under throttling | ~865 TFlops |



<a id="memory"></a>

### 显存与带宽



**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-69ff4528c266"></a>author nominal HBM efficiency basis | 3.35 TB/s | H800 SXM5（库或项目条件）；作者 MLA roofline 分析；频率依具体运行，计算原段；不跨作额定或发布规格。 | [20250422-new-kernel-deep-dive.md L13](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/docs/20250422-new-kernel-deep-dive.md#L13) |
