"""Verify every R13 span; retain the question context of every R16 undecided span."""
from collections import Counter, defaultdict
from pathlib import Path
import re

from r16_scope_max2_migration import D, OLD, compact, git, put, rows, sha, tree


def contexts(ls):
    sections = []
    active = []
    fence = None
    code_frames = {}
    for n, line in enumerate(ls, 1):
        token = re.match(r'^\s*(`{3,}|~{3,})', line)
        if token:
            delim = token.group(1)
            if fence is None:
                fence = (n, delim, line[token.end():].strip().split(" ")[0])
            elif delim[0] == fence[1][0] and len(delim) >= len(fence[1]):
                for i in range(fence[0], n + 1):
                    code_frames[i] = (fence[0], n, fence[2])
                fence = None
        elif fence is None:
            match = re.match(r'^(#{1,6})\s+(.+)', line)
            if match:
                level = len(match[1])
                active = [(k, j, s) for k, j, s in active if k < level]
                active.append((level, n, match[2]))
        sections.append(tuple(active))
    if fence:
        for i in range(fence[0], len(ls) + 1):
            code_frames[i] = (fence[0], len(ls), "未闭合 " + fence[2])
    trows = {}
    for n, line in enumerate(ls, 1):
        if n in code_frames or not re.fullmatch(r"\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?\s*", line) or n == 1:
            continue
        if "|" not in ls[n - 2]:
            continue
        end = n
        while end < len(ls) and end + 1 not in code_frames and ls[end].lstrip().startswith("|"):
            end += 1
        for i in range(n - 1, end + 1):
            trows[i] = (n - 1, end)
    return sections, code_frames, trows


def rids_between(index, a, b, except_id=None):
    return [z["r13_line"] for z in index if int(z["start"]) <= b and int(z["end"]) >= a and z["r13_line"] != except_id]


