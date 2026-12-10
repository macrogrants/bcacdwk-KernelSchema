# L20 硬件与适用口径

这里的 L20 来自具名工作负载预算。用于移植前应核原精度、运算和代码所用分母。 [Wiki 入口](../../README.md)


<a id="tensor-core"></a>

### 矩阵计算与乘加



**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-51a82d43dee5"></a>FP16 Tensor Core theoretical | 119.5 TFLOPS | L20（库或项目条件）；源作者对 HGEMM 的理论分母；与任务别名 L20D 区分。 | [README.md L194](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/README.md#L194) |
