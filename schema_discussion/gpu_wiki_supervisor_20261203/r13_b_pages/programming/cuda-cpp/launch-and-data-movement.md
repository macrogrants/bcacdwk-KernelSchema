# CUDA 的数据路径、启动配置与验收

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="copy"></a>

## 向量化访问究竟要对齐什么

一个 128-bit cp.async 搬八个 bf16。除了第一条源地址，还要检查相邻线程的访问宽度、shared 下一行的 stride 和尾部。旧 SM120 GDN 示例的 stride 为 130 个 bf16，每行前进 260 B，破坏下一行所需的 16 B 对齐。TMA 的 tensor map 则核类型、维度、byte stride、box 和原语版本。

<a id="types"></a>

## 输入、累加、回写的精度分别是谁定的

以实际参数和消费端定解码方式。FP4 payload 的存储宽度可相同，scale 却可能是逻辑 FP32 powers of two、packed UE8M0 或 UE4M3。输入转换、累加器、epilogue 缩放、最后 cast 按运算顺序测试。

<a id="geometry"></a>

## grid、block 和 cluster 怎样对应工作量

核绑定到实际 kernel 的 launch 配置、每 CTA 处理的 tile、尾块谓词及 cluster 维度。小 grid 在只量一或两个 SM 的探针有意如此；对完整算子要另外评估剩余波次与各组行数。

<a id="synchronization"></a>

## 异步错误和数据可见性在哪里查

CTA 会合、warp 掩码和 stream event 分属不同范围。核调用返回及后续同步的异步错误，再看生产者完成、消费者何时读以及 buffer 何时允许覆盖。跨 stream 的事件依赖要对上实际 record 和 wait。

<a id="resources"></a>

## 资源是设备上限还是这个 kernel 的请求

cudaFuncSetAttribute 挂在具体函数。CTA 申请的 SMEM、workspace 和 register allocation 是不同字段。先查目标实例上限，再用同函数属性和原 launch 验证 residency，软件模型的拒绝仍需原错误码确认。

<a id="dispatch"></a>

## 怎样识别实际后端

从 forward 或导入的实际 callable 追到 native binding、构建参数、运行门禁与被选函数。一个 header 中有若干 specialization，运行条件或 NCU 窗才能确定哪支被测。

<a id="validation"></a>

## 怎样发现只在尾块出错的实现

按调用合同比较可观察输出，含写回 D、LSE 或持久 state。零长度分段、末块谓词、最后一组 scale、别名和 graph replay 的输出覆盖是不同条件。缓存中有 reference 哈希只说明已有基准数据；还要核候选树、执行模式及 compare 成功的范围。

编辑原证索引。[r11_a_operator_paths.tsv](../../../r11_a_operator_paths.tsv) · [r11_a_source_facts.tsv.gz](../../../r11_a_source_facts.tsv.gz)
