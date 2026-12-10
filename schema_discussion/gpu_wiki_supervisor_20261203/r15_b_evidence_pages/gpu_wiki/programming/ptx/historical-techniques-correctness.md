# 边界与输出验证 · 按原工作负载查旧卡经验

旧稿是原作者的历史观察。按下面每条的卡、前端、形状和实现条件选用；改目标后须重做相同的输出或计时检验。仅供有权访问固定历史树的读者，原图、原稿与私有材料留原处。

<a id="h719"></a>

### epilogue-fusion · nvidia/blackwell/any/any

融合让后续操作在 accumulator drain 时消费结果，节省中间 global round trip；分片完成、跨设备同步和新增寄存器需分别核。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/epilogue-fusion.md，51-129 行`, `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/epilogue-fusion.md，7-50 行`。

<a id="h758"></a>

### software-exp · nvidia/blackwell/any/any

software exp 通过 range reduction 后用 FMA 多项式近似并重建指数；需与 exp2 参考核误差。SFU 需求、数据类型及负载决定原 B200/B300 可比性。

原作者位置 `ebce3d75/gpu-wiki/docs/nvidia/blackwell/kernel-opt/techniques/software-exp.md，142-183 行`。

[返回边界与输出验证 专题](historical-techniques.md#correctness) · [GPU Wiki 目录](../../README.md)
