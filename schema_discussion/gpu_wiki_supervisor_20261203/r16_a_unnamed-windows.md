# 原机型号未披露时如何比较 LeetCUDA 的算子计时

按算子、形状与输出合同查同一段日志。表内每格均为作者报告的单次调用平均 ms，固定提交的脚本用热身后的同步时间窗求平均；每组给出脚本入口和原始行段。各文档没有为这些输出具名 GPU，所以这些数值只作同一窗口的实现对照。完整误差核验以实际输入、参考和容差为准。

[具名卡的 attention 实测](attention-measurement-windows.md#laptop-stages) · [算子优化](kernel-optimization.md) · [LeetCUDA GPL 3](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/LICENSE#L1-L5) · [Wiki 入口](../../README.md)

<a id="timings-dot-product"></a>

## dot-product

输出与累加类型会改变精度。将 f16 输入、f32 累加的实现与相同输出约定配对。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.py#L31-L42) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L27-L122)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32f32 | <a id="leet-dot-product-27"></a>0.01124835 | <a id="leet-dot-product-38"></a>0.01630998 | <a id="leet-dot-product-49"></a>0.02791572 |
| out_f32x4f32 | <a id="leet-dot-product-28"></a>0.01134133 | <a id="leet-dot-product-39"></a>0.01116729 | <a id="leet-dot-product-50"></a>0.01236105 |
| out_f32f32_th | <a id="leet-dot-product-29"></a>0.01127815 | <a id="leet-dot-product-40"></a>0.01143432 | <a id="leet-dot-product-51"></a>0.01418424 |
| out_f16f32 | <a id="leet-dot-product-31"></a>0.01110196 | <a id="leet-dot-product-42"></a>0.01554394 | <a id="leet-dot-product-53"></a>0.02777576 |
| out_f16x2f32 | <a id="leet-dot-product-32"></a>0.01122665 | <a id="leet-dot-product-43"></a>0.01099968 | <a id="leet-dot-product-54"></a>0.01556611 |
| out_f16x8packf32 | <a id="leet-dot-product-33"></a>0.01099825 | <a id="leet-dot-product-44"></a>0.01112890 | <a id="leet-dot-product-55"></a>0.01114249 |
| out_f16f16_th | <a id="leet-dot-product-34"></a>0.01118803 | <a id="leet-dot-product-45"></a>0.01136470 | <a id="leet-dot-product-56"></a>0.01161337 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32f32 | <a id="leet-dot-product-60"></a>0.01551032 | <a id="leet-dot-product-71"></a>0.02766943 | <a id="leet-dot-product-82"></a>0.05231595 |
| out_f32x4f32 | <a id="leet-dot-product-61"></a>0.01115298 | <a id="leet-dot-product-72"></a>0.01223850 | <a id="leet-dot-product-83"></a>0.02043509 |
| out_f32f32_th | <a id="leet-dot-product-62"></a>0.01146293 | <a id="leet-dot-product-73"></a>0.01404524 | <a id="leet-dot-product-84"></a>0.02305937 |
| out_f16f32 | <a id="leet-dot-product-64"></a>0.01545978 | <a id="leet-dot-product-75"></a>0.02764416 | <a id="leet-dot-product-86"></a>0.05218816 |
| out_f16x2f32 | <a id="leet-dot-product-65"></a>0.01100898 | <a id="leet-dot-product-76"></a>0.01547956 | <a id="leet-dot-product-87"></a>0.02775407 |
| out_f16x8packf32 | <a id="leet-dot-product-66"></a>0.01111746 | <a id="leet-dot-product-77"></a>0.01113629 | <a id="leet-dot-product-88"></a>0.01228762 |
| out_f16f16_th | <a id="leet-dot-product-67"></a>0.01136041 | <a id="leet-dot-product-78"></a>0.01157045 | <a id="leet-dot-product-89"></a>0.01509762 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32f32 | <a id="leet-dot-product-93"></a>0.02767515 | <a id="leet-dot-product-104"></a>0.05231857 | <a id="leet-dot-product-115"></a>0.17362595 |
| out_f32x4f32 | <a id="leet-dot-product-94"></a>0.01203156 | <a id="leet-dot-product-105"></a>0.02044320 | <a id="leet-dot-product-116"></a>0.18044138 |
| out_f32f32_th | <a id="leet-dot-product-95"></a>0.01396847 | <a id="leet-dot-product-106"></a>0.02305865 | <a id="leet-dot-product-117"></a>0.18282819 |
| out_f16f32 | <a id="leet-dot-product-97"></a>0.02766609 | <a id="leet-dot-product-108"></a>0.05214262 | <a id="leet-dot-product-119"></a>0.10100150 |
| out_f16x2f32 | <a id="leet-dot-product-98"></a>0.01547670 | <a id="leet-dot-product-109"></a>0.02766657 | <a id="leet-dot-product-120"></a>0.05214143 |
| out_f16x8packf32 | <a id="leet-dot-product-99"></a>0.01112270 | <a id="leet-dot-product-110"></a>0.01228309 | <a id="leet-dot-product-121"></a>0.02043009 |
| out_f16f16_th | <a id="leet-dot-product-100"></a>0.01154137 | <a id="leet-dot-product-111"></a>0.01508307 | <a id="leet-dot-product-122"></a>0.02451396 |

</details>

<a id="timings-elementwise"></a>

## elementwise

同形状可分别比较 f32 与 f32x4、f16 与 f16x2/x8，各自对照相同精度的 torch。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.py#L34-L58) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L29-L133)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-elementwise-29"></a>0.00598025 | <a id="leet-elementwise-41"></a>0.00742459 | <a id="leet-elementwise-53"></a>0.01322269 |
| out_f32x4 | <a id="leet-elementwise-30"></a>0.00410318 | <a id="leet-elementwise-42"></a>0.00618076 | <a id="leet-elementwise-54"></a>0.01232338 |
| out_f32_th | <a id="leet-elementwise-31"></a>0.00588393 | <a id="leet-elementwise-43"></a>0.00621343 | <a id="leet-elementwise-55"></a>0.01074243 |
| out_f16 | <a id="leet-elementwise-33"></a>0.00548601 | <a id="leet-elementwise-45"></a>0.00691319 | <a id="leet-elementwise-57"></a>0.01203275 |
| out_f16x2 | <a id="leet-elementwise-34"></a>0.00389791 | <a id="leet-elementwise-46"></a>0.00612307 | <a id="leet-elementwise-58"></a>0.01031137 |
| out_f16x8 | <a id="leet-elementwise-35"></a>0.00386930 | <a id="leet-elementwise-47"></a>0.00572920 | <a id="leet-elementwise-59"></a>0.01143646 |
| out_f16x8pack | <a id="leet-elementwise-36"></a>0.00386310 | <a id="leet-elementwise-48"></a>0.00393581 | <a id="leet-elementwise-60"></a>0.00615382 |
| out_f16_th | <a id="leet-elementwise-37"></a>0.00583792 | <a id="leet-elementwise-49"></a>0.00588250 | <a id="leet-elementwise-61"></a>0.00615549 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-elementwise-65"></a>0.01031971 | <a id="leet-elementwise-77"></a>0.01319146 | <a id="leet-elementwise-89"></a>0.05168271 |
| out_f32x4 | <a id="leet-elementwise-66"></a>0.00623751 | <a id="leet-elementwise-78"></a>0.01057196 | <a id="leet-elementwise-90"></a>0.05156827 |
| out_f32_th | <a id="leet-elementwise-67"></a>0.00620961 | <a id="leet-elementwise-79"></a>0.01073718 | <a id="leet-elementwise-91"></a>0.05278206 |
| out_f16 | <a id="leet-elementwise-69"></a>0.00949526 | <a id="leet-elementwise-81"></a>0.01202869 | <a id="leet-elementwise-93"></a>0.02227950 |
| out_f16x2 | <a id="leet-elementwise-70"></a>0.00459051 | <a id="leet-elementwise-82"></a>0.01047349 | <a id="leet-elementwise-94"></a>0.01890278 |
| out_f16x8 | <a id="leet-elementwise-71"></a>0.00563455 | <a id="leet-elementwise-83"></a>0.00978184 | <a id="leet-elementwise-95"></a>0.02116466 |
| out_f16x8pack | <a id="leet-elementwise-72"></a>0.00408101 | <a id="leet-elementwise-84"></a>0.00608325 | <a id="leet-elementwise-96"></a>0.01065993 |
| out_f16_th | <a id="leet-elementwise-73"></a>0.00587082 | <a id="leet-elementwise-85"></a>0.00611973 | <a id="leet-elementwise-97"></a>0.01049185 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-elementwise-101"></a>0.01889443 | <a id="leet-elementwise-113"></a>0.03161430 | <a id="leet-elementwise-125"></a>0.28303432 |
| out_f32x4 | <a id="leet-elementwise-102"></a>0.01069832 | <a id="leet-elementwise-114"></a>0.02430797 | <a id="leet-elementwise-126"></a>0.28802609 |
| out_f32_th | <a id="leet-elementwise-103"></a>0.01063895 | <a id="leet-elementwise-115"></a>0.02425861 | <a id="leet-elementwise-127"></a>0.29519820 |
| out_f16 | <a id="leet-elementwise-105"></a>0.01725316 | <a id="leet-elementwise-117"></a>0.02227569 | <a id="leet-elementwise-129"></a>0.07408071 |
| out_f16x2 | <a id="leet-elementwise-106"></a>0.00749230 | <a id="leet-elementwise-118"></a>0.01926184 | <a id="leet-elementwise-130"></a>0.05362153 |
| out_f16x8 | <a id="leet-elementwise-107"></a>0.00951600 | <a id="leet-elementwise-119"></a>0.01773334 | <a id="leet-elementwise-131"></a>0.05406880 |
| out_f16x8pack | <a id="leet-elementwise-108"></a>0.00611234 | <a id="leet-elementwise-120"></a>0.01068354 | <a id="leet-elementwise-132"></a>0.05133891 |
| out_f16_th | <a id="leet-elementwise-109"></a>0.00612116 | <a id="leet-elementwise-121"></a>0.01049089 | <a id="leet-elementwise-133"></a>0.05031800 |

</details>

<a id="timings-elu"></a>

## elu

逐形状对照相同精度的标量、向量及 torch 实现。输出只显示少数元素，先复核完整结果与精度，再比较打包宽度。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.py#L32-L47) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L29-L133)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-elu-29"></a>0.00429201 | <a id="leet-elu-41"></a>0.00586891 | <a id="leet-elu-53"></a>0.00999045 |
| out_f32x4 | <a id="leet-elu-30"></a>0.00371671 | <a id="leet-elu-42"></a>0.00565982 | <a id="leet-elu-54"></a>0.00968099 |
| out_f32_th | <a id="leet-elu-31"></a>0.01802135 | <a id="leet-elu-43"></a>0.02765131 | <a id="leet-elu-55"></a>0.04965019 |
| out_f16 | <a id="leet-elu-33"></a>0.00445604 | <a id="leet-elu-45"></a>0.00610733 | <a id="leet-elu-57"></a>0.01032424 |
| out_f16x2 | <a id="leet-elu-34"></a>0.00298023 | <a id="leet-elu-46"></a>0.00525951 | <a id="leet-elu-58"></a>0.00987983 |
| out_f16x8 | <a id="leet-elu-35"></a>0.00276542 | <a id="leet-elu-47"></a>0.00424457 | <a id="leet-elu-59"></a>0.00668359 |
| out_f16x8pack | <a id="leet-elu-36"></a>0.00266290 | <a id="leet-elu-48"></a>0.00393462 | <a id="leet-elu-60"></a>0.00599647 |
| out_f16_th | <a id="leet-elu-37"></a>0.01671553 | <a id="leet-elu-49"></a>0.01878762 | <a id="leet-elu-61"></a>0.03015637 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-elu-65"></a>0.00696707 | <a id="leet-elu-77"></a>0.00998878 | <a id="leet-elu-89"></a>0.01824403 |
| out_f32x4 | <a id="leet-elu-66"></a>0.00568914 | <a id="leet-elu-78"></a>0.00961614 | <a id="leet-elu-90"></a>0.01857781 |
| out_f32_th | <a id="leet-elu-67"></a>0.02774405 | <a id="leet-elu-79"></a>0.05018497 | <a id="leet-elu-91"></a>0.23533177 |
| out_f16 | <a id="leet-elu-69"></a>0.00749683 | <a id="leet-elu-81"></a>0.01032591 | <a id="leet-elu-93"></a>0.01726103 |
| out_f16x2 | <a id="leet-elu-70"></a>0.00430250 | <a id="leet-elu-82"></a>0.00894380 | <a id="leet-elu-94"></a>0.01664019 |
| out_f16x8 | <a id="leet-elu-71"></a>0.00412726 | <a id="leet-elu-83"></a>0.00641274 | <a id="leet-elu-95"></a>0.01005602 |
| out_f16x8pack | <a id="leet-elu-72"></a>0.00405145 | <a id="leet-elu-84"></a>0.00598955 | <a id="leet-elu-96"></a>0.00917339 |
| out_f16_th | <a id="leet-elu-73"></a>0.01877379 | <a id="leet-elu-85"></a>0.03003049 | <a id="leet-elu-97"></a>0.05084753 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-elu-101"></a>0.01146603 | <a id="leet-elu-113"></a>0.01823831 | <a id="leet-elu-125"></a>0.14590597 |
| out_f32x4 | <a id="leet-elu-102"></a>0.00886965 | <a id="leet-elu-114"></a>0.01836205 | <a id="leet-elu-126"></a>0.14612436 |
| out_f32_th | <a id="leet-elu-103"></a>0.08757877 | <a id="leet-elu-115"></a>0.23539877 | <a id="leet-elu-127"></a>0.76177263 |
| out_f16 | <a id="leet-elu-105"></a>0.01243806 | <a id="leet-elu-117"></a>0.01728797 | <a id="leet-elu-129"></a>0.03287864 |
| out_f16x2 | <a id="leet-elu-106"></a>0.00632644 | <a id="leet-elu-118"></a>0.01487613 | <a id="leet-elu-130"></a>0.03170896 |
| out_f16x8 | <a id="leet-elu-107"></a>0.00585818 | <a id="leet-elu-119"></a>0.00981522 | <a id="leet-elu-131"></a>0.01807237 |
| out_f16x8pack | <a id="leet-elu-108"></a>0.00601745 | <a id="leet-elu-120"></a>0.00917029 | <a id="leet-elu-132"></a>0.01692462 |
| out_f16_th | <a id="leet-elu-109"></a>0.03008652 | <a id="leet-elu-121"></a>0.05086207 | <a id="leet-elu-133"></a>0.26625180 |

</details>

<a id="timings-embedding"></a>

## embedding

同时固定词表、序列长度与 embedding 宽度。索引访存与输出写回都进入该窗口。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.py#L35-L58) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L29-L121)

<details>
<summary>MaxV=1024, SeqLen=2048, EmbSize=512；MaxV=1024, SeqLen=2048, EmbSize=1024；MaxV=1024, SeqLen=4096, EmbSize=512</summary>

| 实现（ms） | MaxV=1024, SeqLen=2048, EmbSize=512 | MaxV=1024, SeqLen=2048, EmbSize=1024 | MaxV=1024, SeqLen=4096, EmbSize=512 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-embedding-29"></a>0.005317 | <a id="leet-embedding-41"></a>0.011468 | <a id="leet-embedding-53"></a>0.008464 |
| out_f32x4 | <a id="leet-embedding-30"></a>0.004125 | <a id="leet-embedding-42"></a>0.005364 | <a id="leet-embedding-54"></a>0.005400 |
| out_f32x4_pack | <a id="leet-embedding-31"></a>0.004017 | <a id="leet-embedding-43"></a>0.005448 | <a id="leet-embedding-55"></a>0.005484 |
| out_f32_th | <a id="leet-embedding-32"></a>0.012147 | <a id="leet-embedding-44"></a>0.037062 | <a id="leet-embedding-56"></a>0.016463 |
| out_f16 | <a id="leet-embedding-34"></a>0.005090 | <a id="leet-embedding-46"></a>0.011039 | <a id="leet-embedding-58"></a>0.008070 |
| out_f16x8 | <a id="leet-embedding-35"></a>0.004089 | <a id="leet-embedding-47"></a>0.004971 | <a id="leet-embedding-59"></a>0.005186 |
| out_f16x8_pack | <a id="leet-embedding-36"></a>0.004041 | <a id="leet-embedding-48"></a>0.004065 | <a id="leet-embedding-60"></a>0.004339 |
| out_f16_th | <a id="leet-embedding-37"></a>0.011230 | <a id="leet-embedding-49"></a>0.016463 | <a id="leet-embedding-61"></a>0.016415 |

</details>

<details>
<summary>MaxV=1024, SeqLen=4096, EmbSize=1024；MaxV=4096, SeqLen=2048, EmbSize=512；MaxV=4096, SeqLen=2048, EmbSize=1024</summary>

| 实现（ms） | MaxV=1024, SeqLen=4096, EmbSize=1024 | MaxV=4096, SeqLen=2048, EmbSize=512 | MaxV=4096, SeqLen=2048, EmbSize=1024 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-embedding-65"></a>0.021017 | <a id="leet-embedding-77"></a>0.005329 | <a id="leet-embedding-89"></a>0.011575 |
| out_f32x4 | <a id="leet-embedding-66"></a>0.008297 | <a id="leet-embedding-78"></a>0.004041 | <a id="leet-embedding-90"></a>0.005329 |
| out_f32x4_pack | <a id="leet-embedding-67"></a>0.008714 | <a id="leet-embedding-79"></a>0.004005 | <a id="leet-embedding-91"></a>0.005519 |
| out_f32_th | <a id="leet-embedding-68"></a>0.037730 | <a id="leet-embedding-80"></a>0.011110 | <a id="leet-embedding-92"></a>0.016499 |
| out_f16 | <a id="leet-embedding-70"></a>0.020158 | <a id="leet-embedding-82"></a>0.005066 | <a id="leet-embedding-94"></a>0.011182 |
| out_f16x8 | <a id="leet-embedding-71"></a>0.007451 | <a id="leet-embedding-83"></a>0.004041 | <a id="leet-embedding-95"></a>0.004947 |
| out_f16x8_pack | <a id="leet-embedding-72"></a>0.005496 | <a id="leet-embedding-84"></a>0.003982 | <a id="leet-embedding-96"></a>0.004029 |
| out_f16_th | <a id="leet-embedding-73"></a>0.030172 | <a id="leet-embedding-85"></a>0.011170 | <a id="leet-embedding-97"></a>0.016606 |

</details>

<details>
<summary>MaxV=4096, SeqLen=4096, EmbSize=512；MaxV=4096, SeqLen=4096, EmbSize=1024</summary>

| 实现（ms） | MaxV=4096, SeqLen=4096, EmbSize=512 | MaxV=4096, SeqLen=4096, EmbSize=1024 |
| --- | --- | --- |
| out_f32 | <a id="leet-embedding-101"></a>0.008452 | <a id="leet-embedding-113"></a>0.021005 |
| out_f32x4 | <a id="leet-embedding-102"></a>0.005424 | <a id="leet-embedding-114"></a>0.008404 |
| out_f32x4_pack | <a id="leet-embedding-103"></a>0.005460 | <a id="leet-embedding-115"></a>0.008738 |
| out_f32_th | <a id="leet-embedding-104"></a>0.016463 | <a id="leet-embedding-116"></a>0.056100 |
| out_f16 | <a id="leet-embedding-106"></a>0.008094 | <a id="leet-embedding-118"></a>0.020254 |
| out_f16x8 | <a id="leet-embedding-107"></a>0.005186 | <a id="leet-embedding-119"></a>0.007451 |
| out_f16x8_pack | <a id="leet-embedding-108"></a>0.004339 | <a id="leet-embedding-120"></a>0.005472 |
| out_f16_th | <a id="leet-embedding-109"></a>0.016451 | <a id="leet-embedding-121"></a>0.030160 |

</details>

<a id="timings-gelu"></a>

## gelu

此 README 先报告一次修改后出现数值差异的实验。相同 S、K 在后面的通用计时再次出现，按原段分别保留。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.py#L34-L58) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L29-L161)

<details>
<summary>S=2048, K=4096（首段调整精度）；S=1024, K=1024；S=1024, K=2048</summary>

| 实现（ms） | S=2048, K=4096（首段调整精度） | S=1024, K=1024 | S=1024, K=2048 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-gelu-29"></a>0.13425708 | <a id="leet-gelu-57"></a>0.01621890 | <a id="leet-gelu-69"></a>0.02223682 |
| out_f32x4 | <a id="leet-gelu-30"></a>0.14128804 | <a id="leet-gelu-58"></a>0.01278400 | <a id="leet-gelu-70"></a>0.02367806 |
| out_f32_th | <a id="leet-gelu-31"></a>0.08195782 | <a id="leet-gelu-59"></a>0.00897789 | <a id="leet-gelu-71"></a>0.00959325 |
| out_f16 | <a id="leet-gelu-33"></a>0.12120271 | <a id="leet-gelu-61"></a>0.00663781 | <a id="leet-gelu-73"></a>0.00834370 |
| out_f16x2 | <a id="leet-gelu-34"></a>0.12122369 | <a id="leet-gelu-62"></a>0.00366306 | <a id="leet-gelu-74"></a>0.00784707 |
| out_f16x8 | <a id="leet-gelu-35"></a>0.04196978 | <a id="leet-gelu-63"></a>0.00343323 | <a id="leet-gelu-75"></a>0.00499964 |
| out_f16x8pack | <a id="leet-gelu-36"></a>0.04215288 | <a id="leet-gelu-64"></a>0.00331473 | <a id="leet-gelu-76"></a>0.00461078 |
| out_f16_th | <a id="leet-gelu-37"></a>0.04287958 | <a id="leet-gelu-65"></a>0.00907278 | <a id="leet-gelu-77"></a>0.00895357 |

</details>

<details>
<summary>S=1024, K=4096；S=2048, K=1024；S=2048, K=2048</summary>

| 实现（ms） | S=1024, K=4096 | S=2048, K=1024 | S=2048, K=2048 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-gelu-81"></a>0.04273629 | <a id="leet-gelu-93"></a>0.03009892 | <a id="leet-gelu-105"></a>0.04273534 |
| out_f32x4 | <a id="leet-gelu-82"></a>0.05011940 | <a id="leet-gelu-94"></a>0.02289677 | <a id="leet-gelu-106"></a>0.04386163 |
| out_f32_th | <a id="leet-gelu-83"></a>0.00933146 | <a id="leet-gelu-95"></a>0.00921512 | <a id="leet-gelu-107"></a>0.00913596 |
| out_f16 | <a id="leet-gelu-85"></a>0.01495123 | <a id="leet-gelu-97"></a>0.01173806 | <a id="leet-gelu-109"></a>0.01495862 |
| out_f16x2 | <a id="leet-gelu-86"></a>0.01039743 | <a id="leet-gelu-98"></a>0.00565076 | <a id="leet-gelu-110"></a>0.01407337 |
| out_f16x8 | <a id="leet-gelu-87"></a>0.00936055 | <a id="leet-gelu-99"></a>0.00502610 | <a id="leet-gelu-111"></a>0.00796247 |
| out_f16x8pack | <a id="leet-gelu-88"></a>0.00845838 | <a id="leet-gelu-100"></a>0.00457048 | <a id="leet-gelu-112"></a>0.00734925 |
| out_f16_th | <a id="leet-gelu-89"></a>0.00918818 | <a id="leet-gelu-101"></a>0.00904894 | <a id="leet-gelu-113"></a>0.00917435 |

</details>

<details>
<summary>S=2048, K=4096；S=4096, K=1024；S=4096, K=2048</summary>

| 实现（ms） | S=2048, K=4096 | S=4096, K=1024 | S=4096, K=2048 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-gelu-117"></a>0.08363676 | <a id="leet-gelu-129"></a>0.05790567 | <a id="leet-gelu-141"></a>0.08363843 |
| out_f32x4 | <a id="leet-gelu-118"></a>0.09505510 | <a id="leet-gelu-130"></a>0.04317236 | <a id="leet-gelu-142"></a>0.08431888 |
| out_f32_th | <a id="leet-gelu-119"></a>0.04022837 | <a id="leet-gelu-131"></a>0.00910425 | <a id="leet-gelu-143"></a>0.03837347 |
| out_f16 | <a id="leet-gelu-121"></a>0.02813959 | <a id="leet-gelu-133"></a>0.02198315 | <a id="leet-gelu-145"></a>0.02813506 |
| out_f16x2 | <a id="leet-gelu-122"></a>0.01906514 | <a id="leet-gelu-134"></a>0.00964355 | <a id="leet-gelu-146"></a>0.02643061 |
| out_f16x8 | <a id="leet-gelu-123"></a>0.01664281 | <a id="leet-gelu-135"></a>0.00780869 | <a id="leet-gelu-147"></a>0.01383305 |
| out_f16x8pack | <a id="leet-gelu-124"></a>0.01474833 | <a id="leet-gelu-136"></a>0.00729132 | <a id="leet-gelu-148"></a>0.01273918 |
| out_f16_th | <a id="leet-gelu-125"></a>0.01357365 | <a id="leet-gelu-137"></a>0.00926042 | <a id="leet-gelu-149"></a>0.01357722 |

</details>

<details>
<summary>S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=4096 |
| --- | --- |
| out_f32 | <a id="leet-gelu-153"></a>0.19113564 |
| out_f32x4 | <a id="leet-gelu-154"></a>0.20371628 |
| out_f32_th | <a id="leet-gelu-155"></a>0.20496607 |
| out_f16 | <a id="leet-gelu-157"></a>0.05451322 |
| out_f16x2 | <a id="leet-gelu-158"></a>0.03633785 |
| out_f16x8 | <a id="leet-gelu-159"></a>0.03115463 |
| out_f16x8pack | <a id="leet-gelu-160"></a>0.02735877 |
| out_f16_th | <a id="leet-gelu-161"></a>0.03889561 |

</details>

<a id="timings-hardshrink"></a>

## hardshrink

逐形状对照相同精度的标量、向量及 torch 实现。输出只显示少数元素，先复核完整结果与精度，再比较打包宽度。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.py#L33-L48) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L29-L133)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-hardshrink-29"></a>0.00428367 | <a id="leet-hardshrink-41"></a>0.00588202 | <a id="leet-hardshrink-53"></a>0.01001120 |
| out_f32x4 | <a id="leet-hardshrink-30"></a>0.00370097 | <a id="leet-hardshrink-42"></a>0.00565958 | <a id="leet-hardshrink-54"></a>0.00953746 |
| out_f32_th | <a id="leet-hardshrink-31"></a>0.00739479 | <a id="leet-hardshrink-43"></a>0.01137996 | <a id="leet-hardshrink-55"></a>0.01943731 |
| out_f16 | <a id="leet-hardshrink-33"></a>0.00417209 | <a id="leet-hardshrink-45"></a>0.00589466 | <a id="leet-hardshrink-57"></a>0.01005745 |
| out_f16x2 | <a id="leet-hardshrink-34"></a>0.00280690 | <a id="leet-hardshrink-46"></a>0.00484967 | <a id="leet-hardshrink-58"></a>0.00977778 |
| out_f16x8 | <a id="leet-hardshrink-35"></a>0.00266337 | <a id="leet-hardshrink-47"></a>0.00404549 | <a id="leet-hardshrink-59"></a>0.00651360 |
| out_f16x8pack | <a id="leet-hardshrink-36"></a>0.00255847 | <a id="leet-hardshrink-48"></a>0.00391698 | <a id="leet-hardshrink-60"></a>0.00592923 |
| out_f16_th | <a id="leet-hardshrink-37"></a>0.00636697 | <a id="leet-hardshrink-49"></a>0.00740528 | <a id="leet-hardshrink-61"></a>0.01157641 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-hardshrink-65"></a>0.00693989 | <a id="leet-hardshrink-77"></a>0.01001549 | <a id="leet-hardshrink-89"></a>0.01828051 |
| out_f32x4 | <a id="leet-hardshrink-66"></a>0.00567746 | <a id="leet-hardshrink-78"></a>0.00960755 | <a id="leet-hardshrink-90"></a>0.01861715 |
| out_f32_th | <a id="leet-hardshrink-67"></a>0.01138806 | <a id="leet-hardshrink-79"></a>0.01942730 | <a id="leet-hardshrink-91"></a>0.09329295 |
| out_f16 | <a id="leet-hardshrink-69"></a>0.00694394 | <a id="leet-hardshrink-81"></a>0.01005864 | <a id="leet-hardshrink-93"></a>0.01676941 |
| out_f16x2 | <a id="leet-hardshrink-70"></a>0.00400567 | <a id="leet-hardshrink-82"></a>0.00810075 | <a id="leet-hardshrink-94"></a>0.01659012 |
| out_f16x8 | <a id="leet-hardshrink-71"></a>0.00397611 | <a id="leet-hardshrink-83"></a>0.00622988 | <a id="leet-hardshrink-95"></a>0.00997281 |
| out_f16x8pack | <a id="leet-hardshrink-72"></a>0.00391245 | <a id="leet-hardshrink-84"></a>0.00591063 | <a id="leet-hardshrink-96"></a>0.00901723 |
| out_f16_th | <a id="leet-hardshrink-73"></a>0.00740814 | <a id="leet-hardshrink-85"></a>0.01156282 | <a id="leet-hardshrink-97"></a>0.01817441 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-hardshrink-101"></a>0.01123738 | <a id="leet-hardshrink-113"></a>0.01827741 | <a id="leet-hardshrink-125"></a>0.14530301 |
| out_f32x4 | <a id="leet-hardshrink-102"></a>0.00885844 | <a id="leet-hardshrink-114"></a>0.01818061 | <a id="leet-hardshrink-126"></a>0.14572287 |
| out_f32_th | <a id="leet-hardshrink-103"></a>0.01797009 | <a id="leet-hardshrink-115"></a>0.09307647 | <a id="leet-hardshrink-127"></a>0.29304075 |
| out_f16 | <a id="leet-hardshrink-105"></a>0.01144171 | <a id="leet-hardshrink-117"></a>0.01676655 | <a id="leet-hardshrink-129"></a>0.03192568 |
| out_f16x2 | <a id="leet-hardshrink-106"></a>0.00580645 | <a id="leet-hardshrink-118"></a>0.01336956 | <a id="leet-hardshrink-130"></a>0.03173161 |
| out_f16x8 | <a id="leet-hardshrink-107"></a>0.00570226 | <a id="leet-hardshrink-119"></a>0.00968409 | <a id="leet-hardshrink-131"></a>0.01897788 |
| out_f16x8pack | <a id="leet-hardshrink-108"></a>0.00586438 | <a id="leet-hardshrink-120"></a>0.00905466 | <a id="leet-hardshrink-132"></a>0.01702213 |
| out_f16_th | <a id="leet-hardshrink-109"></a>0.01156831 | <a id="leet-hardshrink-121"></a>0.01817107 | <a id="leet-hardshrink-133"></a>0.09349132 |

</details>

<a id="timings-hardswish"></a>

## hardswish

逐形状对照相同精度的标量、向量及 torch 实现。输出只显示少数元素，先复核完整结果与精度，再比较打包宽度。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.py#L33-L48) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L29-L133)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-hardswish-29"></a>0.00399518 | <a id="leet-hardswish-41"></a>0.00553298 | <a id="leet-hardswish-53"></a>0.00932550 |
| out_f32x4 | <a id="leet-hardswish-30"></a>0.00348544 | <a id="leet-hardswish-42"></a>0.00528932 | <a id="leet-hardswish-54"></a>0.00886083 |
| out_f32_th | <a id="leet-hardswish-31"></a>0.00680089 | <a id="leet-hardswish-43"></a>0.01048636 | <a id="leet-hardswish-55"></a>0.01790905 |
| out_f16 | <a id="leet-hardswish-33"></a>0.00405478 | <a id="leet-hardswish-45"></a>0.00549722 | <a id="leet-hardswish-57"></a>0.00924945 |
| out_f16x2 | <a id="leet-hardswish-34"></a>0.00265884 | <a id="leet-hardswish-46"></a>0.00471425 | <a id="leet-hardswish-58"></a>0.00908136 |
| out_f16x8 | <a id="leet-hardswish-35"></a>0.00252485 | <a id="leet-hardswish-47"></a>0.00379252 | <a id="leet-hardswish-59"></a>0.00614285 |
| out_f16x8pack | <a id="leet-hardswish-36"></a>0.00242925 | <a id="leet-hardswish-48"></a>0.00358367 | <a id="leet-hardswish-60"></a>0.00555348 |
| out_f16_th | <a id="leet-hardswish-37"></a>0.00608802 | <a id="leet-hardswish-49"></a>0.00684929 | <a id="leet-hardswish-61"></a>0.01063919 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-hardswish-65"></a>0.00654101 | <a id="leet-hardswish-77"></a>0.00932741 | <a id="leet-hardswish-89"></a>0.01706600 |
| out_f32x4 | <a id="leet-hardswish-66"></a>0.00531363 | <a id="leet-hardswish-78"></a>0.00964785 | <a id="leet-hardswish-90"></a>0.01722789 |
| out_f32_th | <a id="leet-hardswish-67"></a>0.01048684 | <a id="leet-hardswish-79"></a>0.01939940 | <a id="leet-hardswish-91"></a>0.09308505 |
| out_f16 | <a id="leet-hardswish-69"></a>0.00676942 | <a id="leet-hardswish-81"></a>0.00925016 | <a id="leet-hardswish-93"></a>0.01689029 |
| out_f16x2 | <a id="leet-hardswish-70"></a>0.00383520 | <a id="leet-hardswish-82"></a>0.00796676 | <a id="leet-hardswish-94"></a>0.01665306 |
| out_f16x8 | <a id="leet-hardswish-71"></a>0.00384569 | <a id="leet-hardswish-83"></a>0.00587964 | <a id="leet-hardswish-95"></a>0.01000905 |
| out_f16x8pack | <a id="leet-hardswish-72"></a>0.00372910 | <a id="leet-hardswish-84"></a>0.00551319 | <a id="leet-hardswish-96"></a>0.00916457 |
| out_f16_th | <a id="leet-hardswish-73"></a>0.00684285 | <a id="leet-hardswish-85"></a>0.01064467 | <a id="leet-hardswish-97"></a>0.01818967 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-hardswish-101"></a>0.01175451 | <a id="leet-hardswish-113"></a>0.01850605 | <a id="leet-hardswish-125"></a>0.14531279 |
| out_f32x4 | <a id="leet-hardswish-102"></a>0.00892878 | <a id="leet-hardswish-114"></a>0.01827025 | <a id="leet-hardswish-126"></a>0.14574075 |
| out_f32_th | <a id="leet-hardswish-103"></a>0.01798749 | <a id="leet-hardswish-115"></a>0.09311175 | <a id="leet-hardswish-127"></a>0.29305243 |
| out_f16 | <a id="leet-hardswish-105"></a>0.01221919 | <a id="leet-hardswish-117"></a>0.01689458 | <a id="leet-hardswish-129"></a>0.03205943 |
| out_f16x2 | <a id="leet-hardswish-106"></a>0.00619817 | <a id="leet-hardswish-118"></a>0.01446867 | <a id="leet-hardswish-130"></a>0.03170896 |
| out_f16x8 | <a id="leet-hardswish-107"></a>0.00586224 | <a id="leet-hardswish-119"></a>0.00979257 | <a id="leet-hardswish-131"></a>0.01824880 |
| out_f16x8pack | <a id="leet-hardswish-108"></a>0.00551724 | <a id="leet-hardswish-120"></a>0.00915074 | <a id="leet-hardswish-132"></a>0.01677060 |
| out_f16_th | <a id="leet-hardswish-109"></a>0.01065254 | <a id="leet-hardswish-121"></a>0.01819777 | <a id="leet-hardswish-133"></a>0.09315753 |

</details>

<a id="timings-hgemv"></a>

## hgemv

两组命令按脚本的顺序分别用 K=128、16，输出的几个 FP16 元素可揭示不同规约次序的舍入差。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.py#L40-L63) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L28-L39)

<details>
<summary>M=1024,N=1,K=128（脚本）；M=1024,N=1,K=16（脚本）</summary>

| 实现（ms） | M=1024,N=1,K=128（脚本） | M=1024,N=1,K=16（脚本） |
| --- | --- | --- |
| out_k32f16 | <a id="leet-hgemv-28"></a>0.00324011 | — |
| out_k128f16x4 | <a id="leet-hgemv-29"></a>0.00322700 | — |
| out_hgemv_f16_cute | <a id="leet-hgemv-30"></a>0.00318646 | <a id="leet-hgemv-36"></a>0.00323296 |
| out_hgemv_f16x8_cute | <a id="leet-hgemv-31"></a>0.00323176 | <a id="leet-hgemv-37"></a>0.00319839 |
| out_hgemv_tensor_core_cute | <a id="leet-hgemv-32"></a>0.00531912 | <a id="leet-hgemv-38"></a>0.00305891 |
| out_f16_th | <a id="leet-hgemv-33"></a>0.00889659 | <a id="leet-hgemv-39"></a>0.00872254 |
| out_k16f16 | — | <a id="leet-hgemv-35"></a>0.00339985 |

</details>

<a id="timings-layer-norm"></a>

## layer-norm

归一化宽度 K 改变规约规模，核对输出类型和累加类型后比较。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.py#L40-L64) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L31-L95)

<details>
<summary>N=4096, K=512；N=4096, K=1024；N=4096, K=2048</summary>

| 实现（ms） | N=4096, K=512 | N=4096, K=1024 | N=4096, K=2048 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-layer-norm-31"></a>0.01898599 | <a id="leet-layer-norm-46"></a>0.05122757 | — |
| out_f32x4 | <a id="leet-layer-norm-32"></a>0.00600958 | <a id="leet-layer-norm-47"></a>0.01071095 | <a id="leet-layer-norm-61"></a>0.02200651 |
| out_f32_th | <a id="leet-layer-norm-33"></a>0.07345414 | <a id="leet-layer-norm-48"></a>0.07267237 | <a id="leet-layer-norm-62"></a>0.12027287 |
| out_f16f16 | <a id="leet-layer-norm-35"></a>0.01866651 | <a id="leet-layer-norm-50"></a>0.05317926 | — |
| out_f16f32 | <a id="leet-layer-norm-36"></a>0.01897073 | <a id="leet-layer-norm-51"></a>0.05062103 | — |
| out_f16x2f16 | <a id="leet-layer-norm-37"></a>0.00952697 | <a id="leet-layer-norm-52"></a>0.01855445 | <a id="leet-layer-norm-64"></a>0.05352354 |
| out_f16x8f16 | <a id="leet-layer-norm-38"></a>0.00470805 | <a id="leet-layer-norm-53"></a>0.00742888 | <a id="leet-layer-norm-65"></a>0.01377678 |
| out_f16x8packf16 | <a id="leet-layer-norm-39"></a>0.00427437 | <a id="leet-layer-norm-54"></a>0.00645399 | <a id="leet-layer-norm-66"></a>0.01154637 |
| out_f16x8packf32 | <a id="leet-layer-norm-40"></a>0.00418639 | <a id="leet-layer-norm-55"></a>0.00634456 | <a id="leet-layer-norm-67"></a>0.01166582 |
| out_f16_th | <a id="leet-layer-norm-41"></a>0.07291913 | <a id="leet-layer-norm-56"></a>0.07386255 | <a id="leet-layer-norm-68"></a>0.08442783 |

</details>

<details>
<summary>N=4096, K=4096；N=4096, K=8192；N=8192, K=8192</summary>

| 实现（ms） | N=4096, K=4096 | N=4096, K=8192 | N=8192, K=8192 |
| --- | --- | --- | --- |
| out_f32x4 | <a id="leet-layer-norm-73"></a>0.18884635 | — | — |
| out_f32_th | <a id="leet-layer-norm-74"></a>0.77852798 | — | — |
| out_f16x8f16 | <a id="leet-layer-norm-76"></a>0.03325391 | <a id="leet-layer-norm-84"></a>0.19306803 | <a id="leet-layer-norm-92"></a>0.38366604 |
| out_f16x8packf16 | <a id="leet-layer-norm-77"></a>0.02401376 | <a id="leet-layer-norm-85"></a>0.18665886 | <a id="leet-layer-norm-93"></a>0.40789628 |
| out_f16x8packf32 | <a id="leet-layer-norm-78"></a>0.02381730 | <a id="leet-layer-norm-86"></a>0.18657684 | <a id="leet-layer-norm-94"></a>0.40818143 |
| out_f16_th | <a id="leet-layer-norm-79"></a>0.17546010 | <a id="leet-layer-norm-87"></a>0.84462571 | <a id="leet-layer-norm-95"></a>1.99523735 |

</details>

<a id="timings-mat-transpose"></a>

## mat-transpose

只对原文显示 validate True 的结果比较转置时间。out_original 保留输入排列，日志打印 False，表中专以“失败”标记。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.py#L41-L65) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L43-L507)

<details>
<summary>M=1024, N=1024；M=1024, N=2048；M=1024, N=4096</summary>

| 实现（ms） | M=1024, N=1024 | M=1024, N=2048 | M=1024, N=4096 |
| --- | --- | --- | --- |
| out_original | <a id="leet-mat-transpose-43"></a>0.01322293 失败 | <a id="leet-mat-transpose-73"></a>0.02374721 失败 | <a id="leet-mat-transpose-102"></a>0.04392624 失败 |
| out_f32_col2row | <a id="leet-mat-transpose-44"></a>0.03734207 ✓ | <a id="leet-mat-transpose-74"></a>0.07149410 ✓ | <a id="leet-mat-transpose-103"></a>0.12588978 ✓ |
| out_f32_row2col | <a id="leet-mat-transpose-45"></a>0.02030921 ✓ | <a id="leet-mat-transpose-75"></a>0.03805780 ✓ | <a id="leet-mat-transpose-104"></a>0.07158637 ✓ |
| out_f32_col2row(2d) | <a id="leet-mat-transpose-46"></a>0.01762843 ✓ | <a id="leet-mat-transpose-76"></a>0.03402877 ✓ | <a id="leet-mat-transpose-105"></a>0.06782699 ✓ |
| out_f32_row2col(2d) | <a id="leet-mat-transpose-47"></a>0.01770711 ✓ | <a id="leet-mat-transpose-77"></a>0.03385830 ✓ | <a id="leet-mat-transpose-106"></a>0.06651688 ✓ |
| out_f32_diagnonal | <a id="leet-mat-transpose-48"></a>0.01362014 ✓ | — | — |
| out_f32x4_col2row | <a id="leet-mat-transpose-49"></a>0.03673577 ✓ | <a id="leet-mat-transpose-78"></a>0.06924939 ✓ | <a id="leet-mat-transpose-107"></a>0.13267922 ✓ |
| out_f32x4_row2col | <a id="leet-mat-transpose-50"></a>0.01884627 ✓ | <a id="leet-mat-transpose-79"></a>0.03661728 ✓ | <a id="leet-mat-transpose-108"></a>0.07224798 ✓ |
| out_f32x4_col2row(2d) | <a id="leet-mat-transpose-51"></a>0.01892900 ✓ | <a id="leet-mat-transpose-80"></a>0.03592300 ✓ | <a id="leet-mat-transpose-109"></a>0.06865716 ✓ |
| out_f32x4_row2col(2d) | <a id="leet-mat-transpose-52"></a>0.01024675 ✓ | <a id="leet-mat-transpose-81"></a>0.02259111 ✓ | <a id="leet-mat-transpose-110"></a>0.04291391 ✓ |
| out_f32x4_shared_col2row(2d) | <a id="leet-mat-transpose-53"></a>0.01027608 ✓ | <a id="leet-mat-transpose-82"></a>0.02224588 ✓ | <a id="leet-mat-transpose-111"></a>0.04286146 ✓ |
| out_f32x4_shared_row2col(2d) | <a id="leet-mat-transpose-54"></a>0.01155329 ✓ | <a id="leet-mat-transpose-83"></a>0.02293062 ✓ | <a id="leet-mat-transpose-112"></a>0.04337263 ✓ |
| out_f32x4_shared_bcf_col2row(2d) | <a id="leet-mat-transpose-55"></a>0.01036501 ✓ | <a id="leet-mat-transpose-84"></a>0.02227783 ✓ | <a id="leet-mat-transpose-113"></a>0.04302001 ✓ |
| out_f32x4_shared_bcf_row2col(2d) | <a id="leet-mat-transpose-56"></a>0.01045060 ✓ | <a id="leet-mat-transpose-85"></a>0.02276349 ✓ | <a id="leet-mat-transpose-114"></a>0.04323077 ✓ |
| out_mat_transpose_cute_col2row_reg | <a id="leet-mat-transpose-57"></a>0.01586843 ✓ | <a id="leet-mat-transpose-86"></a>0.03074288 ✓ | <a id="leet-mat-transpose-115"></a>0.06857824 ✓ |
| out_mat_transpose_cute_row2col_reg | <a id="leet-mat-transpose-58"></a>0.01302576 ✓ | <a id="leet-mat-transpose-87"></a>0.02413964 ✓ | <a id="leet-mat-transpose-116"></a>0.04765439 ✓ |
| out_mat_transpose_cute_col_smem | <a id="leet-mat-transpose-59"></a>0.01425385 ✓ | <a id="leet-mat-transpose-88"></a>0.02684236 ✓ | <a id="leet-mat-transpose-117"></a>0.05450273 ✓ |
| out_mat_transpose_cute_row_smem | <a id="leet-mat-transpose-60"></a>0.01313591 ✓ | <a id="leet-mat-transpose-89"></a>0.02411056 ✓ | <a id="leet-mat-transpose-118"></a>0.04703522 ✓ |
| out_mat_transpose_cute_col_smem_swizzled | <a id="leet-mat-transpose-61"></a>0.01398778 ✓ | <a id="leet-mat-transpose-90"></a>0.02621555 ✓ | <a id="leet-mat-transpose-119"></a>0.05180621 ✓ |
| out_mat_transpose_cute_row_smem_swizzled | <a id="leet-mat-transpose-62"></a>0.01285744 ✓ | <a id="leet-mat-transpose-91"></a>0.02390814 ✓ | <a id="leet-mat-transpose-120"></a>0.04637504 ✓ |
| out_mat_transpose_cute_row_cvectorized | <a id="leet-mat-transpose-63"></a>0.01234102 ✓ | <a id="leet-mat-transpose-92"></a>0.02338839 ✓ | <a id="leet-mat-transpose-121"></a>0.04552484 ✓ |
| out_mat_transpose_cute_row_rvectorized | <a id="leet-mat-transpose-64"></a>0.01036048 ✓ | <a id="leet-mat-transpose-93"></a>0.02213287 ✓ | <a id="leet-mat-transpose-122"></a>0.04266071 ✓ |
| out_mat_transpose_cute_row_cvectorized_swizzled | <a id="leet-mat-transpose-65"></a>0.01147723 ✓ | <a id="leet-mat-transpose-94"></a>0.02302265 ✓ | <a id="leet-mat-transpose-123"></a>0.04476309 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled | <a id="leet-mat-transpose-66"></a>0.01037669 ✓ | <a id="leet-mat-transpose-95"></a>0.02224278 ✓ | <a id="leet-mat-transpose-124"></a>0.04267573 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled_optimized | <a id="leet-mat-transpose-67"></a>0.01087165 ✓ | <a id="leet-mat-transpose-96"></a>0.02258778 ✓ | <a id="leet-mat-transpose-125"></a>0.04308534 ✓ |
| out_f32_th | <a id="leet-mat-transpose-68"></a>0.03082085 ✓ | <a id="leet-mat-transpose-97"></a>0.06115103 ✓ | <a id="leet-mat-transpose-126"></a>0.11653090 ✓ |
| out_f32_th_compiled | <a id="leet-mat-transpose-69"></a>0.07333684 ✓ | <a id="leet-mat-transpose-98"></a>0.05778503 ✓ | <a id="leet-mat-transpose-127"></a>0.11728549 ✓ |

</details>

<details>
<summary>M=1024, N=8192；M=2048, N=1024；M=2048, N=2048</summary>

| 实现（ms） | M=1024, N=8192 | M=2048, N=1024 | M=2048, N=2048 |
| --- | --- | --- | --- |
| out_original | <a id="leet-mat-transpose-131"></a>0.08478189 失败 | <a id="leet-mat-transpose-160"></a>0.02391768 失败 | <a id="leet-mat-transpose-189"></a>0.04422760 失败 |
| out_f32_col2row | <a id="leet-mat-transpose-132"></a>0.25058746 ✓ | <a id="leet-mat-transpose-161"></a>0.06568789 ✓ | <a id="leet-mat-transpose-190"></a>0.12561965 ✓ |
| out_f32_row2col | <a id="leet-mat-transpose-133"></a>0.14558482 ✓ | <a id="leet-mat-transpose-162"></a>0.03711987 ✓ | <a id="leet-mat-transpose-191"></a>0.07676911 ✓ |
| out_f32_col2row(2d) | <a id="leet-mat-transpose-134"></a>0.13590932 ✓ | <a id="leet-mat-transpose-163"></a>0.03264403 ✓ | <a id="leet-mat-transpose-192"></a>0.06741023 ✓ |
| out_f32_row2col(2d) | <a id="leet-mat-transpose-135"></a>0.13259697 ✓ | <a id="leet-mat-transpose-164"></a>0.03245735 ✓ | <a id="leet-mat-transpose-193"></a>0.06514311 ✓ |
| out_f32x4_col2row | <a id="leet-mat-transpose-136"></a>0.26455188 ✓ | <a id="leet-mat-transpose-165"></a>0.06936216 ✓ | <a id="leet-mat-transpose-195"></a>0.13291311 ✓ |
| out_f32x4_row2col | <a id="leet-mat-transpose-137"></a>0.16565704 ✓ | <a id="leet-mat-transpose-166"></a>0.03759336 ✓ | <a id="leet-mat-transpose-196"></a>0.07298565 ✓ |
| out_f32x4_col2row(2d) | <a id="leet-mat-transpose-138"></a>0.13458133 ✓ | <a id="leet-mat-transpose-167"></a>0.03599405 ✓ | <a id="leet-mat-transpose-197"></a>0.06908822 ✓ |
| out_f32x4_row2col(2d) | <a id="leet-mat-transpose-139"></a>0.08459783 ✓ | <a id="leet-mat-transpose-168"></a>0.02248406 ✓ | <a id="leet-mat-transpose-198"></a>0.04279065 ✓ |
| out_f32x4_shared_col2row(2d) | <a id="leet-mat-transpose-140"></a>0.08723879 ✓ | <a id="leet-mat-transpose-169"></a>0.02231026 ✓ | <a id="leet-mat-transpose-199"></a>0.04279661 ✓ |
| out_f32x4_shared_row2col(2d) | <a id="leet-mat-transpose-141"></a>0.08400655 ✓ | <a id="leet-mat-transpose-170"></a>0.02310872 ✓ | <a id="leet-mat-transpose-200"></a>0.04364467 ✓ |
| out_f32x4_shared_bcf_col2row(2d) | <a id="leet-mat-transpose-142"></a>0.08733034 ✓ | <a id="leet-mat-transpose-171"></a>0.02236223 ✓ | <a id="leet-mat-transpose-201"></a>0.04293537 ✓ |
| out_f32x4_shared_bcf_row2col(2d) | <a id="leet-mat-transpose-143"></a>0.08398318 ✓ | <a id="leet-mat-transpose-172"></a>0.02289176 ✓ | <a id="leet-mat-transpose-202"></a>0.04339409 ✓ |
| out_mat_transpose_cute_col2row_reg | <a id="leet-mat-transpose-144"></a>0.13130641 ✓ | <a id="leet-mat-transpose-173"></a>0.03009558 ✓ | <a id="leet-mat-transpose-203"></a>0.06557107 ✓ |
| out_mat_transpose_cute_row2col_reg | <a id="leet-mat-transpose-145"></a>0.09233975 ✓ | <a id="leet-mat-transpose-174"></a>0.02510953 ✓ | <a id="leet-mat-transpose-204"></a>0.05029869 ✓ |
| out_mat_transpose_cute_col_smem | <a id="leet-mat-transpose-146"></a>0.10645866 ✓ | <a id="leet-mat-transpose-175"></a>0.02802110 ✓ | <a id="leet-mat-transpose-205"></a>0.05644822 ✓ |
| out_mat_transpose_cute_row_smem | <a id="leet-mat-transpose-147"></a>0.09159970 ✓ | <a id="leet-mat-transpose-176"></a>0.02494168 ✓ | <a id="leet-mat-transpose-206"></a>0.04912710 ✓ |
| out_mat_transpose_cute_col_smem_swizzled | <a id="leet-mat-transpose-148"></a>0.10360169 ✓ | <a id="leet-mat-transpose-177"></a>0.02729082 ✓ | <a id="leet-mat-transpose-207"></a>0.05456066 ✓ |
| out_mat_transpose_cute_row_smem_swizzled | <a id="leet-mat-transpose-149"></a>0.09012818 ✓ | <a id="leet-mat-transpose-178"></a>0.02456188 ✓ | <a id="leet-mat-transpose-208"></a>0.04846501 ✓ |
| out_mat_transpose_cute_row_cvectorized | <a id="leet-mat-transpose-150"></a>0.09122086 ✓ | <a id="leet-mat-transpose-179"></a>0.02376342 ✓ | <a id="leet-mat-transpose-209"></a>0.04663944 ✓ |
| out_mat_transpose_cute_row_rvectorized | <a id="leet-mat-transpose-151"></a>0.08314061 ✓ | <a id="leet-mat-transpose-180"></a>0.02220488 ✓ | <a id="leet-mat-transpose-210"></a>0.04294229 ✓ |
| out_mat_transpose_cute_row_cvectorized_swizzled | <a id="leet-mat-transpose-152"></a>0.08987474 ✓ | <a id="leet-mat-transpose-181"></a>0.02344656 ✓ | <a id="leet-mat-transpose-211"></a>0.04629183 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled | <a id="leet-mat-transpose-153"></a>0.08318615 ✓ | <a id="leet-mat-transpose-182"></a>0.02236819 ✓ | <a id="leet-mat-transpose-212"></a>0.04302597 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled_optimized | <a id="leet-mat-transpose-154"></a>0.08382916 ✓ | <a id="leet-mat-transpose-183"></a>0.02258658 ✓ | <a id="leet-mat-transpose-213"></a>0.04354882 ✓ |
| out_f32_th | <a id="leet-mat-transpose-155"></a>0.23323345 ✓ | <a id="leet-mat-transpose-184"></a>0.06107378 ✓ | <a id="leet-mat-transpose-214"></a>0.11834693 ✓ |
| out_f32_th_compiled | <a id="leet-mat-transpose-156"></a>0.23502731 ✓ | <a id="leet-mat-transpose-185"></a>0.06182599 ✓ | <a id="leet-mat-transpose-215"></a>0.11902070 ✓ |
| out_f32_diagnonal | — | — | <a id="leet-mat-transpose-194"></a>0.05187368 ✓ |

</details>

<details>
<summary>M=2048, N=4096；M=2048, N=8192；M=4096, N=1024</summary>

| 实现（ms） | M=2048, N=4096 | M=2048, N=8192 | M=4096, N=1024 |
| --- | --- | --- | --- |
| out_original | <a id="leet-mat-transpose-219"></a>0.08467579 失败 | <a id="leet-mat-transpose-248"></a>0.16631269 失败 | <a id="leet-mat-transpose-277"></a>0.04421234 失败 |
| out_f32_col2row | <a id="leet-mat-transpose-220"></a>0.24970269 ✓ | <a id="leet-mat-transpose-249"></a>0.50284362 ✓ | <a id="leet-mat-transpose-278"></a>0.12696767 ✓ |
| out_f32_row2col | <a id="leet-mat-transpose-221"></a>0.15055704 ✓ | <a id="leet-mat-transpose-250"></a>0.32336164 ✓ | <a id="leet-mat-transpose-279"></a>0.07942963 ✓ |
| out_f32_col2row(2d) | <a id="leet-mat-transpose-222"></a>0.13335991 ✓ | <a id="leet-mat-transpose-251"></a>0.27494860 ✓ | <a id="leet-mat-transpose-280"></a>0.06330681 ✓ |
| out_f32_row2col(2d) | <a id="leet-mat-transpose-223"></a>0.13127899 ✓ | <a id="leet-mat-transpose-252"></a>0.26218605 ✓ | <a id="leet-mat-transpose-281"></a>0.06264949 ✓ |
| out_f32x4_col2row | <a id="leet-mat-transpose-224"></a>0.26483536 ✓ | <a id="leet-mat-transpose-253"></a>0.51392102 ✓ | <a id="leet-mat-transpose-282"></a>0.13269401 ✓ |
| out_f32x4_row2col | <a id="leet-mat-transpose-225"></a>0.15927362 ✓ | <a id="leet-mat-transpose-254"></a>0.37878942 ✓ | <a id="leet-mat-transpose-283"></a>0.07409143 ✓ |
| out_f32x4_col2row(2d) | <a id="leet-mat-transpose-226"></a>0.13693118 ✓ | <a id="leet-mat-transpose-255"></a>0.26178098 ✓ | <a id="leet-mat-transpose-284"></a>0.07032919 ✓ |
| out_f32x4_row2col(2d) | <a id="leet-mat-transpose-227"></a>0.08926201 ✓ | <a id="leet-mat-transpose-256"></a>0.16887903 ✓ | <a id="leet-mat-transpose-285"></a>0.04281425 ✓ |
| out_f32x4_shared_col2row(2d) | <a id="leet-mat-transpose-228"></a>0.09092736 ✓ | <a id="leet-mat-transpose-257"></a>0.17632246 ✓ | <a id="leet-mat-transpose-286"></a>0.04285693 ✓ |
| out_f32x4_shared_row2col(2d) | <a id="leet-mat-transpose-229"></a>0.08591580 ✓ | <a id="leet-mat-transpose-258"></a>0.16928768 ✓ | <a id="leet-mat-transpose-287"></a>0.04353714 ✓ |
| out_f32x4_shared_bcf_col2row(2d) | <a id="leet-mat-transpose-230"></a>0.09117699 ✓ | <a id="leet-mat-transpose-259"></a>0.17651772 ✓ | <a id="leet-mat-transpose-288"></a>0.04288602 ✓ |
| out_f32x4_shared_bcf_row2col(2d) | <a id="leet-mat-transpose-231"></a>0.08632779 ✓ | <a id="leet-mat-transpose-260"></a>0.16609192 ✓ | <a id="leet-mat-transpose-289"></a>0.04316950 ✓ |
| out_mat_transpose_cute_col2row_reg | <a id="leet-mat-transpose-232"></a>0.12909770 ✓ | <a id="leet-mat-transpose-261"></a>0.25982738 ✓ | <a id="leet-mat-transpose-290"></a>0.06419706 ✓ |
| out_mat_transpose_cute_row2col_reg | <a id="leet-mat-transpose-233"></a>0.09749031 ✓ | <a id="leet-mat-transpose-262"></a>0.19544315 ✓ | <a id="leet-mat-transpose-291"></a>0.05924821 ✓ |
| out_mat_transpose_cute_col_smem | <a id="leet-mat-transpose-234"></a>0.11034966 ✓ | <a id="leet-mat-transpose-263"></a>0.21964002 ✓ | <a id="leet-mat-transpose-292"></a>0.06122255 ✓ |
| out_mat_transpose_cute_row_smem | <a id="leet-mat-transpose-235"></a>0.09659719 ✓ | <a id="leet-mat-transpose-264"></a>0.19438195 ✓ | <a id="leet-mat-transpose-293"></a>0.05818987 ✓ |
| out_mat_transpose_cute_col_smem_swizzled | <a id="leet-mat-transpose-236"></a>0.10805702 ✓ | <a id="leet-mat-transpose-265"></a>0.21328235 ✓ | <a id="leet-mat-transpose-294"></a>0.06006002 ✓ |
| out_mat_transpose_cute_row_smem_swizzled | <a id="leet-mat-transpose-237"></a>0.09507823 ✓ | <a id="leet-mat-transpose-266"></a>0.19120145 ✓ | <a id="leet-mat-transpose-295"></a>0.05800104 ✓ |
| out_mat_transpose_cute_row_cvectorized | <a id="leet-mat-transpose-238"></a>0.09092307 ✓ | <a id="leet-mat-transpose-267"></a>0.19285893 ✓ | <a id="leet-mat-transpose-296"></a>0.04861760 ✓ |
| out_mat_transpose_cute_row_rvectorized | <a id="leet-mat-transpose-239"></a>0.08320594 ✓ | <a id="leet-mat-transpose-268"></a>0.16419482 ✓ | <a id="leet-mat-transpose-297"></a>0.04257965 ✓ |
| out_mat_transpose_cute_row_cvectorized_swizzled | <a id="leet-mat-transpose-240"></a>0.09008026 ✓ | <a id="leet-mat-transpose-269"></a>0.19116139 ✓ | <a id="leet-mat-transpose-298"></a>0.04820013 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled | <a id="leet-mat-transpose-241"></a>0.08336163 ✓ | <a id="leet-mat-transpose-270"></a>0.16445112 ✓ | <a id="leet-mat-transpose-299"></a>0.04268837 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled_optimized | <a id="leet-mat-transpose-242"></a>0.08401752 ✓ | <a id="leet-mat-transpose-271"></a>0.16537309 ✓ | <a id="leet-mat-transpose-300"></a>0.04290032 ✓ |
| out_f32_th | <a id="leet-mat-transpose-243"></a>0.23449445 ✓ | <a id="leet-mat-transpose-272"></a>0.46839619 ✓ | <a id="leet-mat-transpose-301"></a>0.12000775 ✓ |
| out_f32_th_compiled | <a id="leet-mat-transpose-244"></a>0.23755503 ✓ | <a id="leet-mat-transpose-273"></a>0.46951747 ✓ | <a id="leet-mat-transpose-302"></a>0.12048841 ✓ |

</details>

<details>
<summary>M=4096, N=2048；M=4096, N=4096；M=4096, N=8192</summary>

| 实现（ms） | M=4096, N=2048 | M=4096, N=4096 | M=4096, N=8192 |
| --- | --- | --- | --- |
| out_original | <a id="leet-mat-transpose-306"></a>0.08468652 失败 | <a id="leet-mat-transpose-335"></a>0.16618252 失败 | <a id="leet-mat-transpose-365"></a>0.32828760 失败 |
| out_f32_col2row | <a id="leet-mat-transpose-307"></a>0.25145221 ✓ | <a id="leet-mat-transpose-336"></a>0.50097990 ✓ | <a id="leet-mat-transpose-366"></a>1.02160501 ✓ |
| out_f32_row2col | <a id="leet-mat-transpose-308"></a>0.16740918 ✓ | <a id="leet-mat-transpose-337"></a>0.35535216 ✓ | <a id="leet-mat-transpose-367"></a>0.72063184 ✓ |
| out_f32_col2row(2d) | <a id="leet-mat-transpose-309"></a>0.12791324 ✓ | <a id="leet-mat-transpose-338"></a>0.27060771 ✓ | <a id="leet-mat-transpose-368"></a>0.53131676 ✓ |
| out_f32_row2col(2d) | <a id="leet-mat-transpose-310"></a>0.12523937 ✓ | <a id="leet-mat-transpose-339"></a>0.25861597 ✓ | <a id="leet-mat-transpose-369"></a>0.52935743 ✓ |
| out_f32x4_col2row | <a id="leet-mat-transpose-311"></a>0.26657438 ✓ | <a id="leet-mat-transpose-341"></a>0.51177859 ✓ | <a id="leet-mat-transpose-370"></a>1.03164721 ✓ |
| out_f32x4_row2col | <a id="leet-mat-transpose-312"></a>0.15698409 ✓ | <a id="leet-mat-transpose-342"></a>0.31568432 ✓ | <a id="leet-mat-transpose-371"></a>0.80112934 ✓ |
| out_f32x4_col2row(2d) | <a id="leet-mat-transpose-313"></a>0.13683271 ✓ | <a id="leet-mat-transpose-343"></a>0.26652837 ✓ | <a id="leet-mat-transpose-372"></a>0.53537488 ✓ |
| out_f32x4_row2col(2d) | <a id="leet-mat-transpose-314"></a>0.08711052 ✓ | <a id="leet-mat-transpose-344"></a>0.17010331 ✓ | <a id="leet-mat-transpose-373"></a>0.34326696 ✓ |
| out_f32x4_shared_col2row(2d) | <a id="leet-mat-transpose-315"></a>0.08722329 ✓ | <a id="leet-mat-transpose-345"></a>0.17163038 ✓ | <a id="leet-mat-transpose-374"></a>0.35909820 ✓ |
| out_f32x4_shared_row2col(2d) | <a id="leet-mat-transpose-316"></a>0.08619714 ✓ | <a id="leet-mat-transpose-346"></a>0.16799879 ✓ | <a id="leet-mat-transpose-375"></a>0.33556294 ✓ |
| out_f32x4_shared_bcf_col2row(2d) | <a id="leet-mat-transpose-317"></a>0.08731914 ✓ | <a id="leet-mat-transpose-347"></a>0.17183828 ✓ | <a id="leet-mat-transpose-376"></a>0.35932803 ✓ |
| out_f32x4_shared_bcf_row2col(2d) | <a id="leet-mat-transpose-318"></a>0.08600688 ✓ | <a id="leet-mat-transpose-348"></a>0.16800833 ✓ | <a id="leet-mat-transpose-377"></a>0.33499861 ✓ |
| out_mat_transpose_cute_col2row_reg | <a id="leet-mat-transpose-319"></a>0.12273955 ✓ | <a id="leet-mat-transpose-349"></a>0.26187921 ✓ | <a id="leet-mat-transpose-378"></a>0.54176092 ✓ |
| out_mat_transpose_cute_row2col_reg | <a id="leet-mat-transpose-320"></a>0.12345028 ✓ | <a id="leet-mat-transpose-350"></a>0.24576879 ✓ | <a id="leet-mat-transpose-379"></a>0.48399639 ✓ |
| out_mat_transpose_cute_col_smem | <a id="leet-mat-transpose-321"></a>0.12603784 ✓ | <a id="leet-mat-transpose-351"></a>0.25347733 ✓ | <a id="leet-mat-transpose-380"></a>0.49951982 ✓ |
| out_mat_transpose_cute_row_smem | <a id="leet-mat-transpose-322"></a>0.12179136 ✓ | <a id="leet-mat-transpose-352"></a>0.24340343 ✓ | <a id="leet-mat-transpose-381"></a>0.48039985 ✓ |
| out_mat_transpose_cute_col_smem_swizzled | <a id="leet-mat-transpose-323"></a>0.12539601 ✓ | <a id="leet-mat-transpose-353"></a>0.25243449 ✓ | <a id="leet-mat-transpose-382"></a>0.49459934 ✓ |
| out_mat_transpose_cute_row_smem_swizzled | <a id="leet-mat-transpose-324"></a>0.12133408 ✓ | <a id="leet-mat-transpose-354"></a>0.24239349 ✓ | <a id="leet-mat-transpose-383"></a>0.47925377 ✓ |
| out_mat_transpose_cute_row_cvectorized | <a id="leet-mat-transpose-325"></a>0.09775424 ✓ | <a id="leet-mat-transpose-355"></a>0.19701624 ✓ | <a id="leet-mat-transpose-384"></a>0.42132831 ✓ |
| out_mat_transpose_cute_row_rvectorized | <a id="leet-mat-transpose-326"></a>0.08309197 ✓ | <a id="leet-mat-transpose-356"></a>0.16537905 ✓ | <a id="leet-mat-transpose-385"></a>0.32764554 ✓ |
| out_mat_transpose_cute_row_cvectorized_swizzled | <a id="leet-mat-transpose-327"></a>0.09721851 ✓ | <a id="leet-mat-transpose-357"></a>0.19600892 ✓ | <a id="leet-mat-transpose-386"></a>0.41889501 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled | <a id="leet-mat-transpose-328"></a>0.08333635 ✓ | <a id="leet-mat-transpose-358"></a>0.16557527 ✓ | <a id="leet-mat-transpose-387"></a>0.32755017 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled_optimized | <a id="leet-mat-transpose-329"></a>0.08407569 ✓ | <a id="leet-mat-transpose-359"></a>0.16697907 ✓ | <a id="leet-mat-transpose-388"></a>0.33102536 ✓ |
| out_f32_th | <a id="leet-mat-transpose-330"></a>0.24632931 ✓ | <a id="leet-mat-transpose-360"></a>0.49465632 ✓ | <a id="leet-mat-transpose-389"></a>0.99227643 ✓ |
| out_f32_th_compiled | <a id="leet-mat-transpose-331"></a>0.24452114 ✓ | <a id="leet-mat-transpose-361"></a>0.49463820 ✓ | <a id="leet-mat-transpose-390"></a>0.99217844 ✓ |
| out_f32_diagnonal | — | <a id="leet-mat-transpose-340"></a>0.26617074 ✓ | — |

</details>

<details>
<summary>M=8192, N=1024；M=8192, N=2048；M=8192, N=4096</summary>

| 实现（ms） | M=8192, N=1024 | M=8192, N=2048 | M=8192, N=4096 |
| --- | --- | --- | --- |
| out_original | <a id="leet-mat-transpose-394"></a>0.08466172 失败 | <a id="leet-mat-transpose-423"></a>0.16627026 失败 | <a id="leet-mat-transpose-452"></a>0.32855296 失败 |
| out_f32_col2row | <a id="leet-mat-transpose-395"></a>0.25207758 ✓ | <a id="leet-mat-transpose-424"></a>0.50467086 ✓ | <a id="leet-mat-transpose-453"></a>1.02771664 ✓ |
| out_f32_row2col | <a id="leet-mat-transpose-396"></a>0.18354273 ✓ | <a id="leet-mat-transpose-425"></a>0.39958572 ✓ | <a id="leet-mat-transpose-454"></a>0.82746363 ✓ |
| out_f32_col2row(2d) | <a id="leet-mat-transpose-397"></a>0.12594485 ✓ | <a id="leet-mat-transpose-426"></a>0.26184535 ✓ | <a id="leet-mat-transpose-455"></a>0.52390122 ✓ |
| out_f32_row2col(2d) | <a id="leet-mat-transpose-398"></a>0.12563300 ✓ | <a id="leet-mat-transpose-427"></a>0.25405502 ✓ | <a id="leet-mat-transpose-456"></a>0.53260994 ✓ |
| out_f32x4_col2row | <a id="leet-mat-transpose-399"></a>0.27044630 ✓ | <a id="leet-mat-transpose-428"></a>0.51482177 ✓ | <a id="leet-mat-transpose-457"></a>1.02764344 ✓ |
| out_f32x4_row2col | <a id="leet-mat-transpose-400"></a>0.16568422 ✓ | <a id="leet-mat-transpose-429"></a>0.35543489 ✓ | <a id="leet-mat-transpose-458"></a>0.73395181 ✓ |
| out_f32x4_col2row(2d) | <a id="leet-mat-transpose-401"></a>0.13587356 ✓ | <a id="leet-mat-transpose-430"></a>0.26602769 ✓ | <a id="leet-mat-transpose-459"></a>0.53176832 ✓ |
| out_f32x4_row2col(2d) | <a id="leet-mat-transpose-402"></a>0.08572435 ✓ | <a id="leet-mat-transpose-431"></a>0.16936231 ✓ | <a id="leet-mat-transpose-460"></a>0.33959198 ✓ |
| out_f32x4_shared_col2row(2d) | <a id="leet-mat-transpose-403"></a>0.08661747 ✓ | <a id="leet-mat-transpose-432"></a>0.17157674 ✓ | <a id="leet-mat-transpose-461"></a>0.35376525 ✓ |
| out_f32x4_shared_row2col(2d) | <a id="leet-mat-transpose-404"></a>0.08503509 ✓ | <a id="leet-mat-transpose-433"></a>0.16717434 ✓ | <a id="leet-mat-transpose-462"></a>0.33685756 ✓ |
| out_f32x4_shared_bcf_col2row(2d) | <a id="leet-mat-transpose-405"></a>0.08664989 ✓ | <a id="leet-mat-transpose-434"></a>0.17186403 ✓ | <a id="leet-mat-transpose-463"></a>0.35392237 ✓ |
| out_f32x4_shared_bcf_row2col(2d) | <a id="leet-mat-transpose-406"></a>0.08469391 ✓ | <a id="leet-mat-transpose-435"></a>0.16655135 ✓ | <a id="leet-mat-transpose-464"></a>0.33208728 ✓ |
| out_mat_transpose_cute_col2row_reg | <a id="leet-mat-transpose-407"></a>0.12477684 ✓ | <a id="leet-mat-transpose-436"></a>0.24904299 ✓ | <a id="leet-mat-transpose-465"></a>0.53561139 ✓ |
| out_mat_transpose_cute_row2col_reg | <a id="leet-mat-transpose-408"></a>0.11948586 ✓ | <a id="leet-mat-transpose-437"></a>0.24884462 ✓ | <a id="leet-mat-transpose-466"></a>0.50565004 ✓ |
| out_mat_transpose_cute_col_smem | <a id="leet-mat-transpose-409"></a>0.12046981 ✓ | <a id="leet-mat-transpose-438"></a>0.25050330 ✓ | <a id="leet-mat-transpose-467"></a>0.51027036 ✓ |
| out_mat_transpose_cute_row_smem | <a id="leet-mat-transpose-410"></a>0.11931205 ✓ | <a id="leet-mat-transpose-439"></a>0.24837542 ✓ | <a id="leet-mat-transpose-468"></a>0.50410295 ✓ |
| out_mat_transpose_cute_col_smem_swizzled | <a id="leet-mat-transpose-411"></a>0.11980653 ✓ | <a id="leet-mat-transpose-440"></a>0.25063992 ✓ | <a id="leet-mat-transpose-469"></a>0.50999451 ✓ |
| out_mat_transpose_cute_row_smem_swizzled | <a id="leet-mat-transpose-412"></a>0.11914992 ✓ | <a id="leet-mat-transpose-441"></a>0.24788022 ✓ | <a id="leet-mat-transpose-470"></a>0.50347900 ✓ |
| out_mat_transpose_cute_row_cvectorized | <a id="leet-mat-transpose-413"></a>0.10827446 ✓ | <a id="leet-mat-transpose-442"></a>0.22211933 ✓ | <a id="leet-mat-transpose-471"></a>0.44723439 ✓ |
| out_mat_transpose_cute_row_rvectorized | <a id="leet-mat-transpose-414"></a>0.08326149 ✓ | <a id="leet-mat-transpose-443"></a>0.16454816 ✓ | <a id="leet-mat-transpose-472"></a>0.33080840 ✓ |
| out_mat_transpose_cute_row_cvectorized_swizzled | <a id="leet-mat-transpose-415"></a>0.10820341 ✓ | <a id="leet-mat-transpose-444"></a>0.22272992 ✓ | <a id="leet-mat-transpose-473"></a>0.44853663 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled | <a id="leet-mat-transpose-416"></a>0.08342290 ✓ | <a id="leet-mat-transpose-445"></a>0.16480446 ✓ | <a id="leet-mat-transpose-474"></a>0.33074450 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled_optimized | <a id="leet-mat-transpose-417"></a>0.08371043 ✓ | <a id="leet-mat-transpose-446"></a>0.16556239 ✓ | <a id="leet-mat-transpose-475"></a>0.33293080 ✓ |
| out_f32_th | <a id="leet-mat-transpose-418"></a>0.27149653 ✓ | <a id="leet-mat-transpose-447"></a>0.56485367 ✓ | <a id="leet-mat-transpose-476"></a>1.16223931 ✓ |
| out_f32_th_compiled | <a id="leet-mat-transpose-419"></a>0.27161312 ✓ | <a id="leet-mat-transpose-448"></a>0.56441379 ✓ | <a id="leet-mat-transpose-477"></a>1.16229939 ✓ |

</details>

<details>
<summary>M=8192, N=8192</summary>

| 实现（ms） | M=8192, N=8192 |
| --- | --- |
| out_original | <a id="leet-mat-transpose-481"></a>0.65326476 失败 |
| out_f32_col2row | <a id="leet-mat-transpose-482"></a>2.06266975 ✓ |
| out_f32_row2col | <a id="leet-mat-transpose-483"></a>1.63385463 ✓ |
| out_f32_col2row(2d) | <a id="leet-mat-transpose-484"></a>1.06545210 ✓ |
| out_f32_row2col(2d) | <a id="leet-mat-transpose-485"></a>1.06657267 ✓ |
| out_f32_diagnonal | <a id="leet-mat-transpose-486"></a>1.11862946 ✓ |
| out_f32x4_col2row | <a id="leet-mat-transpose-487"></a>2.06704783 ✓ |
| out_f32x4_row2col | <a id="leet-mat-transpose-488"></a>1.67259908 ✓ |
| out_f32x4_col2row(2d) | <a id="leet-mat-transpose-489"></a>1.06197333 ✓ |
| out_f32x4_row2col(2d) | <a id="leet-mat-transpose-490"></a>0.69753051 ✓ |
| out_f32x4_shared_col2row(2d) | <a id="leet-mat-transpose-491"></a>0.75325727 ✓ |
| out_f32x4_shared_row2col(2d) | <a id="leet-mat-transpose-492"></a>0.66890717 ✓ |
| out_f32x4_shared_bcf_col2row(2d) | <a id="leet-mat-transpose-493"></a>0.75367093 ✓ |
| out_f32x4_shared_bcf_row2col(2d) | <a id="leet-mat-transpose-494"></a>0.66564393 ✓ |
| out_mat_transpose_cute_col2row_reg | <a id="leet-mat-transpose-495"></a>1.04156613 ✓ |
| out_mat_transpose_cute_row2col_reg | <a id="leet-mat-transpose-496"></a>0.98622823 ✓ |
| out_mat_transpose_cute_col_smem | <a id="leet-mat-transpose-497"></a>1.01331401 ✓ |
| out_mat_transpose_cute_row_smem | <a id="leet-mat-transpose-498"></a>0.98386550 ✓ |
| out_mat_transpose_cute_col_smem_swizzled | <a id="leet-mat-transpose-499"></a>1.00588274 ✓ |
| out_mat_transpose_cute_row_smem_swizzled | <a id="leet-mat-transpose-500"></a>0.98301244 ✓ |
| out_mat_transpose_cute_row_cvectorized | <a id="leet-mat-transpose-501"></a>0.90383577 ✓ |
| out_mat_transpose_cute_row_rvectorized | <a id="leet-mat-transpose-502"></a>0.65374827 ✓ |
| out_mat_transpose_cute_row_cvectorized_swizzled | <a id="leet-mat-transpose-503"></a>0.90814710 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled | <a id="leet-mat-transpose-504"></a>0.65394568 ✓ |
| out_mat_transpose_cute_row_rvectorized_swizzled_optimized | <a id="leet-mat-transpose-505"></a>0.65754938 ✓ |
| out_f32_th | <a id="leet-mat-transpose-506"></a>2.29676986 ✓ |
| out_f32_th_compiled | <a id="leet-mat-transpose-507"></a>2.29685950 ✓ |

</details>

<a id="timings-nms"></a>

## nms

保留的框数也由日志给出，timing 只有在输入框数及 keep 结果一致时才可直接对照。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/nms.py#L44-L58) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nms/README.md#L25-L41)

<details>
<summary>nboxes=1024；nboxes=2048；nboxes=4096</summary>

| 实现（ms） | nboxes=1024 | nboxes=2048 | nboxes=4096 |
| --- | --- | --- | --- |
| out_nms | <a id="leet-nms-25"></a>0.26456594；keep=950 | <a id="leet-nms-30"></a>0.47256470；keep=1838 | <a id="leet-nms-35"></a>0.89909315；keep=3598 |
| out_nms_th | <a id="leet-nms-26"></a>0.19218683；keep=950 | <a id="leet-nms-31"></a>0.39437532；keep=1838 | <a id="leet-nms-36"></a>1.03515625；keep=3598 |

</details>

<details>
<summary>nboxes=8192</summary>

| 实现（ms） | nboxes=8192 |
| --- | --- |
| out_nms | <a id="leet-nms-40"></a>1.49935722；keep=7023 |
| out_nms_th | <a id="leet-nms-41"></a>3.39094877；keep=7023 |

</details>

<a id="timings-reduce"></a>

## reduce

先按输入、累加格式和输出区分 f16f16、f16f32 等版本，再比较向量宽度。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.py#L30-L42) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L70-L372)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32f32 | <a id="leet-reduce-70"></a>0.01104856 | <a id="leet-reduce-104"></a>0.01540542 | <a id="leet-reduce-138"></a>0.02775788 |
| out_f32x4f32 | <a id="leet-reduce-71"></a>0.01093769 | <a id="leet-reduce-105"></a>0.01092076 | <a id="leet-reduce-139"></a>0.01103473 |
| out_f32f32_th | <a id="leet-reduce-72"></a>0.01271653 | <a id="leet-reduce-106"></a>0.01292896 | <a id="leet-reduce-140"></a>0.01302052 |
| out_f16f16 | <a id="leet-reduce-74"></a>0.01084900 | <a id="leet-reduce-108"></a>0.01528525 | <a id="leet-reduce-142"></a>0.02747726 |
| out_f16f32 | <a id="leet-reduce-75"></a>0.01082754 | <a id="leet-reduce-109"></a>0.01524353 | <a id="leet-reduce-143"></a>0.02743196 |
| out_f16x2f32 | <a id="leet-reduce-76"></a>0.01104403 | <a id="leet-reduce-110"></a>0.01080871 | <a id="leet-reduce-144"></a>0.01134133 |
| out_f16x2f16 | <a id="leet-reduce-77"></a>0.01104188 | <a id="leet-reduce-111"></a>0.01084566 | <a id="leet-reduce-145"></a>0.01139235 |
| out_f16x8packf16 | <a id="leet-reduce-78"></a>0.01084495 | <a id="leet-reduce-112"></a>0.01090646 | <a id="leet-reduce-146"></a>0.01096582 |
| out_f16x8packf32 | <a id="leet-reduce-79"></a>0.01081753 | <a id="leet-reduce-113"></a>0.01088381 | <a id="leet-reduce-147"></a>0.01099253 |
| out_f16f16_th | <a id="leet-reduce-80"></a>0.01274228 | <a id="leet-reduce-114"></a>0.01281977 | <a id="leet-reduce-148"></a>0.01312995 |
| out_bf16bf16 | <a id="leet-reduce-82"></a>0.01074696 | <a id="leet-reduce-116"></a>0.01571774 | <a id="leet-reduce-150"></a>0.02839518 |
| out_bf16f32 | <a id="leet-reduce-83"></a>0.01436758 | <a id="leet-reduce-117"></a>0.01525044 | <a id="leet-reduce-151"></a>0.02742386 |
| out_bf16x2f32 | <a id="leet-reduce-84"></a>0.01096773 | <a id="leet-reduce-118"></a>0.01076150 | <a id="leet-reduce-152"></a>0.01130605 |
| out_bf16x2bf16 | <a id="leet-reduce-85"></a>0.01102543 | <a id="leet-reduce-119"></a>0.01074433 | <a id="leet-reduce-153"></a>0.01158929 |
| out_bf16x8packf32 | <a id="leet-reduce-86"></a>0.01086307 | <a id="leet-reduce-120"></a>0.01088881 | <a id="leet-reduce-154"></a>0.01100612 |
| out_bf16x8packbf16 | <a id="leet-reduce-87"></a>0.01081562 | <a id="leet-reduce-121"></a>0.01087308 | <a id="leet-reduce-155"></a>0.01092744 |
| out_bf16bf16_th | <a id="leet-reduce-88"></a>0.01267934 | <a id="leet-reduce-122"></a>0.01274490 | <a id="leet-reduce-156"></a>0.01304460 |
| out_f8e4m3f16 | <a id="leet-reduce-90"></a>0.01085925 | <a id="leet-reduce-124"></a>0.01552987 | <a id="leet-reduce-158"></a>0.02810597 |
| out_f8e4m3x16packf16 | <a id="leet-reduce-91"></a>0.01080227 | <a id="leet-reduce-125"></a>0.01084304 | <a id="leet-reduce-159"></a>0.01093888 |
| out_f8e4m3f16_th | <a id="leet-reduce-92"></a>0.01269531 | <a id="leet-reduce-126"></a>0.01291776 | <a id="leet-reduce-160"></a>0.01317239 |
| out_f8e5m2f16 | <a id="leet-reduce-94"></a>0.01083851 | <a id="leet-reduce-128"></a>0.01553226 | <a id="leet-reduce-162"></a>0.02799416 |
| out_f8e5m2x16packf16 | <a id="leet-reduce-95"></a>0.01085329 | <a id="leet-reduce-129"></a>0.01087117 | <a id="leet-reduce-163"></a>0.01095843 |
| out_f8e5m2f16_th | <a id="leet-reduce-96"></a>0.01272225 | <a id="leet-reduce-130"></a>0.01287508 | <a id="leet-reduce-164"></a>0.01320124 |
| out_i8i32 | <a id="leet-reduce-98"></a>0.01100421 | <a id="leet-reduce-132"></a>0.01561451 | <a id="leet-reduce-166"></a>0.02806473 |
| out_i8x16packi32 | <a id="leet-reduce-99"></a>0.01082873 | <a id="leet-reduce-133"></a>0.01086545 | <a id="leet-reduce-167"></a>0.01087379 |
| out_i8i32_th | <a id="leet-reduce-100"></a>0.02053738 | <a id="leet-reduce-134"></a>0.02074814 | <a id="leet-reduce-168"></a>0.03051281 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32f32 | <a id="leet-reduce-172"></a>0.01537204 | <a id="leet-reduce-206"></a>0.02772927 | <a id="leet-reduce-240"></a>0.05256987 |
| out_f32x4f32 | <a id="leet-reduce-173"></a>0.01095867 | <a id="leet-reduce-207"></a>0.01098394 | <a id="leet-reduce-241"></a>0.01848841 |
| out_f32f32_th | <a id="leet-reduce-174"></a>0.01302028 | <a id="leet-reduce-208"></a>0.01311922 | <a id="leet-reduce-242"></a>0.01432800 |
| out_f16f16 | <a id="leet-reduce-176"></a>0.01521087 | <a id="leet-reduce-210"></a>0.02740979 | <a id="leet-reduce-244"></a>0.05197215 |
| out_f16f32 | <a id="leet-reduce-177"></a>0.01520824 | <a id="leet-reduce-211"></a>0.02740788 | <a id="leet-reduce-245"></a>0.05196261 |
| out_f16x2f32 | <a id="leet-reduce-178"></a>0.01098013 | <a id="leet-reduce-212"></a>0.01568246 | <a id="leet-reduce-246"></a>0.01924849 |
| out_f16x2f16 | <a id="leet-reduce-179"></a>0.01096201 | <a id="leet-reduce-213"></a>0.01553798 | <a id="leet-reduce-247"></a>0.01940060 |
| out_f16x8packf16 | <a id="leet-reduce-180"></a>0.01099825 | <a id="leet-reduce-214"></a>0.01100826 | <a id="leet-reduce-248"></a>0.01106429 |
| out_f16x8packf32 | <a id="leet-reduce-181"></a>0.01098967 | <a id="leet-reduce-215"></a>0.01098967 | <a id="leet-reduce-249"></a>0.01104879 |
| out_f16f16_th | <a id="leet-reduce-182"></a>0.01285267 | <a id="leet-reduce-216"></a>0.01318645 | <a id="leet-reduce-250"></a>0.01317596 |
| out_bf16bf16 | <a id="leet-reduce-184"></a>0.01568747 | <a id="leet-reduce-218"></a>0.02837849 | <a id="leet-reduce-252"></a>0.05375409 |
| out_bf16f32 | <a id="leet-reduce-185"></a>0.01521087 | <a id="leet-reduce-219"></a>0.02740622 | <a id="leet-reduce-253"></a>0.05195498 |
| out_bf16x2f32 | <a id="leet-reduce-186"></a>0.01096845 | <a id="leet-reduce-220"></a>0.01556945 | <a id="leet-reduce-254"></a>0.01925349 |
| out_bf16x2bf16 | <a id="leet-reduce-187"></a>0.01101232 | <a id="leet-reduce-221"></a>0.01621652 | <a id="leet-reduce-255"></a>0.01973200 |
| out_bf16x8packf32 | <a id="leet-reduce-188"></a>0.01102495 | <a id="leet-reduce-222"></a>0.01097989 | <a id="leet-reduce-256"></a>0.01107860 |
| out_bf16x8packbf16 | <a id="leet-reduce-189"></a>0.01095581 | <a id="leet-reduce-223"></a>0.01092386 | <a id="leet-reduce-257"></a>0.01107240 |
| out_bf16bf16_th | <a id="leet-reduce-190"></a>0.01276922 | <a id="leet-reduce-224"></a>0.01311040 | <a id="leet-reduce-258"></a>0.01309705 |
| out_f8e4m3f16 | <a id="leet-reduce-192"></a>0.01552343 | <a id="leet-reduce-226"></a>0.02799201 | <a id="leet-reduce-260"></a>0.05309629 |
| out_f8e4m3x16packf16 | <a id="leet-reduce-193"></a>0.01097393 | <a id="leet-reduce-227"></a>0.01099467 | <a id="leet-reduce-261"></a>0.01105237 |
| out_f8e4m3f16_th | <a id="leet-reduce-194"></a>0.01288629 | <a id="leet-reduce-228"></a>0.01320076 | <a id="leet-reduce-262"></a>0.01320648 |
| out_f8e5m2f16 | <a id="leet-reduce-196"></a>0.01552033 | <a id="leet-reduce-230"></a>0.02798295 | <a id="leet-reduce-264"></a>0.05309629 |
| out_f8e5m2x16packf16 | <a id="leet-reduce-197"></a>0.01102161 | <a id="leet-reduce-231"></a>0.01100039 | <a id="leet-reduce-265"></a>0.01108718 |
| out_f8e5m2f16_th | <a id="leet-reduce-198"></a>0.01291919 | <a id="leet-reduce-232"></a>0.01321268 | <a id="leet-reduce-266"></a>0.01320672 |
| out_i8i32 | <a id="leet-reduce-200"></a>0.01552916 | <a id="leet-reduce-234"></a>0.02805424 | <a id="leet-reduce-268"></a>0.05338764 |
| out_i8x16packi32 | <a id="leet-reduce-201"></a>0.01085472 | <a id="leet-reduce-235"></a>0.01092052 | <a id="leet-reduce-269"></a>0.01122260 |
| out_i8i32_th | <a id="leet-reduce-202"></a>0.02085137 | <a id="leet-reduce-236"></a>0.03049159 | <a id="leet-reduce-270"></a>0.05263305 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32f32 | <a id="leet-reduce-274"></a>0.02772665 | <a id="leet-reduce-308"></a>0.05256009 | <a id="leet-reduce-342"></a>0.10227132 |
| out_f32x4f32 | <a id="leet-reduce-275"></a>0.01091909 | <a id="leet-reduce-309"></a>0.01283932 | <a id="leet-reduce-343"></a>0.03361320 |
| out_f32f32_th | <a id="leet-reduce-276"></a>0.01311827 | <a id="leet-reduce-310"></a>0.01435518 | <a id="leet-reduce-344"></a>0.02290916 |
| out_f16f16 | <a id="leet-reduce-278"></a>0.02741575 | <a id="leet-reduce-312"></a>0.05197549 | <a id="leet-reduce-346"></a>0.10097337 |
| out_f16f32 | <a id="leet-reduce-279"></a>0.02740836 | <a id="leet-reduce-313"></a>0.05196571 | <a id="leet-reduce-347"></a>0.10095334 |
| out_f16x2f32 | <a id="leet-reduce-280"></a>0.01125741 | <a id="leet-reduce-314"></a>0.02826214 | <a id="leet-reduce-348"></a>0.03533483 |
| out_f16x2f16 | <a id="leet-reduce-281"></a>0.01131368 | <a id="leet-reduce-315"></a>0.02805209 | <a id="leet-reduce-349"></a>0.03572583 |
| out_f16x8packf16 | <a id="leet-reduce-282"></a>0.01093841 | <a id="leet-reduce-316"></a>0.01094484 | <a id="leet-reduce-350"></a>0.01311255 |
| out_f16x8packf32 | <a id="leet-reduce-283"></a>0.01094270 | <a id="leet-reduce-317"></a>0.01087451 | <a id="leet-reduce-351"></a>0.01308966 |
| out_f16f16_th | <a id="leet-reduce-284"></a>0.01312375 | <a id="leet-reduce-318"></a>0.01319718 | <a id="leet-reduce-352"></a>0.01445580 |
| out_bf16bf16 | <a id="leet-reduce-286"></a>0.02836037 | <a id="leet-reduce-320"></a>0.05375671 | <a id="leet-reduce-354"></a>0.10450244 |
| out_bf16f32 | <a id="leet-reduce-287"></a>0.02740240 | <a id="leet-reduce-321"></a>0.05195117 | <a id="leet-reduce-355"></a>0.10095382 |
| out_bf16x2f32 | <a id="leet-reduce-288"></a>0.01122832 | <a id="leet-reduce-322"></a>0.02807426 | <a id="leet-reduce-356"></a>0.03533602 |
| out_bf16x2bf16 | <a id="leet-reduce-289"></a>0.01150727 | <a id="leet-reduce-323"></a>0.02934122 | <a id="leet-reduce-357"></a>0.03620267 |
| out_bf16x8packf32 | <a id="leet-reduce-290"></a>0.01103187 | <a id="leet-reduce-324"></a>0.01095700 | <a id="leet-reduce-358"></a>0.01310396 |
| out_bf16x8packbf16 | <a id="leet-reduce-291"></a>0.01093888 | <a id="leet-reduce-325"></a>0.01089287 | <a id="leet-reduce-359"></a>0.01368093 |
| out_bf16bf16_th | <a id="leet-reduce-292"></a>0.01303720 | <a id="leet-reduce-326"></a>0.01314187 | <a id="leet-reduce-360"></a>0.01442218 |
| out_f8e4m3f16 | <a id="leet-reduce-294"></a>0.02798390 | <a id="leet-reduce-328"></a>0.05310130 | <a id="leet-reduce-362"></a>0.10321760 |
| out_f8e4m3x16packf16 | <a id="leet-reduce-295"></a>0.01089668 | <a id="leet-reduce-329"></a>0.01106429 | <a id="leet-reduce-363"></a>0.01123261 |
| out_f8e4m3f16_th | <a id="leet-reduce-296"></a>0.01320052 | <a id="leet-reduce-330"></a>0.01334405 | <a id="leet-reduce-364"></a>0.01445007 |
| out_f8e5m2f16 | <a id="leet-reduce-298"></a>0.02799821 | <a id="leet-reduce-332"></a>0.05310130 | <a id="leet-reduce-366"></a>0.10325360 |
| out_f8e5m2x16packf16 | <a id="leet-reduce-299"></a>0.01097918 | <a id="leet-reduce-333"></a>0.01109791 | <a id="leet-reduce-367"></a>0.01119351 |
| out_f8e5m2f16_th | <a id="leet-reduce-300"></a>0.01321816 | <a id="leet-reduce-334"></a>0.01333547 | <a id="leet-reduce-368"></a>0.01442766 |
| out_i8i32 | <a id="leet-reduce-302"></a>0.02805233 | <a id="leet-reduce-336"></a>0.05337167 | <a id="leet-reduce-370"></a>0.10370731 |
| out_i8x16packi32 | <a id="leet-reduce-303"></a>0.01106644 | <a id="leet-reduce-337"></a>0.01122093 | <a id="leet-reduce-371"></a>0.01133108 |
| out_i8i32_th | <a id="leet-reduce-304"></a>0.03049588 | <a id="leet-reduce-338"></a>0.05257368 | <a id="leet-reduce-372"></a>0.36144137 |

</details>

<a id="timings-relu"></a>

## relu

逐形状对照相同精度的标量、向量及 torch 实现。输出只显示少数元素，先复核完整结果与精度，再比较打包宽度。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/relu.py#L32-L56) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/README.md#L29-L133)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-relu-29"></a>0.00527740 | <a id="leet-relu-41"></a>0.00694895 | <a id="leet-relu-53"></a>0.01215029 |
| out_f32x4 | <a id="leet-relu-30"></a>0.00370884 | <a id="leet-relu-42"></a>0.00487852 | <a id="leet-relu-54"></a>0.00853109 |
| out_f32_th | <a id="leet-relu-31"></a>0.00778055 | <a id="leet-relu-43"></a>0.00825715 | <a id="leet-relu-55"></a>0.00838566 |
| out_f16 | <a id="leet-relu-33"></a>0.00498462 | <a id="leet-relu-45"></a>0.00662899 | <a id="leet-relu-57"></a>0.01154637 |
| out_f16x2 | <a id="leet-relu-34"></a>0.00357628 | <a id="leet-relu-46"></a>0.00528407 | <a id="leet-relu-58"></a>0.01020956 |
| out_f16x8 | <a id="leet-relu-35"></a>0.00371480 | <a id="leet-relu-47"></a>0.00506496 | <a id="leet-relu-59"></a>0.01049662 |
| out_f16x8pack | <a id="leet-relu-36"></a>0.00370741 | <a id="leet-relu-48"></a>0.00361753 | <a id="leet-relu-60"></a>0.00484633 |
| out_f16_th | <a id="leet-relu-37"></a>0.00782657 | <a id="leet-relu-49"></a>0.00771737 | <a id="leet-relu-61"></a>0.00788140 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-relu-65"></a>0.00900364 | <a id="leet-relu-77"></a>0.01215339 | <a id="leet-relu-89"></a>0.02253866 |
| out_f32x4 | <a id="leet-relu-66"></a>0.00489092 | <a id="leet-relu-78"></a>0.00813413 | <a id="leet-relu-90"></a>0.01534677 |
| out_f32_th | <a id="leet-relu-67"></a>0.00787544 | <a id="leet-relu-79"></a>0.00860500 | <a id="leet-relu-91"></a>0.04056597 |
| out_f16 | <a id="leet-relu-69"></a>0.00855136 | <a id="leet-relu-81"></a>0.01154780 | <a id="leet-relu-93"></a>0.02144694 |
| out_f16x2 | <a id="leet-relu-70"></a>0.00422597 | <a id="leet-relu-82"></a>0.00901484 | <a id="leet-relu-94"></a>0.01887226 |
| out_f16x8 | <a id="leet-relu-71"></a>0.00462198 | <a id="leet-relu-83"></a>0.00888395 | <a id="leet-relu-95"></a>0.01928806 |
| out_f16x8pack | <a id="leet-relu-72"></a>0.00363016 | <a id="leet-relu-84"></a>0.00487232 | <a id="leet-relu-96"></a>0.00811267 |
| out_f16_th | <a id="leet-relu-73"></a>0.00775146 | <a id="leet-relu-85"></a>0.00787640 | <a id="leet-relu-97"></a>0.01040673 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-relu-101"></a>0.01634669 | <a id="leet-relu-113"></a>0.02254725 | <a id="leet-relu-125"></a>0.18850398 |
| out_f32x4 | <a id="leet-relu-102"></a>0.00815415 | <a id="leet-relu-114"></a>0.01469660 | <a id="leet-relu-126"></a>0.18800068 |
| out_f32_th | <a id="leet-relu-103"></a>0.00910711 | <a id="leet-relu-115"></a>0.03984213 | <a id="leet-relu-127"></a>0.20505428 |
| out_f16 | <a id="leet-relu-105"></a>0.01556730 | <a id="leet-relu-117"></a>0.02126026 | <a id="leet-relu-129"></a>0.04072070 |
| out_f16x2 | <a id="leet-relu-106"></a>0.00694680 | <a id="leet-relu-118"></a>0.01639915 | <a id="leet-relu-130"></a>0.03618884 |
| out_f16x8 | <a id="leet-relu-107"></a>0.00806046 | <a id="leet-relu-119"></a>0.01609683 | <a id="leet-relu-131"></a>0.03668690 |
| out_f16x8pack | <a id="leet-relu-108"></a>0.00490713 | <a id="leet-relu-120"></a>0.00815415 | <a id="leet-relu-132"></a>0.01468301 |
| out_f16_th | <a id="leet-relu-109"></a>0.00785518 | <a id="leet-relu-121"></a>0.01040459 | <a id="leet-relu-133"></a>0.03995824 |

</details>

<a id="timings-rms-norm"></a>

## rms-norm

相同输入精度下，先区分统计量的 f16 或 f32 累加，再看打包读取的收益。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.py#L40-L63) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L31-L96)

<details>
<summary>N=4096, K=512；N=4096, K=1024；N=4096, K=2048</summary>

| 实现（ms） | N=4096, K=512 | N=4096, K=1024 | N=4096, K=2048 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-rms-norm-31"></a>0.01198173 | <a id="leet-rms-norm-46"></a>0.03398657 | — |
| out_f32x4 | <a id="leet-rms-norm-32"></a>0.00517488 | <a id="leet-rms-norm-47"></a>0.00862885 | <a id="leet-rms-norm-61"></a>0.01650691 |
| out_f32_th | <a id="leet-rms-norm-33"></a>0.04351616 | <a id="leet-rms-norm-48"></a>0.04355550 | <a id="leet-rms-norm-62"></a>0.09451318 |
| out_f16f16 | <a id="leet-rms-norm-35"></a>0.01200986 | <a id="leet-rms-norm-50"></a>0.03526235 | — |
| out_f16f32 | <a id="leet-rms-norm-36"></a>0.01180410 | <a id="leet-rms-norm-51"></a>0.03302288 | — |
| out_f16x2f16 | <a id="leet-rms-norm-37"></a>0.00670171 | <a id="leet-rms-norm-52"></a>0.01215649 | <a id="leet-rms-norm-64"></a>0.03497124 |
| out_f16x8f16 | <a id="leet-rms-norm-38"></a>0.00411820 | <a id="leet-rms-norm-53"></a>0.00632071 | <a id="leet-rms-norm-65"></a>0.01254177 |
| out_f16x8f32 | <a id="leet-rms-norm-39"></a>0.00411677 | <a id="leet-rms-norm-54"></a>0.00631690 | <a id="leet-rms-norm-66"></a>0.01253581 |
| out_f16x8packf16 | <a id="leet-rms-norm-40"></a>0.00411630 | <a id="leet-rms-norm-55"></a>0.00528240 | <a id="leet-rms-norm-67"></a>0.00903535 |
| out_f16x8packf32 | <a id="leet-rms-norm-41"></a>0.00399137 | <a id="leet-rms-norm-56"></a>0.00519514 | <a id="leet-rms-norm-68"></a>0.00894380 |
| out_f16_th | <a id="leet-rms-norm-42"></a>0.04383564 | <a id="leet-rms-norm-57"></a>0.04399920 | <a id="leet-rms-norm-69"></a>0.04889655 |

</details>

<details>
<summary>N=4096, K=4096；N=4096, K=8192；N=8192, K=8192</summary>

| 实现（ms） | N=4096, K=4096 | N=4096, K=8192 | N=8192, K=8192 |
| --- | --- | --- | --- |
| out_f32x4 | <a id="leet-rms-norm-73"></a>0.18783689 | — | — |
| out_f32_th | <a id="leet-rms-norm-74"></a>0.52556086 | — | — |
| out_f16x8f16 | <a id="leet-rms-norm-76"></a>0.03605795 | <a id="leet-rms-norm-84"></a>0.19292974 | <a id="leet-rms-norm-92"></a>0.38169765 |
| out_f16x8f32 | <a id="leet-rms-norm-77"></a>0.03605533 | <a id="leet-rms-norm-85"></a>0.19298863 | <a id="leet-rms-norm-93"></a>0.38264203 |
| out_f16x8packf16 | <a id="leet-rms-norm-78"></a>0.01718473 | <a id="leet-rms-norm-86"></a>0.18497562 | <a id="leet-rms-norm-94"></a>0.40794849 |
| out_f16x8packf32 | <a id="leet-rms-norm-79"></a>0.01735568 | <a id="leet-rms-norm-87"></a>0.18479729 | <a id="leet-rms-norm-95"></a>0.40747380 |
| out_f16_th | <a id="leet-rms-norm-80"></a>0.11150384 | <a id="leet-rms-norm-88"></a>0.59557104 | <a id="leet-rms-norm-96"></a>1.35807014 |

</details>

<a id="timings-rope"></a>

## rope

固定 M、N 比较同一个旋转操作的标量与 pack 数据通路。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/rope.py#L32-L55) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L28-L48)

<details>
<summary>M=4096, N=512；M=4096, N=1024；M=8192, N=512</summary>

| 实现（ms） | M=4096, N=512 | M=4096, N=1024 | M=8192, N=512 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-rope-28"></a>0.006247 | <a id="leet-rope-34"></a>0.010335 | <a id="leet-rope-40"></a>0.010288 |
| out_f32x4_pack | <a id="leet-rope-29"></a>0.005484 | <a id="leet-rope-35"></a>0.008714 | <a id="leet-rope-41"></a>0.008750 |
| out_f32_th | <a id="leet-rope-30"></a>0.734866 | <a id="leet-rope-36"></a>1.447463 | <a id="leet-rope-42"></a>1.434934 |

</details>

<details>
<summary>M=8192, N=1024</summary>

| 实现（ms） | M=8192, N=1024 |
| --- | --- |
| out_f32 | <a id="leet-rope-46"></a>0.018394 |
| out_f32x4_pack | <a id="leet-rope-47"></a>0.015330 |
| out_f32_th | <a id="leet-rope-48"></a>2.518094 |

</details>

<a id="timings-sgemv"></a>

## sgemv

脚本分别运行 K=128、16，K=16 的结果只能在自己的输入内比较。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.py#L34-L57) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/README.md#L24-L29)

<details>
<summary>M=1024,N=1,K=128（脚本）；M=1024,N=1,K=16（脚本）</summary>

| 实现（ms） | M=1024,N=1,K=128（脚本） | M=1024,N=1,K=16（脚本） |
| --- | --- | --- |
| out_k32f32 | <a id="leet-sgemv-24"></a>0.00372529 | — |
| out_k128f32x4 | <a id="leet-sgemv-25"></a>0.00376225 | — |
| out_f32_th | <a id="leet-sgemv-26"></a>0.00836253 | <a id="leet-sgemv-29"></a>0.00812173 |
| out_k16f32 | — | <a id="leet-sgemv-28"></a>0.00364780 |

</details>

<a id="timings-sigmoid"></a>

## sigmoid

逐形状对照相同精度的标量、向量及 torch 实现。输出只显示少数元素，先复核完整结果与精度，再比较打包宽度。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/sigmoid.py#L33-L57) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/README.md#L29-L133)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-sigmoid-29"></a>0.00563478 | <a id="leet-sigmoid-41"></a>0.00722098 | <a id="leet-sigmoid-53"></a>0.01265526 |
| out_f32x4 | <a id="leet-sigmoid-30"></a>0.00370646 | <a id="leet-sigmoid-42"></a>0.00494838 | <a id="leet-sigmoid-54"></a>0.00922751 |
| out_f32_th | <a id="leet-sigmoid-31"></a>0.00576425 | <a id="leet-sigmoid-43"></a>0.00566697 | <a id="leet-sigmoid-55"></a>0.00842571 |
| out_f16 | <a id="leet-sigmoid-33"></a>0.00638676 | <a id="leet-sigmoid-45"></a>0.00784016 | <a id="leet-sigmoid-57"></a>0.01393223 |
| out_f16x2 | <a id="leet-sigmoid-34"></a>0.00354910 | <a id="leet-sigmoid-46"></a>0.00748515 | <a id="leet-sigmoid-58"></a>0.01035023 |
| out_f16x8 | <a id="leet-sigmoid-35"></a>0.00367451 | <a id="leet-sigmoid-47"></a>0.00568652 | <a id="leet-sigmoid-59"></a>0.00980020 |
| out_f16x8pack | <a id="leet-sigmoid-36"></a>0.00370884 | <a id="leet-sigmoid-48"></a>0.00422883 | <a id="leet-sigmoid-60"></a>0.00676632 |
| out_f16_th | <a id="leet-sigmoid-37"></a>0.00567985 | <a id="leet-sigmoid-49"></a>0.00566697 | <a id="leet-sigmoid-61"></a>0.00692296 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-sigmoid-65"></a>0.00957298 | <a id="leet-sigmoid-77"></a>0.01265430 | <a id="leet-sigmoid-89"></a>0.02354550 |
| out_f32x4 | <a id="leet-sigmoid-66"></a>0.00495720 | <a id="leet-sigmoid-78"></a>0.00815344 | <a id="leet-sigmoid-90"></a>0.01642895 |
| out_f32_th | <a id="leet-sigmoid-67"></a>0.00566721 | <a id="leet-sigmoid-79"></a>0.00842357 | <a id="leet-sigmoid-91"></a>0.01490569 |
| out_f16 | <a id="leet-sigmoid-69"></a>0.01125717 | <a id="leet-sigmoid-81"></a>0.01393294 | <a id="leet-sigmoid-93"></a>0.02601480 |
| out_f16x2 | <a id="leet-sigmoid-70"></a>0.00592303 | <a id="leet-sigmoid-82"></a>0.01325536 | <a id="leet-sigmoid-94"></a>0.01906967 |
| out_f16x8 | <a id="leet-sigmoid-71"></a>0.00506973 | <a id="leet-sigmoid-83"></a>0.00920200 | <a id="leet-sigmoid-95"></a>0.01742220 |
| out_f16x8pack | <a id="leet-sigmoid-72"></a>0.00419903 | <a id="leet-sigmoid-84"></a>0.00658989 | <a id="leet-sigmoid-96"></a>0.01142383 |
| out_f16_th | <a id="leet-sigmoid-73"></a>0.00567865 | <a id="leet-sigmoid-85"></a>0.00692558 | <a id="leet-sigmoid-97"></a>0.01189470 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-sigmoid-101"></a>0.01741576 | <a id="leet-sigmoid-113"></a>0.02355123 | <a id="leet-sigmoid-125"></a>0.18634176 |
| out_f32x4 | <a id="leet-sigmoid-102"></a>0.00823951 | <a id="leet-sigmoid-114"></a>0.01470804 | <a id="leet-sigmoid-126"></a>0.18633699 |
| out_f32_th | <a id="leet-sigmoid-103"></a>0.00842834 | <a id="leet-sigmoid-115"></a>0.01491427 | <a id="leet-sigmoid-127"></a>0.18860745 |
| out_f16 | <a id="leet-sigmoid-105"></a>0.02083182 | <a id="leet-sigmoid-117"></a>0.02601695 | <a id="leet-sigmoid-129"></a>0.05021238 |
| out_f16x2 | <a id="leet-sigmoid-106"></a>0.00901842 | <a id="leet-sigmoid-118"></a>0.02475381 | <a id="leet-sigmoid-130"></a>0.03640413 |
| out_f16x8 | <a id="leet-sigmoid-107"></a>0.00793672 | <a id="leet-sigmoid-119"></a>0.01649356 | <a id="leet-sigmoid-131"></a>0.03263068 |
| out_f16x8pack | <a id="leet-sigmoid-108"></a>0.00658131 | <a id="leet-sigmoid-120"></a>0.01125836 | <a id="leet-sigmoid-132"></a>0.02065420 |
| out_f16_th | <a id="leet-sigmoid-109"></a>0.00692177 | <a id="leet-sigmoid-121"></a>0.01189661 | <a id="leet-sigmoid-133"></a>0.02181959 |

</details>

<a id="timings-softmax"></a>

## softmax

先匹配按行与全张量的归一化范围，再比较 safe、online、pack 的同形状结果。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.py#L33-L55) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L33-L110)

<details>
<summary>S=4096, H=256；S=4096, H=512；S=4096, H=1024</summary>

| 实现（ms） | S=4096, H=256 | S=4096, H=512 | S=4096, H=1024 |
| --- | --- | --- | --- |
| out_f32(per) | <a id="leet-softmax-33"></a>0.00634432 | <a id="leet-softmax-49"></a>0.01138210 | <a id="leet-softmax-65"></a>0.03188610 |
| out_f32x4(per) | <a id="leet-softmax-34"></a>0.00403881 | <a id="leet-softmax-50"></a>0.00517607 | <a id="leet-softmax-66"></a>0.00862360 |
| out_f32(safe) | <a id="leet-softmax-35"></a>0.00937700 | <a id="leet-softmax-51"></a>0.01829147 | <a id="leet-softmax-67"></a>0.04860401 |
| out_f32(safe+online) | <a id="leet-softmax-36"></a>0.00752211 | <a id="leet-softmax-52"></a>0.01358271 | <a id="leet-softmax-68"></a>0.03682852 |
| out_f32x4(safe+online) | <a id="leet-softmax-37"></a>0.00413895 | <a id="leet-softmax-53"></a>0.00545502 | <a id="leet-softmax-69"></a>0.00926733 |
| out_f32x4(safe) | <a id="leet-softmax-38"></a>0.00422478 | <a id="leet-softmax-54"></a>0.00577927 | <a id="leet-softmax-70"></a>0.01023054 |
| out_f32_th(per) | <a id="leet-softmax-39"></a>0.00657797 | <a id="leet-softmax-55"></a>0.00664234 | <a id="leet-softmax-71"></a>0.01179218 |
| out_f16f32(safe) | <a id="leet-softmax-41"></a>0.00908375 | <a id="leet-softmax-57"></a>0.01775265 | <a id="leet-softmax-73"></a>0.04744530 |
| out_f16x2f32(safe) | <a id="leet-softmax-42"></a>0.00526905 | <a id="leet-softmax-58"></a>0.00919342 | <a id="leet-softmax-74"></a>0.01802206 |
| out_f16x8packf32(safe) | <a id="leet-softmax-43"></a>0.00419140 | <a id="leet-softmax-59"></a>0.00421047 | <a id="leet-softmax-75"></a>0.00607967 |
| out_f16_th(per) | <a id="leet-softmax-44"></a>0.00652790 | <a id="leet-softmax-60"></a>0.00655174 | <a id="leet-softmax-76"></a>0.01050234 |

</details>

<details>
<summary>S=4096, H=2048；S=4096, H=4096；S=4096, H=8192</summary>

| 实现（ms） | S=4096, H=2048 | S=4096, H=4096 | S=4096, H=8192 |
| --- | --- | --- | --- |
| out_f32x4(per) | <a id="leet-softmax-81"></a>0.01597404 | <a id="leet-softmax-93"></a>0.18604755 | — |
| out_f32x4(safe) | <a id="leet-softmax-82"></a>0.02072334 | <a id="leet-softmax-94"></a>0.18649578 | — |
| out_f32x4(safe+online) | <a id="leet-softmax-83"></a>0.01784563 | <a id="leet-softmax-95"></a>0.18569946 | — |
| out_f32_th(per) | <a id="leet-softmax-84"></a>0.06695986 | <a id="leet-softmax-96"></a>0.18718004 | — |
| out_f16x2f32(safe) | <a id="leet-softmax-86"></a>0.04815578 | — | — |
| out_f16x8packf32(safe) | <a id="leet-softmax-87"></a>0.01078129 | <a id="leet-softmax-98"></a>0.02230883 | <a id="leet-softmax-104"></a>0.18989086 |
| out_f16_th(per) | <a id="leet-softmax-88"></a>0.07112741 | <a id="leet-softmax-99"></a>0.08208990 | <a id="leet-softmax-105"></a>0.19092798 |

</details>

<details>
<summary>S=8192, H=8192</summary>

| 实现（ms） | S=8192, H=8192 |
| --- | --- |
| out_f16x8packf32(safe) | <a id="leet-softmax-109"></a>0.40277004 |
| out_f16_th(per) | <a id="leet-softmax-110"></a>0.40700197 |

</details>

<a id="timings-swish"></a>

## swish

逐形状对照相同精度的标量、向量及 torch 实现。输出只显示少数元素，先复核完整结果与精度，再比较打包宽度。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.py#L32-L55) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L29-L133)

<details>
<summary>S=1024, K=1024；S=1024, K=2048；S=1024, K=4096</summary>

| 实现（ms） | S=1024, K=1024 | S=1024, K=2048 | S=1024, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-swish-29"></a>0.01246500 | <a id="leet-swish-41"></a>0.01415992 | <a id="leet-swish-53"></a>0.01959276 |
| out_f32x4 | <a id="leet-swish-30"></a>0.01006508 | <a id="leet-swish-42"></a>0.01159716 | <a id="leet-swish-54"></a>0.01605868 |
| out_f32_th | <a id="leet-swish-31"></a>0.03012419 | <a id="leet-swish-43"></a>0.02964258 | <a id="leet-swish-55"></a>0.03745818 |
| out_f16 | <a id="leet-swish-33"></a>0.01299334 | <a id="leet-swish-45"></a>0.01473880 | <a id="leet-swish-57"></a>0.02078271 |
| out_f16x2 | <a id="leet-swish-34"></a>0.01036119 | <a id="leet-swish-46"></a>0.01404881 | <a id="leet-swish-58"></a>0.01729155 |
| out_f16x8 | <a id="leet-swish-35"></a>0.00979590 | <a id="leet-swish-47"></a>0.01127148 | <a id="leet-swish-59"></a>0.01489425 |
| out_f16x8pack | <a id="leet-swish-36"></a>0.00972557 | <a id="leet-swish-48"></a>0.01101518 | <a id="leet-swish-60"></a>0.01351643 |
| out_f16_th | <a id="leet-swish-37"></a>0.02423882 | <a id="leet-swish-49"></a>0.02657008 | <a id="leet-swish-61"></a>0.03149080 |

</details>

<details>
<summary>S=2048, K=1024；S=2048, K=2048；S=2048, K=4096</summary>

| 实现（ms） | S=2048, K=1024 | S=2048, K=2048 | S=2048, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-swish-65"></a>0.01640201 | <a id="leet-swish-77"></a>0.01957679 | <a id="leet-swish-89"></a>0.03036070 |
| out_f32x4 | <a id="leet-swish-66"></a>0.01180029 | <a id="leet-swish-78"></a>0.01496792 | <a id="leet-swish-90"></a>0.02339220 |
| out_f32_th | <a id="leet-swish-67"></a>0.02952218 | <a id="leet-swish-79"></a>0.03751612 | <a id="leet-swish-91"></a>0.05310464 |
| out_f16 | <a id="leet-swish-69"></a>0.01758027 | <a id="leet-swish-81"></a>0.02085924 | <a id="leet-swish-93"></a>0.03291988 |
| out_f16x2 | <a id="leet-swish-70"></a>0.01236153 | <a id="leet-swish-82"></a>0.01961517 | <a id="leet-swish-94"></a>0.02590466 |
| out_f16x8 | <a id="leet-swish-71"></a>0.01109338 | <a id="leet-swish-83"></a>0.01386237 | <a id="leet-swish-95"></a>0.02027988 |
| out_f16x8pack | <a id="leet-swish-72"></a>0.01091790 | <a id="leet-swish-84"></a>0.01334929 | <a id="leet-swish-96"></a>0.01811814 |
| out_f16_th | <a id="leet-swish-73"></a>0.02657914 | <a id="leet-swish-85"></a>0.03151488 | <a id="leet-swish-97"></a>0.04083204 |

</details>

<details>
<summary>S=4096, K=1024；S=4096, K=2048；S=4096, K=4096</summary>

| 实现（ms） | S=4096, K=1024 | S=4096, K=2048 | S=4096, K=4096 |
| --- | --- | --- | --- |
| out_f32 | <a id="leet-swish-101"></a>0.02427077 | <a id="leet-swish-113"></a>0.03030729 | <a id="leet-swish-125"></a>0.19254756 |
| out_f32x4 | <a id="leet-swish-102"></a>0.01515222 | <a id="leet-swish-114"></a>0.02150083 | <a id="leet-swish-126"></a>0.19258785 |
| out_f32_th | <a id="leet-swish-103"></a>0.03754425 | <a id="leet-swish-115"></a>0.05257607 | <a id="leet-swish-127"></a>0.48660636 |
| out_f16 | <a id="leet-swish-105"></a>0.02679300 | <a id="leet-swish-117"></a>0.03289509 | <a id="leet-swish-129"></a>0.05689216 |
| out_f16x2 | <a id="leet-swish-106"></a>0.01617312 | <a id="leet-swish-118"></a>0.03073120 | <a id="leet-swish-130"></a>0.04335928 |
| out_f16x8 | <a id="leet-swish-107"></a>0.01357770 | <a id="leet-swish-119"></a>0.01862860 | <a id="leet-swish-131"></a>0.03096652 |
| out_f16x8pack | <a id="leet-swish-108"></a>0.01324248 | <a id="leet-swish-120"></a>0.01772857 | <a id="leet-swish-132"></a>0.02706647 |
| out_f16_th | <a id="leet-swish-109"></a>0.03149295 | <a id="leet-swish-121"></a>0.04082441 | <a id="leet-swish-133"></a>0.05971408 |

</details>

<a id="timings-ws-hgemm"></a>

## ws-hgemm

脚本用全 1 的半精度矩阵做 4096³ 乘法。两个实现的三个打印值均为 4096；随机输入误差仍需另测。

[作者计时程序](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/ws_hgemm.py#L40-L63) · [各配置原输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/README.md#L20-L21)

<details>
<summary>M=N=K=4096（脚本）</summary>

| 实现（ms） | M=N=K=4096（脚本） |
| --- | --- |
| out_ws_hgemm_naive_cute | <a id="leet-ws-hgemm-20"></a>3.71974587 |
| out_f16_th | <a id="leet-ws-hgemm-21"></a>5.05561471 |

</details>
