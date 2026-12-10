# R5 最终验收

两名新读者在各自可读的工作窗完成了设计、交接和诊断。支持的 vector_add 栈随后通过三个 Workflow 起点、旧反馈及冻结材料的 CPU 验收。本轮没有提交 GPU 作业。

| 独立读者 | 从哪里取得依据 | 可核结果 |
| --- | --- | --- |
| A，Design | 从仓根的角色入口找到 GPU Wiki 的选材说明，沿 FA4 dispatch/root 选 E70013 和 L20D 的 E40002，按联合键自行找 fmha_fp8 / case 2。 | 在仓外 root v9 的 REALIZATION.Require 明确独立 K/V 四槽的 full/empty 代际及旧 QK/PV 必须完成的释放。交付完整三节点、说明与 5,441 B 附件。原 Contract 不动。 |
| B，Implement 收件 | 只读 A 的冻结任务、说明、Schema 和去掉发布结果列的一行原始数据。 | n=2,d=0 首次回绕 slot 0，K 等旧 QK、V 等旧 PV，MMA 等本代到齐。独立算出五窗 34368、32320、31904、31360、32000 ns；历史中位 32.000 µs。与固定原表第 24 行完全吻合。 |
| B，Optimize | 先在独立作者窗从 request 找到 manifest、两份普通件及绑定当前候选的反馈。 | 静态 vector_add wrapper 将 n=513 和 1024 提前选作 tiled；决定 repair、required_fix=true，改 wrapper 分界至 1024。当前没有 job、case、实测带宽或速度。另一个 B300 GEMM 单动作可从原计数复算 1307.584 GB/s。 |

历史 FA4 行是 B=8、各 Q 长 1、返回 LSE。当前 B=3、各 Q 长 32，要原地更新 BF16 out 并返回同一对象，按输出及 out_after 两项容差对固定参考核验。CuTe DSL 4.6.1 的实际编译、异步完成、目标正确性及完整调用时间仍须实机/适配环境；此次结构检查和单个四轮样本不能作上述结论。[Design 身份与源料](fit05_a_design.md) · [Optimize 冻结初答](fit05_b1_Optimize初答.md) · [Implement 冻结初答](fit05_b2_FA4收件初答.md)

实际业务 CLI 用预定 writer 和 FakeClient 跑完 Task→D→I→O、已有 Schema→I→O、外部→O₁→新 I→O₂；外部原发表路径消失后仍从已声明快照取材。无资料旧反馈正常完成，错字节报告实际成员。裸 E40002 的 Design 链接闭包展开 385 文件、5,297,874 B，单传给 I 缺相对 TSV；A 的交接只收 1 文件、5,441 B。独立发现并实修三项，重复原件与副本按真正来源分组、O 已审响应改动或删除会在新 I 调 coder 前停止、当前 I 附件被替换时 terminal resume 返回 input_changed。原来失效的七个 CPU 场景已全部复跑通过，两份盲答按原 SHA 保留。实际两个角色的提示也已复读，语言 API 看版本与调用形式，只有比较测量时才要求匹配单位与窗口。[实收、精确路径及修后结果](fit05_b3_实收与复验.md) · [CPU 反例](fit05_b_probe.py)

来源修订后，摘录器记录实际提交与路径。A 用上游、同名 fork、无 origin 核对宿主给出的仓库身份。B 从新交付件及 Design、Implement、Optimize 三个实收副本各自重算五窗；四处均为 5,402 B、SHA-256 `80df1fc6a1c69ec29fcac3eff0b7618ef958cd575c0a1d2ee6f48a9830aeabe7`。新旧件的三个 `original` 标注有变化，逐 launch 原值及中位数相同。此次复验与首次隔离作答分别留档。[来源复验](fit05_a_design.md) · [收件复验](fit05_b3_实收与复验.md)
