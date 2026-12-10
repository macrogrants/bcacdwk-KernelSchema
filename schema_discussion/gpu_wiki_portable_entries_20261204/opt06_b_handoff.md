# R06 B　整树入口、编程与性能索引

发布候选的根页有四个读法。B300 卡档直接定位 CTA/SM 的 shared 上限，指令直接定位 CREDUX 依赖链及独立发射率，NCU 直接定位 4096³ BF16 热启动的读写字节和时长，编程直接定位 SM103 的 VS16 scale 布局。MI355X 的 160 KB/CU、64 banks，H100 的访存地址分布，以及 L20D 的五窗聚合各有独立入口。根页为 29 行，直接链接全部五个子目录。

本轮写入或更新 22 份索引，包括根、programming 六个目录、profile 八个目录和 examples 七个目录。CUDA C++ 32 篇、CuTe C++ 21 篇、CuTe DSL 13 篇、PTX 8 篇、SASS 4 篇与 Nsight Compute 16 篇均使用冻结 E 号和语义文件名。每个叶目录按技术问题列出全部正文和数据表。54 张 TSV 共 5,958 行，各表紧随所属条目，有单独的可点表名、实际行数和查询示例。NCU 中间层按工具、SM、报告设备和采集版分流，同一采集版的七套周期数据各直达一个真实 case。六个示例子目录列实际收录的 14 个源文件或输入，保留已有的命令、数值与设备条件。[直属节点逐项及渲染标签](opt06_b_tree_index.tsv) · [逐目录核数](opt06_b_directory_counts.tsv) · [改动前后 SHA](opt06_b_changes.tsv)

## 文本、数据和坐标

- CuTe 三份类型选择表中，29 处具名实现带有无技术含义的祖先目录括注。删除 9、2、18 处后，逐文件还原原限定词即可匹配 R05 字节 SHA。E40009 去掉可选的上游仓跳转，保留原数据的作者、年份及本地 MIT 许可。七套 500 个 case 的表格仍可在本地逐案读。其他 B 表与正文按 R05 字节校验。随附许可的 SHA-256 为 `66baa6ffec3b6167d92aa115eceebfbe41afcad0bb7f094d11caf0f7c15ca0e4`。B 的两处外部参考限于原厂 Nsight Compute 报告接口和 PTX 内存一致性规范。[精确变更复核](opt06_b_editorial.tsv) · [全树外部参考](opt06_b_optional_specs.tsv)
- R03 的 B 全量账合入 R05 的 519 条复核。3 个落点实际更换，其余为已有片段的事实核对。最终 B 账有 142 个页入口、59,609 个旧片段，共 59,751 行。与同轮 A 全量账合并，340 个页入口、70,506 个旧片段各唯一。保留去向的落文件和显式锚均在独立导出的 Markdown 渲染中存在，每个移除项有理由。B 全量账已含 R05，不应再重复叠增量。[B 最终映射](opt06_b_mapping.tsv.gz) · [A 最终映射](opt06_a_mapping.tsv.gz) · [A/B 互链](opt06_b_cross_domain.tsv)
- B 交接覆盖的 170 个先前实体与 R05/R04 清单完全吻合。15 份目录入口新建，7 份已有 README 更新。六个叶示例目录在标题后加导航，后面的原运行说明逐字与 R05 匹配。源程序和输入数据的 SHA 未变。[R06 前指纹](opt06_b_before.tsv) · [十处受控字节复核](opt06_b_editorial.tsv)

## 整树离线寻路与运行

把整目录复制到带空格的独立临时路径，以 cmark-gfm 解析全部 Markdown。另用 Mistune 复核 50 份 README 的可见链接、标签、显式锚及表的行宽。50 个目录有 50 份 README，205 个 E 号各有唯一正文。326 个直属目标全部能从相应索引点击，从根只沿目录入口可到全部 327 个文件。1,215 处本地链接（含 A/B 79 次）与 3,022 个显式锚均通过。校验的 A 区 142 个文件与 A 当前 R06 清单一致。[核验器](opt06_b_verify.py) · [核验结果](opt06_b_verified.json)

16 个按读者问题点实际渲染标签的测试包括 B300 的 shared 和热 GEMM、MI355X LDS、H100 PCIe 采集/导入版本、HD192 登记与运行维度、五窗 CSV、CUDA 计时表的非首行、GMMA 条件分支、DSL 流水 phase、PTX 枚举、SASS 偏移与实际源码/输入。具体路由和落点中的回答保存在讨论区。这是有判据的寻路检测，R08 另需盲读者独立回答。[16 道问题与查找路径](opt06_b_routes.tsv)

四个 B 编程/采集示例组各自复制到隔离目录，27 个退出状态及相关输出通过，包含正常输入、无 SDK 情况、错形状或窗口、不同函数、不同 CTA group。CUDA 13.1.115 的离线重组也重现 `first_relative_pc=0xb0`，教学 SASS 摘录逐字相同。读二进制报告需要本机 NCU 的 Python 接口，真机采周期或延迟需要匹配的 GPU。R06 没有重采设备周期。[示例运行输出](opt06_b_examples.log)

## R07 安装输入

全树 `path, bytes, sha256` 清单本身的 SHA-256 为 `e435944949437437727adc20e5766f9b254e2ad612af433ce737bcb251cdc9ac`。本轮只写仓外候选和讨论目录。R07 可在暂存候选与发布目录分别核对相同清单。根四锚为 `by-card`、`by-instruction`、`by-tool`、`by-problem`。[327 文件最终 SHA](opt06_b_tree_sha256.tsv) · [R06 索引生成](opt06_b_build.py) · [94 个问题与条件](opt06_b_entries.txt) · [54 张表的查询条件](opt06_b_tables.txt)
