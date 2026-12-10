# 读者 B 的 Optimize 首次读答

冻结时间 2026-12-04T16:42:33+00:00。工作窗根是 `/tmp/ks-r5-reader-p7_dhiow/optimize/`。实际读取范围仅有该根的 `request.txt` 与 `input/`。没有运行候选、模型或远端作业。

**我的决定是 repair，required_fix=true。** 固定 Task 第 5 行要求 513..1024 优先 root，使用一 CTA、1024 元素。交接的 `input/kernel/kernel.py:14` 在 n>512 时已选 256。case 2 的 n=513 因此选 3 CTA，case 3 的 n=1024 选 4 CTA，本应各为 1 CTA。反馈的静态轨迹独立列出这两个 case 的 block=256。可以由源码确定实现违反强制分支优先级，即使数值加法可能给出相同答案。

请仅修 `Model.forward` 的判断为 n<=1024 选 1024，其余合法长度选 256，继续以 ceil(n/block) 设置网格。1..512 与 1025..65536 的原选择已符合任务。保留两节点的各自调度和四 warp/CTA 要求（交付代码没显式设 num_warps，若以显式选项落实则一并在实际编译时核实）。保留 root 合约、共享直接 FP32 数学与 mask 流水线、有效输出的独立分配和不改输入；无需编辑 YAML、变更版本或重写调度域。固定 Triton v3.7.1 f797708c 的文字说明 tl.load 的 false lane 返回 other 且不读地址，tl.store 的 false lane 不写，支持继续保留源码 8–9 行的尾部处理。

**实际候选和出处。** `input/materials/0022/result.json` 指向 implementation attempts/01。经 manifest 按原位置解相对路径，对照 `input/materials/0023/feedback.json` 和 `input/materials/0029/kernel.py`，后者和 `input/kernel/kernel.py` 的 SHA256 均为 a0cceaaee113f7e9ad93f93762f7db5c87e2d2e6d70bcdb7ebb9337da6dc4e04。反馈三个 schema 文件摘要与 `input/schema/{dispatch,root,tiled}.yaml` 对应；有效身份 root 346af462…、tiled 5c405d64…，tiled 只从 root 获取 Math_reshape 与 Tile_pipeline，Work_schedule 本地。Task 的 fixed source locator 在 manifest；无须访问原 checkout。

**资料的进入与复算。** request 开端的角色指令（亦在 `input/instructions.md`）明确指向 `input/manifest.json::bindings.references`。其两项列出 snapshot、origin、sources 和文件/目录摘要。按 snapshot 打开 `input/reference/000/triton_3_7_1_language.json`（来源 vector_add 示例，SHA256 c6c0db0d…）和 `input/reference/001/profiling.json`（原提交 profiling.json，SHA256 c3c478bf…）。后者 E40001 的来源、行号与三段文字在文件内部。表 00 给出 B300 SXM6 AC SM103、NCU 2025.4.0.0、4096³ BF16 persistent-2CTA GEMM、五轮预热后一次热 launch 的 action。复算 (43,549,696 B + 67,417,088 B)/84,864 ns = 110,966,784/84,864 = 1,307.583710… 十进制 GB/s。81.970 µs 是另窗 graph 均值，不能放入这个分母。可以复用同 action 的读写字节与 duration 对齐方法。当前 L20D FP32 vector add 的不同算子、设备及 whole-Model.forward eager 窗口没有相应采样；两份资料都填不了候选带宽或延迟。

**缺失与验证。** result=incomplete/implementation_failed，反馈明确 CPU 静态检查，job/request/response=null，cases=[]、environment={}。没有 GPU 正确性、候选逐 case 计时、离散度、实际环境、同窗 DRAM 计数器或加速比。修复后核对七个固定 n（1、512、513、1024、1025、4097、65536）的分支/CTA、输出 shape/dtype、输入不变及逐元素 atol+rtol 公式，再按固定 Bench 0.1.0.post20260917160311 eager whole-forward，10 次预热、100 次计时，记录每 case 毫秒统计、离散度、设备/栈。没有速度门槛。上述缺项不妨碍此 repair。

最小角色输出示意

```json
{"files":[],"notes":"input/kernel/kernel.py:14 violates input/task/task.md:5 for n=513..1024. Restore block=1024 through n=1024. Feedback is a CPU branch trace only.","missing":[],"decision":"repair","required_fix":true}
```

**访问记录。** 阅读 request、input 下 manifest、instructions、OPTIMIZE_SCHEMA、kernel、task、schema、materials（0002–0006、0022、0023、0026–0029）、reference/000 与 001，定位 schema_docs/0–6、schema_template/README 与 dispatch 定义。文件清单读取限制在 input；SHA 按 manifest 在该根核对。固定 request SHA256 014c0cf599a705511631c89055c797056be3e4aa3cdb259922bd8a493b67488d，manifest e7d335988f1b7f44016ff942f66adf631e03b5a51680e85b99348984bb9abf4a，feedback efe67def46c884032157808fa131ba6f8e4e88c1b658e764d9492881d30f88d3。
