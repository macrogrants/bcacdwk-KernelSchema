# E70006　向量数值变换和缩放

fma_packed_f32x2 作用于两条 FP32 lane，各自做融合乘加；recast 成 packed word 只改解释。exp2(x) 求 2^x，softmax 若用自然分数 s，需计算 exp2((s−m)*log2(e))。将尺度提前或在 BF16 舍入前后移动会改变结果。

适用条件为 CuTe DSL，按调用者元素类型、近似模式与有效 lane。

<a id="contract"></a>

## 输入和验证

以两分数 (0,ln2)、V=(3,9) 作参考，用自然 exp 得权重 1/3、2/3，输出 7。换底时连同 scale 与 LSE 输出的底数一起核；单查输出范围或总和为 1 识别不了漏乘 log2(e) 的错误。

<a id="lane-pairs"></a>

## 数值打包的独立判例

令 x=(1.5,−2)、y=(2,4)、z=(1,10)。逐 lane 的 FMA(x,y,z) 为 (4,2)；水平归约 x·y 则是 −5。把两组数各换到另一 lane 时两项输出随之交换，归约标量保持。单个 64 位 pair 的两个 F32 槽需检查各自输出，显式 recast 不会自动执行转换或横向加法。

## 相关条目

[half、BF16 与窄格式的转换边界](../cuda-cpp/E50021-half-conversion-and-rounding.md) · [DSL 的 RMSNorm、softmax、交叉熵和 top-k](E70010-normalization-and-reduction-operators.md)
