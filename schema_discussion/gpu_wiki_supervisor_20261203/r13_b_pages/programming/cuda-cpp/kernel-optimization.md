# 按待解释的现象选择一个改动

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="reuse"></a>

## 复用与算术强度由哪些字节决定

先算该 tile 的有效输入/输出和中间量，再和同工况 DRAM 字节对照。fusion 或 recompute 可能省掉写回、增加算术或寄存器压力。原窗口缺流量时只列可检验的假设。

<a id="precision"></a>

## 改变指令精度后怎样验算

分别固定 A/B/scale 编码、累加和输出转换。packed SIMD 须对每个 lane 的值与 NaN/舍入条件校验；把普通或整数 MMA 的支持搬到另一矩阵形状前先查实参。

<a id="memory"></a>

## 为什么向量宽度和命中率都不足以定结论

核每 lane 地址、跨行对齐、有效掩码、cache selector 与工作集。shared bank conflict 要在实际访存宽度和 bank 映射上解释；缓存比率使用同一请求子集的分母。

<a id="pipeline"></a>

## 增加 stage 或并发度该检查哪项

明确生产者提交、消费者等待与每 stage 在途数据。MLP、软件 pipeline 和 warp specialization 采用不同并行度；比较前固定问题规模、可占用 CTA、同步频率及计时窗。

<a id="parallelism"></a>

## 怎么区分尾波、负载不均和指令依赖

把 tile 数、grid、实际驻留与每组有效任务配起来。小网格可能设计来测部分 SM。分支发散、ILP、持久队列和波次量化需分别用相应实测验证。

<a id="diagnostic-selection"></a>

## 原子库的映射能回答哪个问题

方法映射将症状连到候选技术、探针和待验证的量。例如研究 L1 carveout 时要显式设档并扫工作集，按每档实际有效容量解释。映射、代码中的回退周期和真实运行返回各自注明。

编辑原证索引。[r11_a_ath.tsv](../../../r11_a_ath.tsv) · [r05_b_cell_context.tsv](../../../r05_b_cell_context.tsv)
