# CuTe DSL 的视图、stage 与分发

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="layout"></a>

## Python view 如何约束底层数据

按 Python 函数的实际 Tensor/layout、dtype、stride 和 A/B/C 角色核物理偏移。SM120 的多 tile 旧例中，recast 视图必须跟随动态循环当前 buffer。首 tile 成功仍要测后续 tile 和输出 state。

<a id="stages"></a>

## Python pipeline 的 full 与 empty 如何推进

原 4.4.2 的 PipelineTmaAsync 里，producer_acquire 的 elect 和到达、TMA 完成记入 full barrier、消费者释放分别驱动不同计数。增加额外 warp 到达会改变 phase；据实际 pipeline 类和生产/消费组核参与者。

<a id="dispatch"></a>

## 怎样知道 Python 前端产生了 kernel

沿实际 import 和 wrapper 找所选 kernel，再核导入的发行 overlay、目标、编译日志和生成物。固定 FlashInfer 的 CuTe DSL 专用 103 runner 为 None，独立厂商示例的 103a 编译产物另有自己的发布版本和输入。

编辑原证索引。[r11_a_history.tsv](../../../r11_a_history.tsv) · [r08_a_dsl.tsv](../../../r08_a_dsl.tsv)
