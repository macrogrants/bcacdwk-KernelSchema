# E50022　比较器、原位输出和浮点容差

先识别真正可见的输出。返回 None 的原位调用要比较被改写的张量；返回 tuple/list 时，逐项核 shape、dtype、别名与数值。以调用前快照独立算基准，防止被测实现改动 oracle 的输入。离散索引、长度和位型用精确比较。

适用条件为 CUDA C++，具体 fixture/contract 的分母、dtype、舍入和返回约定。

<a id="contract"></a>

## 输入和验证

对有限数逐点检查 |got−ref|≤atol+rtol·|ref|，再按实际合同以元素总数作不匹配比例的分母，有相对 L2 门限时另算 ||got−ref||₂/||ref||₂。处理零范数、NaN、Inf 须沿入口定义；分布较稀时少数非零错误会被全张量均值掩盖。

<a id="relative-float"></a>

## 靠近零时绝对误差的比较边界在哪里

CUTLASS relatively_equal_float 先以 a==b 接受精确相等。其余输入中，只要一端为零或 |a|+|b| 小于 nonzero_floor，要求 |a−b| 严格小于 epsilon×nonzero_floor；普通分支则严格小于 epsilon×(|a|+|b|)。epsilon=0.125、floor=1 时，0 与 0.125 恰在边界上，判 false；0 与 0.0625 判 true。

<a id="relative-equality"></a>

## 整数应该沿用浮点误差阈值吗

该头的 bool、uint1b_t、int2b_t 等整数特化直接比较 a==b。传入非零 epsilon 不会让两个不同整数通过。

<a id="detail-4"></a>

## 固定数学常量的位型怎样检查

| 常量 | FP32 | FP64 | FP16 | BF16 | TF32 |
| --- | --- | --- | --- | --- | --- |
| e | 0x402df854 = 2.718281746 | 0x4005bf0a8b145769 = 2.718281828 | 0x4170 | 0x402e | 0x402e0854 |
| four_minus_pi | 0x3f5bc095 = 0.8584073186 | 0x3feb7812aeef4ba0 = 0.8584073464 | 0x3ade | 0x3f5c | 0x3f5bd095 |
| half | 0x3f000000 = 0.5 | 0x3fe0000000000000 = 0.5 | 0x3800 | 0x3f00 | 0x3f001000 |
| half_pi | 0x3fc90fdb = 1.570796371 | 0x3ff921fb54442d18 = 1.570796327 | 0x3e48 | 0x3fc9 | 0x3fc91fdb |
| half_root_two | 0x3f3504f3 = 0.7071067691 | 0x3fe6a09e667f3bcd = 0.7071067812 | 0x39a8 | 0x3f35 | 0x3f3514f3 |
| ln_ln_two | 0xbebba795 = -0.3665129244 | 0xbfd774f29bdd6b9f = -0.3665129206 | 0xb5dd | 0xbebc | 0xbebbb795 |
| ln_two | 0x3f317218 = 0.6931471825 | 0x3fe62e42fefa39ef = 0.6931471806 | 0x398c | 0x3f31 | 0x3f318218 |
| one | 0x3f800000 = 1 | 0x3ff0000000000000 = 1 | 0x3c00 | 0x3f80 | 0x3f801000 |
| pi | 0x40490fdb = 3.141592741 | 0x400921fb54442d18 = 3.141592654 | 0x4248 | 0x4049 | 0x40491fdb |
| pi_minus_three | 0x3e10fdaa = 0.1415926516 | 0x3fc21fb54442d180 = 0.1415926536 | 0x3088 | 0x3e11 | 0x3e110daa |
| root_half_pi | 0x3fa06c99 = 1.253314137 | 0x3ff40d931ff62705 = 1.253314137 | 0x3d03 | 0x3fa0 | 0x3fa07c99 |
| root_ln_four | 0x3f96b55f = 1.177410007 | 0x3ff2d6abe44afc43 = 1.177410023 | 0x3cb6 | 0x3f97 | 0x3f96c55f |
| root_pi | 0x3fe2dfc5 = 1.772453904 | 0x3ffc5bf891b4ef6a = 1.772453851 | 0x3f17 | 0x3fe3 | 0x3fe2efc5 |
| root_two | 0x3fb504f3 = 1.414213538 | 0x3ff6a09e667f3bcd = 1.414213562 | 0x3da8 | 0x3fb5 | 0x3fb514f3 |
| root_two_pi | 0x40206c99 = 2.506628275 | 0x40040d931ff62705 = 2.506628275 | 0x4103 | 0x4020 | 0x40207c99 |
| third | 0x3eaaaaab = 0.3333333433 | 0x3fd5555555555555 = 0.3333333333 | 0x3555 | 0x3eab | 0x3eaabaab |
| two | 0x40000000 = 2 | 0x4000000000000000 = 2 | 0x4000 | 0x4000 | 0x40001000 |
| two_pi | 0x40c90fdb = 6.283185482 | 0x401921fb54442d18 = 6.283185307 | 0x4648 | 0x40c9 | 0x40c91fdb |
| twothirds | 0x3f2aaaab = 0.6666666865 | 0x3fe5555555555555 = 0.6666666667 | 0x3955 | 0x3f2b | 0x3f2abaab |
| zero | 0x0 = 0 | 0x0 = 0 | 0x0 | 0x0 | 0x1000 |

