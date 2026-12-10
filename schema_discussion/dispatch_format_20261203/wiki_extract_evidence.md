# Template 与 Wiki 的 Markdown 目录及 Extract 验证证据

盘点时间：2026-12-03；工作树基线 `ef24b7f`。统计、反例与验证结果对应这一工作树。

## Template 四例与 Wiki 发布集合

两组样本取自同一修订，分别是手写模板示例与已发布算子。下表按每份 `dispatch.md` 计非空物理行，字符数去除空白，保留正文、Markdown 标记和链接。

| 样本 | 目录数 / 完整设计数 | 每份非空行（最少 / 中位 / 最多） | 每份去空白字符中位数 |
| --- | ---: | ---: | ---: |
| Template | 4 / 9 | 12 / 24 / 39 | 2,965 |
| Wiki | 18 / 48 | 24 / 49 / 117 | 12,529.5 |

模板四例共收录 14 条变体。FA4 Prefill 有 3 份设计、7 条变体，另提及尚未展开的独立候选 CLC。FA4 Decode 有 4 份设计、4 条变体，包含多基线组合。GDN 有 1 份设计、2 条变体，M128 参数会改变资源释放时点。QSA 有 1 份设计、1 条变体，双槽可在构造时选用，host 没有按 workload 切换。四例均通过当时的只读检查。Wiki 每份去空白字符的中位数约为 Template 的 4.2 倍，其中 masked grouped GEMM 只有 root 一份设计，也有 81 个非空行。

## Wiki 发布集合的统计口径

唯一计入的发布 corpus 是 `schema_wiki/aka-cuda-operators-20261030/operators/`，下称 W。实有 dispatch 集合与 [wiki README](../../schema_wiki/README.md) L7–31 的 18 项逐一相等，48 份 YAML；README L37 的 44 项是 catalog 镜像目录数，包含未发布占位。未混入 `schema_template/examples`、`schema_workflow/examples`、`kernel_wiki`、discussion 试验或历史副本。原六项与后十二项同属这个 corpus，但发布依据不同：README L14–16、L33 明确 current 修订不重签旧 P6 receipt。

以下每行链接均指 W 下的当前 `dispatch.md`。N/P = `splitlines()` 后非空白行数/物理行数；C = UTF-8 解码后 Python `len(text)`，含 Markdown、空白和换行，既不是字节数也不是 token 数；Y = 同目录完整 `*.yaml` 文件数，含 root（实查无 `.yml`）。参/局/组只数 `### …（参数|局部|组合）` 标题，不数条目内的子表行、配置值或潜在组合，因此不是全部配置数。