def main():
    files = tree(OLD, "gpu-wiki/docs")
    index = defaultdict(list)
    for z in rows("r16_b_old_dispositions.tsv.gz"):
        index[z["path"]].append(z)
    aka_intervals = {(r["path"], r["start"], r["end"]): r for r in rows("r03_b_old_sections.tsv")}
    r13s = {str(i): z for i, z in enumerate(rows("r13_b_sections.tsv.gz"), 2)}
    afiles = defaultdict(list)
    for z in rows("r03_a_historical_sources.tsv"):
        afiles[z["path"]].append(z["record"])
    ifields = list(rows("r16_scope_max2_field_spans.tsv.gz"))
    f_by_path = defaultdict(list)
    for z in ifields:
        f_by_path[z["origin_path"]].append(z)
    files_out, todo, structural, headings, routers = [], [], [], [], []
    questions = defaultdict(list)
    omitted = []
    info_words = set("python py cuda c cpp c++ cu bash shell sh text txt ptx sass asm yaml yml json rust cmake powershell toml markdown md graphviz mermaid javascript java ini sql csharp diff go makefile llvm mlir llvm-ir console plaintext csv shell-session cuda-cpp mojo".split())
    drawing = set(" │|╱╲")
    for p, (mode, oid) in sorted(files.items()):
        md = git("cat-file", "blob", oid).decode()
        ls = md.splitlines()
        index[p].sort(key=lambda r: int(r["start"]))
        sections, frames, tables = contexts(ls)
        raw_lines = set()
        for z in index[p]:
            a, b, i = int(z["start"]), int(z["end"]), z["r13_line"]
            assert 0 < a <= b <= len(ls)
            piece = "\n".join(ls[a - 1:b])
            assert sha(piece)[:16] == z["digest"]
            assert r13s[i]["source_path"] == p and r13s[i]["fingerprint"] == z["digest"]
            ref = aka_intervals.get((p, str(a), str(b)))
            assert ref and ref["blob"] == oid
            raw_lines.update(range(a, b + 1))
            if not z["status"].startswith("③"):
                continue
            hs = sections[a - 1]
            curr = hs[-1][1] if hs else 1
            headings_str = " / ".join(h[2] for h in hs)
            kind = ref["kind"]
            clo, chi, lang = frames.get(a, (None, None, ""))
            tlo, thi = tables.get(a, (None, None))
            is_header = tlo == a
            is_row = tlo is not None and not is_header
            role = ""
            carries = []
            plain = re.sub(r"\*\*|`", "", piece).strip()
            if clo is not None:
                shape = "代码围栏内分片"
                task = "核函数或示例的宿主、参数、类型、完整控制流和反例；同行常量或掩码单列。"
                if lang.lower() in ("c", "c++", "cpp", "cuda", "cxx", "cu") and re.fullmatch(r"[\s}\]);]+", piece):
                    carries = rids_between(index[p], clo, chi, i)
                    if carries:
                        role = "已读取，只有闭合括号/结束符；与同一围栏中余下成员绑定"
            elif is_header:
                shape = "已恢复分隔和数据体的表头"
                task = "单位、基线或设备写在列头时传至各原数据行；独有条件逐项核。"
                cells = [s.strip().lower() for s in plain.strip("|").split("|")]
                # Only bare labels are structural here; schema/units embedded in labels remain for review.
                allowed = {"metric","meaning","value","unit","description","feature","purpose","parameter","type","example","notes","mode","scope","scenario","usage","instruction","operation","benefit","use case","method","reason","technique","constraint","name","effect","configuration","property","symptom","cause","solution","comparison","level","role","strategy","function","condition","device","problem","optimization","architecture","kernel","field","operator","category","stage","limitation","impact","details","approach"}
                if cells and all(s in allowed for s in cells) and tlo + 2 <= thi:
                    carries = rids_between(index[p], tlo + 2, thi)
                    if carries:
                        role = "纯列名；逐行传给同一张表的具名数据体"
            elif is_row:
                shape = "表数据行，列头已还原"
                task = "按当前表头补真实对象、量、单位、行列条件及前一段原作者；不得沿文件目录推定设备或采集器。"
            elif kind == "表行定位":
                shape = "候选表行但结构未配对"
                task = "从固定 Markdown 核转义、空行或假表头，必要时逐列人工复读。"
            else:
                shape = "段落或列表"
                task = "拆出独立工程判断、分支例外和证据类型；在具名主行检查条件与答案。"
            if p.endswith("/software-pipeline-depth-optimization.md") and 364<=a<=b<=375:
                # The published Markdown glued its closing fence and the next heading. Restore the author's chart.
                # Its axes/labels are evidence for line 377, never measured stage values.
                chart="\n".join(ls[362:378])
                assert "Performance" in chart and "num_stages" in chart and "Few stages: MMA stall high" in chart
                assert ls[377].startswith("```### 7.2")
                if i in {"21010","21011","21012","21013","21015"}:
                    assert set(piece.strip())<=drawing
                    role="图形线段：同一示意图不含另一项读数或主张"
                elif i in {"21008","21014","21016","21017"}:
                    role="同图的轴名、曲线标签或无单位刻度；共同承接 377 行定性判断"
                if role:
                    carries=["21018"];shape="已核原图：示意曲线、标签或轴"
                    task="原章 L363–378 逐行核图；stage 刻度不作测量最优值。"
            if role:
                structural.append((i, p, oid, a, b, z["digest"], role, compact(carries)))
            measure = bool(re.search(r"\b(?:TFLOPS|GB/s|TB/s|speedup|slower|faster|latency|measured|wall[ -]time)\b|[µμ]s|\d+(?:\.\d+)?\s*(?:%|ns\b|ms\b)",piece,re.I))
            fields = [f"{f['history_id']}/{f['field']}" for f in f_by_path[p] if int(f["old_start"]) <= b and int(f["old_end"]) >= a]
            todo.append((i, OLD, p, oid, a, b, sha(piece), r13s[i]["history_ids"], r13s[i]["admissible_parents"],curr,headings_str,shape,clo or "",chi or "",lang,tlo or "",thi or "",sha(ls[tlo-1]) if tlo else "",int(measure),",".join(sorted(set(fields))),role or "待语义复核",task))
            questions[p, curr, headings_str, shape].append(i)
        sources = index[p]
        src_states = Counter(z["status"] for z in sources)
        remaining_lines = set(range(1, len(ls) + 1)) - raw_lines
        unindexed_nonblank = [n for n in remaining_lines if ls[n-1].strip()]
        if sources:
            for n in sorted(unindexed_nonblank):
                raw=ls[n-1].strip()
                fence_re=re.match(r"^(`{3,}|~{3,})(.*)",raw)
                tail=""
                if fence_re:
                    tail=fence_re[2].strip()
                    unit=("标准围栏或语言标记" if not tail or tail.casefold() in info_words else "围栏与未归类尾文同物理行")
                elif re.match(r"^#{1,6}\s",raw):
                    unit="标题候选；独有条件或测量先检"
                elif set(raw)<=set("-|: "):
                    unit="分隔符"
                else:
                    unit="未归原始行"
                previous=next((q["r13_line"] for q in reversed(sources) if int(q["end"])<n),"")
                after=next((q["r13_line"] for q in sources if int(q["start"])>n),"")
                # A migrated implementation regex may end on a closing marker without including its tail.
                # Store just coordinates and compact original snippets for titles; no embedded third party body copied.
                omitted.append((p,oid,n,unit,sha(ls[n-1]),sha(tail) if tail else "",previous,after))
        # R3 omits headings by design. Preserve them for statements encoded in heading text.
        for n in unindexed_nonblank if sources else ():
            t = ls[n-1].strip()
            if t.startswith("#") and n not in frames:
                hh = sections[n-1]
                if hh and hh[-1][1] == n:
                    level = hh[-1][0]
                    stop = n
                    while stop < len(ls):
                        nh = sections[stop]
                        if nh and nh[-1][1] == stop + 1 and nh[-1][0] <= level: break
                        stop += 1
                    carries = rids_between(sources, n, stop)
                    headings.append((p, oid, n, sha(ls[n-1]), level, hh[-1][2], stop, compact(carries)))
        if sources:
            owner = "B 原历史区间及章节标题"
        elif p in afiles:
            owner = "A 既有硬件原件分母"
        else:
            assert Path(p).name in {"README.md", "RELATIONS.md"}
            owner = "旧导航页逐非空行；产品作用域须在事实正文单独核"
            for n in sorted(unindexed_nonblank):
                s = ls[n-1].strip()
                if s.startswith("#"): rk = "导航标题"
                elif s.startswith("- ["): rk = "文档或目录链接；格内别名仅用于导航"
                elif s == "Architecture-scoped knowledge index. The architecture is determined by the path; the role is the next directory level.": rk = "旧检索路径说明"
                elif s.startswith("|"): rk = "架构或目录角色表；不作独立实现支持证据"
                else: rk = "核目录和适用范围文字；不据此推出工程事实"
                routers.append((p, oid, n, sha(ls[n-1]), rk))
        files_out.append((p, OLD, oid, len(ls),len(sources), compact(z["r13_line"] for z in sources),src_states.get("③ 证据未定",0),
                          len(raw_lines),len(unindexed_nonblank),owner,",".join(afiles[p])))
    put("old_tasks.tsv.gz","r13_id old_commit path blob start end source_sha256 history_ids admissible_parents heading_line heading_path input_shape fence_start fence_end fence_language table_head table_end header_sha256 measurement_hint migrated_fields_or_context candidate_state next_read",todo)
    put("old_groups.tsv.gz","path heading_line heading_path input_shape members r13_ids",[(p,n,t,s,len(v),compact(v)) for (p,n,t,s),v in sorted(questions.items())])
    put("old_structural.tsv","r13_id path blob first last sha16 reason owning_r13_ids",structural)
    put("old_files.tsv","path commit blob lines original_intervals r13_ids undecided indexed_lines excluded_nonblank owner original_A_records",files_out)
    put("old_headings.tsv.gz","path blob line header_sha256 depth heading section_end subordinate_r13_ids",headings)
    put("old_routers.tsv.gz","path blob line sha256 role",routers)
    put("old_unindexed_lines.tsv.gz","path old_blob original_line source_role raw_line_sha256 fence_tail_sha256 previous_r13 next_r13",omitted)
    print("unindexed",Counter(z[3] for z in omitted))
    print("files",len(files_out),Counter(r[9] for r in files_out),"R13",sum(r[4] for r in files_out))
    print("undecided",len(todo),"groups",len(questions),"structural",len(structural),Counter(r[6] for r in structural))
    print("shape",Counter(r[11] for r in todo),"measure_hint",sum(r[18] for r in todo))
    print("omitted headings",len(headings),"router nonblank",len(routers))


if __name__ == "__main__":
    main()
