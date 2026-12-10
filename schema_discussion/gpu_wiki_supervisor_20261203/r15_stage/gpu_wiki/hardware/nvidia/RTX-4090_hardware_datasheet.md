# RTX-4090 硬件与适用口径

按原案例的精度与矩阵路径读 RTX 4090 的估算分母。 [Wiki 入口](../../README.md)


<a id="tensor-core"></a>

### 矩阵计算与乘加



**固定软件选型或实现条件**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-00535a55863f"></a>FP16 Tensor Core theoretical | 330 TFLOPS | RTX 4090（库或项目条件）；源作者的性能分母；无额定模式与官方前提。 | [README.md L226](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/README.md#L226) |