<a id="test-result-vs-setup"></a>

## 这里的“通过”验证了什么

| 要区分的输入 | 验证方式 |
| --- | --- |
| 可选加数 C 缺省、存在但系数为零、与输出 D 别名 | 给 C 初值 1，点积 28，alpha=0.5，并在运算前保存参考输入。历史合同在有加数时写回 15；例 89 缺省 beta=0 时写回 14。16,512 项全 D 检查 |
| 整数索引与浮点输出 | 索引按整数逐项比较；浮点用 oracle 的 atol/rtol 和参考分母，单列 NaN、Inf、近零及未写尾部 |
| 空范围、末端位置或 host/device 双实现 | 分开验证返回的结束迭代器、写入的有效前缀和其后哨兵。移到 GPU 时对齐执行策略和等待点，再读结果 |

<a id="checked-state"></a>

## 运行调用的状态与输出分别怎样检查

若测试只检查 API 返回状态，它只能证实调用满足预期状态码：成功提交后仍须在对应 stream 完成点读回输出，失败用例也应核对是否命中该输入预期的具体错误码。

<a id="detail-7"></a>

把输入从空范围换成超容量范围并记录实际错误码；即使两次返回码相同，也应用非零哨兵核对是否发生了实际写回。

<a id="host-device-result"></a>

## host 与 device 同结果验证到哪一步

在相同输入与执行策略约束下分别取得 host 与 device 输出；将目标 stream 的设备结果拷回后，比整段数组、比单个标量、比返回端点迭代器分别覆盖不同的错误面。

<a id="detail-9"></a>

排序后须同时检查逐元素顺序、等键稳定性（仅对承诺稳定的算法）与输出长度；仅比较 host/device 数组一致只能证明两者在这组输入上相同。

<a id="driver-result"></a>

## 驱动返回 true 时该怎样解释

调整所需 shared memory 后，先核对驱动的 `can_implement`、跳过（skip）逻辑与返回路径（避免把“跳过未运行”误当“校验通过”），再将数值输出与已知可运行配置对照。

<a id="decide-checks"></a>

## 验收比较的是哪一种结果

先判断断言比较的是值、类型、迭代器还是状态，再按对应的等值或容差条件读结果。static_assert 和 CUTE_STATIC_ASSERT 在编译时检查，EXPECT_EQ/ASSERT_EQUAL 对运行时比较对象求值。

## 相关条目

[BF16/FP16 与逐 token/head FP8 FMHA 的可见输出](E50002-fmha-normalization-and-outputs.md) · [BF16 MoE 的分数、舍入与合并](E50004-bf16-moe-routing-and-rounding.md) · [half、BF16 与窄格式的转换边界](E50021-half-conversion-and-rounding.md)