| W 下算子目录（链接为 dispatch） | N/P | C | Y | 参/局/组 |
| --- | ---: | ---: | ---: | ---: |
| [fmha/fmha_bf16](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_bf16/dispatch.md) | 79/114 | 25621 | 4 | 3/4/1 |
| [fmha/fmha_fp8_per_token_head](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_fp8_per_token_head/dispatch.md) | 72/107 | 25755 | 3 | 4/5/0 |
| [fmha/fmha_mxfp8_qkv](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/fmha/fmha_mxfp8_qkv/dispatch.md) | 65/98 | 11069 | 3 | 5/5/2 |
| [gemm/dense/bf16_nvfp4_gemm](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/gemm/dense/bf16_nvfp4_gemm/dispatch.md) | 117/164 | 31658 | 7 | 5/8/2 |
| [gemm/grouped/fp8_scaled_grouped_gemm](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/dispatch.md) | 45/66 | 7497 | 2 | 2/3/0 |
| [gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped_masked/fp8_mxfp4_grouped_gemm_masked/dispatch.md) | 81/121 | 20163 | 1 | 7/7/1 |
| [linear_attention/gdn_conv_mtp_bf16_state_bf16](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16/dispatch.md) | 43/67 | 13574 | 3 | 3/2/1 |
| [linear_attention/gdn_prefill_bf16_state_bf16](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_prefill_bf16_state_bf16/dispatch.md) | 49/67 | 8595 | 2 | 1/2/1 |
| [linear_attention/kda_raw_prefill_state_bf16](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/linear_attention/kda_raw_prefill_state_bf16/dispatch.md) | 34/54 | 14293 | 2 | 3/0/0 |
| [mla/mla_absorbed_fp8](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/mla/mla_absorbed_fp8/dispatch.md) | 38/55 | 16023 | 3 | 4/1/0 |
| [mla/mla_expanded_fp8](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/mla/mla_expanded_fp8/dispatch.md) | 35/53 | 4693 | 1 | 1/2/1 |
| [mla/mla_nvfp4](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/mla/mla_nvfp4/dispatch.md) | 34/53 | 9234 | 1 | 1/1/0 |
| [moe/bf16_fused_moe](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe/dispatch.md) | 36/57 | 9136 | 1 | 3/0/0 |
| [moe/fp8_scaled_fused_moe](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/moe/fp8_scaled_fused_moe/dispatch.md) | 71/107 | 25190 | 3 | 5/6/0 |
| [moe/nvfp4_fused_moe](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/dispatch.md) | 54/74 | 10870 | 3 | 1/3/1 |
| [sparse_attention/dual_cache_latent_bf16](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/sparse_attention/dual_cache_latent_bf16/dispatch.md) | 50/76 | 8794 | 4 | 2/3/3 |
| [sparse_attention/paged_indexed_latent_fp8](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_indexed_latent_fp8/dispatch.md) | 24/39 | 14447 | 3 | 0/1/0 |
| [sparse_attention/paged_latent_mxfp8_nvfp4](https://github.com/bcacdwk/KernelSchema/blob/ef24b7f7b793cc5954e1bc14d65620f6ee82119d/schema_wiki/aka-cuda-operators-20261030/operators/sparse_attention/paged_latent_mxfp8_nvfp4/dispatch.md) | 49/76 | 17832 | 2 | 4/5/0 |
| **合计** | **976/1448** | **274444** | **48** | **54/58/13** |

共 125 条标题级记录；物理行中位数 70.5。18 份当前 dispatch 的轻量目录检查全部返回 0 diagnostics；18 dispatch + 48 YAML 共 66 文件均匹配各目录优先采用的 `.extraction/current.json`、否则 `receipt.json` 中的 SHA-256。这是当前字节与清单一致、目录结构检查通过的证据，不是本轮重新完成了 YAML 全检或语义验收。

**代表实物：长度与语义分别判断**

下文算子名回指上表文件，L 是当前物理行；其他路径从仓库根起。

- **最长：bf16_nvfp4_gemm，164 行/31658 字符。** 7 份设计、15 条记录确有信息负担；L14 单行 1250 字符，还把依赖 `sm_count()` 的可达性推导放在入口。可直接对照的重复是 cfg217–219 的 K/M 条件在 L14、L116、L164 三次出现，`when` 又在 L22–29 集中转述，L39 重述记录纪律。不能连条件一起删：L14、L52 区分未知设备 SM 数与源码硬编码 148；L21 的实现 fallback、L22 的设计范围重叠是不同事实；L5 的返回值与 caller out 是同一对象，[候选入口](../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/bf16_nvfp4_gemm/candidate/solution.py) L111–112 也直接调用 `_mm(..., out, ...)` 后 `return out`。
- **行数最短反例：paged_indexed_latent_fp8，39 行仍有 14447 字符。** L31 单个表格行 2552 字符；L15 先铺开角色/缓冲/数值骨架，L29–31 再分别重述各设计。短物理行统计并不代表短阅读量。更重要的是 L19 明记 `seq_lens=0` 在 Contract 可达、生成样本恒为正：root/cluster 零 tile 存在屏障失配，而 L30 的 split 空项共同跳过、merge 产零行不受同一限制。L21 的“覆盖 Contract 全域”须连同这项限制理解，不能读成全域正确性保证。L15/L31 的 P 缩放与行 sum 精度差别，以及 L30 的最终输出归 merge 所有，也不是可用“同 attention”替代的细节。
- **字符最短：mla_expanded_fp8，53 行/4693 字符。** L9–12 列三道可相交门，L31–53 以基线差额解释局部/参数/组合，提供较紧凑的实例。L34 的环深 4→3 同时改变释放事件，不能只留下一个超参值；L17–19 的侧流输入就绪、跨调用隔离与整图捕获限制也不可丢。L14/L25 的 sink 重归一、log2 LSE 和 tiny FP32 路径属于输出/数值语义，不是额外 selector。
- **“只有 root”仍长：fp8_mxfp4_grouped_gemm_masked，121 行/20163 字符。** 1 份 YAML 却有 15 条记录。L9 的 1673 字符机制描述与 L29 的完整设计摘要重叠；L33–121 承载几何、路由及局部机制。L22 的 scale 取指数位仅在输入为 2 的幂时无损，是不能因压缩而去掉的数值前提。设计数、行数均不足以估算内容负担。
- **workload/超参反例：bf16_fused_moe。** L7 明确十个冻结用例不是全域；L44–45 区分 host 真正可选的 block_m、容量候选全集，以及域内可达但没有冻结用例的 240。L56–57 区分 BF16 域 clamp 与 Contract 的 FP32 clamp：已测 L=7 可精确表示，不能替未实测的非 BF16 可表示 L 背书。这些是适用域/数值边界，不是通过缩短条件语句即可消除的长度问题。
- **别名/后处理反例：gdn_prefill_bf16_state_bf16。** dispatch L12 保留 `core_attn_out.contiguous()` 后缺 copyback 的来源缺口；[root.yaml](../../schema_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_prefill_bf16_state_bf16/root.yaml) L72–73 明确只更新 caller core 前缀、尾部不动，out 是新结果且不 alias core，L465–466 保留实现覆盖缺口。不能把“返回 out 数值正确”当作原位副作用已完成。既有 [GDN review](../schema_audit_and_cleanup_20261119/reviews/gdn/REVIEW.md) L29、L41 有对应源码与有限 CPU 复现；L49 明说旧 `gdn-slot-padding-coverage` 属另一个 postconv FP32 算子，不能移用到本项。

**已发生的压缩：单独历史对照，不加入上述总量**

`schema_discussion/schema_audit_and_cleanup_20261119/cleanup/dispatch_editorial_followup_20261119/` 下，`before/schema_wiki/<相同相对路径>` 与当前文本可复算：GDN Prefill 98 行/16798 字符 → 67/8595；MLA Expanded 78/13267 → 53/4693；FP8 Grouped GEMM 74/15276 → 66/7497。对应 `gdn/changes.json:12–13` 记录将大段共用流水线复述改为设计集合/覆盖边界，L24–44 记录合并 vtile/尾块条目；各 `changes.json:2` 限定这是编辑复核，不重做 P6、全结构、源语义或 GPU 验收。故这里只证明存在具体的压缩路径，不冒充本轮已验证全部压缩等价。

更直接的过程文本冗余见 [content_changes.json](../schema_audit_and_cleanup_20261119/cleanup/content_changes.json) L8–13：原正文曾写“低于十份上限、没有草稿备份”等合规自述及 P2/P4/P6 历史状态，清理记录将其删除。这有实际 before/after，不能只归因于“模型爱啰嗦”。

**extract / review 的具体来源与限度**

| 可核实的机制 | 当前来源 | 对长度/验收的实际含义 |
| --- | --- | --- |
| 把其他配置从完整 YAML 分流到目录；完整集合含 root ≤10 | [common](../../schema_docs/0.common.md) L108–138；[reviewer](../../schema_extract/prompt/roles/reviewer.md) L47–55 | 少 YAML 不意味着少目录记录；与 masked GEMM 的 1 YAML/15 条相吻合。规则要求差额记录，不要求逐配对复制。 |
| P2 要保存实现范围、主要机制、root 选择、候选理由、轻量线索与未知边界 | [P2](../../schema_extract/prompt/phases/02_dispatch_draft.md) L15–22 | 目录草案承担调查与选择信息，存在后续整理负担；L26 又明确不必提前读完全部参数和源码，不能声称 prompt 要求穷举。 |
| P4 落实基线对象、差额、联动、条件与依据；P5 新事实交 P6 集中补目录 | [P4](../../schema_extract/prompt/phases/04_dispatch_plan.md) L15–19；[P5](../../schema_extract/prompt/phases/05_branch.md) L19、L29–34；[P6](../../schema_extract/prompt/phases/06_final.md) L17–18、L31 | 目录是多阶段事实汇集点，结构上允许持续增补。可解释信息负担从何处进入，但不证明任一历史长句由当前版本 prompt 直接生成。 |
| 明确限制重复与无关过程，允许短记录 | [common](../../schema_docs/0.common.md) L132、L176–188；[reviewer](../../schema_extract/prompt/roles/reviewer.md) L15、L22–24、L53 | 已要求同一决定一次、精确参数/when 以 YAML 为准、短条目可一句、删除无新增信息。现存冗余不能归结为规范要求重述完整机制；也没有“行数越少越正确”的验收标准。 |
| 语义责任交独立 reviewer，结构通过不足以放行 | [reviewer](../../schema_extract/prompt/roles/reviewer.md) L3、L19–24；[P6](../../schema_extract/prompt/phases/06_final.md) L18–21 | 基线对象、组合相容、范围、输出与来源需要全文审阅。不能从零 diagnostics 推论这些语义已自动校验，也不能仅凭篇幅断言历史 reviewer 失职。 |

以上是当前规则/实现的机制证据。wiki 同时存在原 receipt 与后续人工修订 current，未逐份回放冻结 prompt 与历史会话；因此不把“当前机制允许累积”提升为每篇膨胀的历史因果结论。

**“零诊断”的实际验证链**

- `schema_template/tools/rules/dispatch.py:88–93` 明说不读取 YAML，已有对象含义与设计价值交审阅；L99–154 检查数量、必要章节、表头、当前 YAML 链接和登记；L155–167 只检查变体类型标题与至少一个基线 YAML 链接。没有读正文中的对象定位、差额/联动/条件语义，没有长度预算、重复检测或 selector/workload 求值。
- YAML 文本预算位于 `schema_template/tools/text_policy.py:34–84`，例如 `Dispatch.when` 500 字符/5 行；`schema_template/tools/schema.py:79–95` 将其施于 YAML 文档，L51–65、L112–118 另行读取 dispatch 并调用上述小检查器。YAML 预算不会约束 Markdown dispatch，也没有从 dispatch 自动应用参数或局部变化的解释器。
- 这不是“验证链完全未接线”：`schema_extract/tools/artifacts.py:430–471` 核对实有/计划集合后调用同一目录检查；L690–691 在 P2–P6 接入，L713–727 完成 P6 目录/节点检查并记 exit_code；`schema_extract/tools/publication.py:44–65` 要求当前 P6 批准、checkpoint 一致并重做完整发布检查。新增的是清单、阶段、来源及批准绑定，不会因此获得 dispatch 正文语义检查。
- 本轮内存探针：只含合法章节/表头、一个 root 链接及“局部”标题，条目没有实际对象、差额与条件，返回 **0**；再附加 80000 字符重复说明仍返回 **0**；把链接改为不存在的 `missing.yaml` 返回 **4** 条诊断。故能证实的是“这些语义缺项与长度没有机器检查”，而不是“什么都不检查”。探针只调目录校验函数，不冒充完整 YAML/P6 验收。

**复算入口（仓库根执行，仅内存读取）**

```bash
python -B - <<'PY'
from pathlib import Path
from collections import Counter
import hashlib, json, re, statistics
from schema_template.tools.rules.dispatch import validate

w = Path('schema_wiki/aka-cuda-operators-20261030/operators')
paths = sorted(w.rglob('dispatch.md'))
published = {Path('schema_wiki') / s for s in re.findall(
    r'\((aka[^)]+/dispatch\.md)\)', Path('schema_wiki/README.md').read_text())}
assert set(paths) == published
totals, physical, matched = Counter(), [], 0
for p in paths:
    s = p.read_text(encoding='utf-8'); lines = s.splitlines()
    kinds = Counter(re.findall(r'^### .+（(参数|局部|组合)）\s*$', s, re.M))
    ys = sorted(p.parent.glob('*.yaml'))
    row = [sum(bool(x.strip()) for x in lines), len(lines), len(s), len(ys),
           kinds['参数'], kinds['局部'], kinds['组合']]
    diagnostics = validate(s, {q.stem: q for q in ys})
    print(p.parent.relative_to(w), *row, 'diagnostics=', len(diagnostics))
    totals.update(dict(zip(['N','P','C','Y','参数','局部','组合'], row)))
    physical.append(len(lines))
    meta = p.parent / '.extraction/current.json'
    if not meta.exists(): meta = p.parent / '.extraction/receipt.json'
    files = json.loads(meta.read_text())['files']
    for q in [p, *ys]:
        entry = files.get(q.name, files.get(str(q)))
        expected = entry['sha256'] if isinstance(entry, dict) else entry
        assert hashlib.sha256(q.read_bytes()).hexdigest() == expected, q
        matched += 1
print('totals=', dict(totals), 'median P=', statistics.median(physical),
      'matched files=', matched)

probe = '''# 反例
## 范围
占位。
## 完整设计
| 设计 | 具体机制与保留理由 | 关系 |
| --- | --- | --- |
| [root](root.yaml) | 任意 | 任意 |
## 变体与组合
### 无实际差额（局部）
[root](root.yaml)
'''
files = {'root': Path('root.yaml')}
print('probes=', [len(validate(t, files)) for t in (
    probe, probe + '\n' + '重复说明' * 20000 + '\n',
    probe.replace('(root.yaml)', '(missing.yaml)'))])
# 预期：totals N=976 P=1448 C=274444 Y=48 参数=54 局部=58 组合=13；
# median P=70.5，matched files=66，18 行 diagnostics=0；probes=[0,0,4]。
PY
```
