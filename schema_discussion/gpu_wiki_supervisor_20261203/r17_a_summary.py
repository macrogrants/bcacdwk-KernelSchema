from r17_a_edit import *
def main():
    sizes=list(rows('r17_a_reader_size.tsv'));pc=list(rows('r17_a_position_counts.tsv'));render=next(rows('r17_a_final_render.tsv'));pub=list(rows('r17_a_section_pages.tsv'));amp=list(rows('r17_a_anchor_map.tsv.gz'))
    orig=baseline();nsize=sum(int(x['new_bytes']) for x in sizes);osize=sum(int(x['old_bytes']) for x in sizes);vis=sum(int(x['new_visible_nonspace']) for x in sizes);ovis=sum(int(x['old_visible_nonspace']) for x in sizes)
    r18='r17_a_r18_question_sources.tsv'
    nre=sum(int(x['references']) for x in pc);nm=sum(r['r16']!=r['r17'] for r in amp);rr=dict((r['change'],r['count']) for r in rows('r17_a_edit_counts.tsv'))
    manifests=['r17_a_r16_input.tar.gz','r17_a_section_pages.tsv','r17_a_final_pages.tsv','r17_a_anchor_map.tsv.gz','r17_a_coordinates.tsv.gz','r17_a_physical_positions.tsv.gz','r17_a_model_field_sources.tsv.gz','r17_a_original_paper_cells.tsv','r17_a_author_queries.tsv','r17_a_ath_rechecks.tsv','r17_a_new_external_locators.tsv','r17_a_external_balance.tsv','r17_a_old_external_replacements.tsv',r18]
    pair=''
    if (D/'r17_a_final_pair.tsv').is_file():
        paired=next(rows('r17_a_final_pair.tsv'))
        pair='双方逐页校对了 '+paired['A_pages']+' 个 A 页和 '+paired['B_and_root_pages']+' 个 B/首页文件，两套原字节指纹与本次渲染完全一致。按 path、sha256 两列排序的全树清单为 `'+paired['canonical_tsv_sha256']+'`。[双稿逐页核对](r17_a_final_pair.tsv) · [全树路径和 SHA](r17_a_final_path_sha256.tsv) '
        manifests+=['r17_a_final_pair.tsv','r17_a_final_path_sha256.tsv']
    write('r17_a_release_sha256.tsv','file bytes sha256',((f,(D/f).stat().st_size,digest((D/f).read_bytes())) for f in manifests))
    kept=sum(r['page'] in orig and digest(orig[r['page']].encode())==r['sha256'] for r in pub);card=next(r for r in pub if r['page']==B300)
    h=digest((D/'r17_a_section_pages.tsv').read_bytes());hp=digest((D/'r17_a_final_pages.tsv').read_bytes())
    dst=D/'r17_a.md';dst.write_text(f"""# R17 A · 硬件与微基准

A 区现有 21 份单型号卡档、176 份微基准。R16 的 193 页中，{len(orig)-kept} 页改写，{kept} 页沿用。新增四页分别回答 B300 的设备属性与准入、时钟与 SM 规模、内存与互联路径、Tensor 与两 SM 模型。A 区 Markdown 从 {osize:,} 降至 {nsize:,} 字节。渲染后可见的非空白字符从 {ovis:,} 降至 {vis:,}，减少 {(1-vis/ovis)*100:.2f}%。A 页清单 SHA-256 为 `{h}`。[页级字节与指纹](r17_a_section_pages.tsv) · [同渲染器的可见文本计数](r17_a_reader_size.tsv)

## 读者实际读到的变化

| 工程问题 | R16 阅读路径 | R17 的正文与出处 |
|---|---|---|
| B300 选资源和峰值分母 | 3,243 行卡档交错规格表、实例查询、结构模型、时窗和编译记录 | 九节主卡现为 {int(card['r17_lines']):,} 行、{int(card['r17_bytes']):,} 字节。单 GPU、八卡、Moral SXM6 AC 实例和 L20D 原设备名各自留在主卡。实例的 49,152 / 232,448 / 233,472 B 分别对应默认 block、opt-in block 和每 SM。[B300 卡页](../../gpu_wiki/hardware/nvidia/B300_hardware_datasheet.md#execution-limits) · [静态分配与实例条件](../../gpu_wiki/microbench/nvidia/B300/device-query.md#reading-reg-smem) |
| FFMA 的活跃 warp、发射率与有用 lane | 同一张宽表反复打印字段名、单位和未报字段 | 独立累加器、依赖、共存和分歧各有条件。2 个活跃 warp、每 warp 64 个独立累加器给 50.524 op/cyc/SM；另一行 1 warp、8 个累加器、四路分歧给 1.008 useful lane-op/cyc/SM。回边记录单列静态条数。[独立累加器](../../gpu_wiki/microbench/nvidia/B300/probe-compute-units-ext-ffma.md#v-cdf789ae8df5) · [分歧](../../gpu_wiki/microbench/nvidia/B300/probe-compute-units-ext-ffma.md#v-349d54d886e4) |
| 异步拷贝阻塞哪种资源 | 同一 UID 的发射、完成与扫量散在三个较长的表里 | 页首先读 148 CTA、四连发操作对同段 SMEM 探针的基线/峰值，然后回工况核 195 cyc 的发射窗与 459 cyc 的完成窗。普通与中性对照、原空字段、逐点扫描仍可查。[目标工况](../../gpu_wiki/microbench/nvidia/B300/probe-async-occupancy.md#v-35f02e23d1f9) · [完成窗](../../gpu_wiki/microbench/nvidia/B300/probe-async-occupancy.md#v-bc8497042833) |
| 两个执行分支怎样追到原模型 | 146 个发布模型行按字段重复来源登记，默认只点到 JSON 文件头 | 指令、谓词与 guard 先选定分支，表头区分发射、结果可用、完成。1,869 个原分支字段逐一保留 producer、值和来源 ID。LDTM 和 STTM 的 x2 两处可直接打开精确字段对象。[x2 主行](../../gpu_wiki/microbench/nvidia/B300/model-instruction-service.md#v-60ac3002ae9f) · [字段到来源](r17_a_model_field_sources.tsv.gz) |
| H100 PCIe 的每 SM 执行单元 | 同一论文格在不同表中分别显示空白与数值 | 从两份固定版论文 HTML 逐表、行和列回取，共 27 个旧空白显示。26 个核对同一物理格后归并。B200 的 STREAM Triad 汇总行补回 4–16 GB、4.14 TB/s、H200 缺项。GH100 的 L2 表头归一含混和 GB203 shared 格只写 unified 均保留。[PCIe 的 FP32 原格](../../gpu_wiki/hardware/nvidia/H100-PCIe_hardware_datasheet.md#v-a1c0db81178d) · [B200 的汇总行](../../gpu_wiki/microbench/nvidia/B200/instructions.md#aaron-jarmus-c4b60eb3aa4f) · [27 项物理格和原 HTML SHA](r17_a_original_paper_cells.tsv) |

{rr['same_card_peak']} 个同卡同计算模式、精度、数值和单位的历史峰值字段合入参数行，同时保留旧 JSON 的 engine 标签和两个来源。{rr['same_uid']} 个重复的 ATH 量按同一正式 UID、值与证据条件接到可读记录。{rr['pivoted_measurement_rows']} 个测量或执行条件行按共同单位排表，{rr['guarded_coordinate_rows']} 个模型行按相同分支、守卫和来源对齐坐标。{rr['compact_routes']} 个纯导航段在指令与访存入口归并为问题表。不同 SKU、精度、操作数、探针、采样窗与测量等级分别保留。[编辑分类计数](r17_a_edit_counts.tsv) · [9 道编者从首页执行的前后对照](r17_a_author_queries.tsv)

## 物理成员与权限

{len(amp):,} 个 R16 旧锚中 {nm:,} 个移动或合并，其余保留原页原 ID。每个均有正式路径、实际渲染锚、页内行和内容指纹。以 20 个具名冻结表为来源轴，对 A 落点取得 {nre:,} 个成员－落点连接。一个物理行可在不同来源轴或诊断问题上再次出现；每轴分母与连接数分别列出。H1 全量扫描 805,644 行；R10 实际入 A 区的 54,243 个位置、17,820 个 Moral 原字段、5,644 个报告设备列逐一对齐。R17 的位置关系可由原表名和物理行号逆查原行的原始范围、权利与状态。[20 轴及分母](r17_a_position_counts.tsv) · [成员→坐标号](r17_a_physical_positions.tsv.gz) · [坐标号→正式行和 SHA](r17_a_coordinates.tsv.gz) · [原锚与新锚](r17_a_anchor_map.tsv.gz) · [未定位清单](r17_a_position_issues.tsv)

ATH 4,902 个已具名 UID 中，4,483 个有 A 区落点，419 个沿冻结表落在其他分区。未具名 1,317 个仍保留正式接口边界。9 次定向 get 只保存授权键、引用、返回 SHA 和核对字段数。此次离线核查还打开了所有新增外部定位的固定 JSON 字段对象或论文 HTML 单元格，共 287 个。原有 1,883 个不同外链中，1,880 个沿用，3 个论文表链接换为表内精确单元格。模型测值、作者计时、未发布原样本、未提供卡/采集器与历史受限包，各自沿用原证据等级。本轮无新增 GPU 运行。[正式查询回执](r17_a_ath_rechecks.tsv) · [新增原件位置及 SHA](r17_a_new_external_locators.tsv) · [三个表入口的逐格替换](r17_a_old_external_replacements.tsv) · [原 ATH 边界](../../gpu_wiki/microbench/nvidia/B300/instructions.md#reading-ath-uid)

## 全树出版检查与 R18 题源

实际从正式 README 重新渲染 {render['pages']} 页，根可达 {render['reachable']} 页，{int(render['rendered_ids']):,} 个显式 ID、{int(render['links']):,} 次链接、{int(render['internal']):,} 次站内跳转，本次问题 {render['unresolved']}。全树页表 SHA-256 为 `{hp}`，其日期和内容以每页 SHA 为准。{pair}R18 另有 11 道未作答的题，列出请求的输入变化和初答后可打开的原件；新人各自从根取路、记录独立初答后再回源。[全树渲染](r17_a_final_render.tsv) · [全树逐页 SHA](r17_a_final_pages.tsv) · [问题清单](r17_a_final_links.tsv) · [R18 题源](r17_a_r18_question_sources.tsv) · [复验文件 SHA](r17_a_release_sha256.tsv)

复算时，用 `python -B r17_a_edit.py /tmp/r17_a_stage` 从已逐页核对 R16 冻结 SHA 的输入生成 A 稿，再运行 `r17_a_conservation.py`、`r17_a_author_checks.py` 以及 `r17_a_validate.py`。这些核查分别覆盖冻结来源位置、编者与原件核对以及实物渲染。
""")
if __name__=='__main__':main()
