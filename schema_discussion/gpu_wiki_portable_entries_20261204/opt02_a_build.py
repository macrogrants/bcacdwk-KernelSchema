"""Regenerate the R02 editorial handoff, or verify it without touching the live wiki.

    python -B opt02_a_build.py
    python -B opt02_a_build.py --check
    python -B opt02_a_build.py --check --wiki /path/to/the/signed/old/gpu_wiki
"""
import argparse
import csv
import gzip
import hashlib
import io
import json
import posixpath
import re
import subprocess
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path, PurePosixPath

from opt02_a_registry import catalog
from opt02_a_partition import (
    ANCHOR, H, HUB, PREFIX, ROOT_SECTIONS, SPECIAL_DEFAULT, headings, row_boundary, valid_slug
)

D = Path(__file__).resolve().parent
REPO = D.parent.parent
R18 = D.parent / "gpu_wiki_supervisor_20261203"
REV = "8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af"
SIGNATURE = "9f2d8818090e721e8bf38c5f233a0729ea37fd1f692ba4495058c5d10e72ee60"
MANIFEST = R18/"r18_final_path_sha256.tsv"
LINK = re.compile(r'\]\(([^ )#?]+\.md)(?:#([^ )]+))?\)')
CAT = catalog()
CAT_PATH = {x.path: x for x in CAT.values()}


def tsv_file(path):
    op = gzip.open if path.suffix==".gz" else open
    with op(path, "rt", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f,delimiter="\t"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_sources(wiki):
    raw=MANIFEST.read_bytes()
    assert sha(raw)==SIGNATURE
    manifest={r['path']:r['sha256'] for r in tsv_file(MANIFEST)}
    paths=sorted(p for p in manifest if p=="README.md" or p.startswith(("hardware/","microbench/")))
    assert len(manifest)==340 and len(paths)==198
    sources={}
    if wiki:
        sources={p:(wiki/p).read_bytes() for p in paths}
    else:
        requests=[REV+":gpu_wiki/"+p for p in paths]
        out=subprocess.run(["git","-C",str(REPO),"cat-file","--batch"],
                           input=("\n".join(requests)+"\n").encode(),stdout=subprocess.PIPE,check=True)
        stream=io.BytesIO(out.stdout)
        for path in paths:
            ident,typ,num=stream.readline().split()
            assert typ==b"blob"
            sources[path]=stream.read(int(num))
            assert stream.read(1)==b"\n"
        assert stream.read()==b""
    for path,data in sources.items():
        if sha(data)!=manifest[path]:
            raise ValueError("Original file differs from signed R18 manifest: "+path)
    return {p:content.decode().splitlines() for p,content in sources.items()}


def source_owners(sources):
    owners={"README.md":0}
    for e in CAT.values():
        for src in e.sources.split():
            key=src if "/" in src else PREFIX + src + ".md"
            assert key not in owners, key
            owners[key]=e.number
    for stem,num in SPECIAL_DEFAULT.items():
        owners[PREFIX+stem+".md"]=num
    for p in sources:
        match=re.fullmatch(re.escape(PREFIX)+r"model-tensor-(pipe|completion)-(f16|tf32|f8f6f4|mxf4|mxf4nvf4|mxf8f6f4)-cg[12]\.md",p)
        if match: owners[p] = 20101 if match[1]=="pipe" else 20102
    assert set(owners)==set(sources), (set(sources)-set(owners),set(owners)-set(sources))
    return owners


@dataclass(frozen=True)
class Destination:
    num: int | None
    fragment: str
    action: str
    reason: str

    @property
    def path(self):
        if self.num is None: return ""
        return CAT[self.num].path if self.num else "README.md"

    def coordinates(self):
        return self.path + (("#"+self.fragment) if self.fragment else "")


def root_or_entry(p,owner):
    if not p.startswith(PREFIX):
        return Destination(owner,"","entry","该原页的主问题；其他问题依旧页片段或实质内容表分配。")
    st=PurePosixPath(p).stem
    if st.startswith("model-tensor-"):
        return Destination(owner,re.sub("^model-tensor-(pipe|completion)-","",st),"section","按给定 kind 和 CTA group 查发布值、guard 与状态。")
    if st.startswith("probe-compute-units-ext-"):
        fragment=st.removeprefix("probe-compute-units-ext-").replace("uniform-xor-add-xor-add-on-warp-uniform-values","uniform-xor-add")
        if st.endswith(("ld-global-v4","ld-shared-v4")): fragment="vector-issue-and-dependencies"
        return Destination(owner,fragment,"section","同类执行单元横向对照，按操作保留依赖、发射和合格工况。")
    primary={"warp-collectives":"credux-max-f32","memory":"pointer-chase","instructions":"dependency-and-issue",
             "device-query":"instance-query","opcode-tcgen05-ld":"load-wait","copy-campaigns":"ldgsts-tma"}
    if st in primary:
        return Destination(owner,primary[st],"section","直达原主问题的实质正文。")
    return Destination(owner,"","entry","归入同一读者问题；独立操作、窗口或模型状态在本地节/表区分。")


def pure_lookup(p, n, line):
    if p=="hardware/nvidia/B300_hardware_datasheet.md" and 194<=n<=214:
        return "private_lookup：授权交互示例与密钥环境；卡档的许可范围内结论及预算另有接收处。"
    if p==PREFIX+"warp-collectives.md" and 52<=n<=63:
        return "private_lookup：原接口按键方法与本地已交付的变体表重复。"
    if p==PREFIX+"instructions.md" and n>=499:
        return "private_lookup：私有检索者说明；覆盖与未知数量留编辑账及本地覆盖解释。"
    if line.startswith("ATH 选取的读数与工程判断面向原授权读者。通过固定版本"):
        return "private_lookup：权限与取键套话，实际观测另由本题就地给出。"
    return ""


def alias_candidates(p,line):
    if not p.startswith(PREFIX) or PurePosixPath(p).stem not in HUB or not line.startswith("|"):
        return []
    links=[]
    for fn,frag in LINK.findall(line):
        if "/" not in fn and "://" not in fn:
            links.append((PREFIX+fn,frag))
    return links


def project(sources, owners):
    decisions={}
    locs={}
    rows={}
    aliases={}
    for p,lines in sources.items():
        decisions[p,""]=root_or_entry(p,owners[p])
        locs[p,""]=1
        all_head=headings(lines)
        for n,(s,(heading,hslug)) in enumerate(zip(lines,all_head),1):
            dest=Destination(*row_boundary(p,n,s,heading,hslug,owners[p]))
            reason=pure_lookup(p,n,s)
            if reason: dest=Destination(None,"","remove",reason)
            rows[p,n]=dest
            listed=ANCHOR.findall(s)
            peers=alias_candidates(p,s)
            for i,a in enumerate(listed):
                key=(p,a)
                assert key not in decisions, key
                decisions[key]=dest
                locs[key]=n
                if peers:
                    # Old compressed indices often put several spellings on a single link.
                    # A one-to-one row preserves ordinal pairing. Otherwise its first
                    # evidence row names the common treatment, and the cell text keeps every spelling.
                    aliases[key]=peers[i] if len(peers)==len(listed) else peers[0]
    assert len(decisions)==198+1328+9565+4
    for k,target in aliases.items():
        assert target in decisions,(k,target)
        seen={k}
        while target in aliases and target not in seen:
            seen.add(target)
            target=aliases[target]
        assert target not in seen,(k,target)
        d=decisions[target]
        if d.num is None:
            decisions[k]=Destination(None,"","remove","obsolete_index：该导航只指向已去除的授权取键或旧栏目表头。")
        else:
            # Some old alphabetical routes pointed to the first null-field row.
            # The reader following a family question needs its conditions/results.
            if d.fragment.endswith("missing-fields"):
                new_fragment=d.fragment.removesuffix("missing-fields").rstrip("-")
                if not PurePosixPath(target[0]).stem.startswith("probe-compute-units-ext"):
                    new_fragment+="-conditions"
                d=Destination(d.num,new_fragment,"section","补到该族实际测量窗；原捷径曾跳到缺量表。")
            decisions[k]=Destination(d.num,d.fragment,"section" if d.fragment else "entry",
                                     "旧汇表的助记符/主题转介到实际操作的测量条件和字段。")
    first_anchor={}
    for (p,a),d in decisions.items():
        n=locs[p,a]
        if a and (p,n) not in first_anchor:
            first_anchor[p,n]=d
            rows[p,n]=d
    return decisions,locs,rows,aliases


def compressed_chunks(sources, rows):
    for p,lines in sources.items():
        ns=range(1,len(lines)+1)
        for _,ns1 in groupby(ns,lambda n:(rows[p,n].num,rows[p,n].fragment,rows[p,n].action)):
            nums=list(ns1)
            a,b=nums[0],nums[-1]
            dest=rows[p,a]
            yield [p,a,b,dest.path,dest.fragment,dest.action,
                   sha(("\n".join(lines[a-1:b])+"\n").encode()),dest.reason]


def table_bytes(header,records):
    buffer=io.StringIO(newline="")
    out=csv.writer(buffer,delimiter="\t",lineterminator="\n")
    out.writerow(header)
    for row in records:out.writerow(row)
    return buffer.getvalue().encode()


def gzip_stable(data):
    buf=io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode='wb', filename='', mtime=0) as f: f.write(data)
    return buf.getvalue()


def export_files(sources,owners,decisions,locs,rows,aliases):
    results={}
    def put(name,headers,values):
        buf=table_bytes(headers,values)
        if name.endswith(".gz"): buf=gzip_stable(buf)
        results[name]=buf

    put("opt02_a_entries.tsv",["id","path","title","question","keywords","conditions"],
        ([e.id,e.path,e.title,e.question,e.keywords,e.conditions] for e in CAT.values()))
    put("opt02_a_mapping.tsv.gz",
        ["old_path","old_fragment","action","new_path","new_fragment","reason"],
        ((p,a,d.action,d.path,d.fragment,d.reason) for (p,a),d in sorted(decisions.items())))
    chunks=list(compressed_chunks(sources,rows))
    put("opt02_a_content.tsv.gz",["old_path","first_line","last_line","new_path","new_fragment","action","source_excerpt_sha256","editor_instruction"],chunks)
    sections=defaultdict(list)
    for (p,a),d in decisions.items():
        if d.num is not None and d.fragment: sections[d.path,d.fragment].append((p,a,locs[p,a]))
    for p,n,m,np,nf,action,_,_ in chunks:
        if action!="remove" and nf: sections[np,nf].append((p,"",n))

    put("opt02_a_sections.tsv",["path","fragment","old_pages","old_explicit_anchors","first_editor_coordinate"],
        ([p,a,len({x[0] for x in refs}),sum(bool(x[1]) for x in refs),
          min(f"{q}#{old}" if old else f"{q}@{line}" for q,old,line in refs)] for (p,a),refs in sorted(sections.items())))
    by_source=defaultdict(set)
    for (p,_),d in decisions.items():
        if d.num is not None: by_source[p].add(d.path)
    for p,_,_,np,_,action,_,_ in chunks:
        if action!="remove": by_source[p].add(np)
    targets=lambda p:sorted(by_source[p])
    put("opt02_a_pages.tsv",["old_path","primary_target","old_explicit_anchors","target_count","target_paths"],
        ([p,decisions[p,""].coordinates(),sum(1 for k in decisions if k[0]==p and k[1]),len(targets(p))," ".join(targets(p))] for p in sources))
    counts=Counter(d.action for d in decisions.values())
    for p,ls in sources.items():
        cursor=0
        for r in (c for c in chunks if c[0]==p):
            assert r[1]==cursor+1 and r[2]>=r[1]
            cursor=r[2]
        assert cursor==len(ls)
    for k,d in decisions.items():
        if d.action=="remove":
            assert not d.path and not d.fragment and d.reason
        else:
            assert d.path in CAT_PATH or d.path=="README.md",(k,d)
            if d.fragment: assert valid_slug(d.fragment),(k,d)
    assert {d.num for d in decisions.values() if d.num}==set(CAT)
    assert {nf for (np,nf) in sections if np=="README.md"}==ROOT_SECTIONS

    controls=[]
    for r in tsv_file(D/"opt01_b_relations.tsv"):
        old=PREFIX+r["原methods页"]
        n=int(r["原行"])
        source_frag=next(iter(ANCHOR.findall(sources[old][n-1])),"")
        keys=r["机制答案坐标（B300内）"]+" / "+r["实测或相关坐标（B300内）"]
        linked=[]
        for old_item in [s.strip() for s in keys.split(" / ") if s.strip()]:
            fn,a=old_item.split("#",1)
            linked.append(decisions[PREFIX+fn,a].coordinates())
        controls.append([old,n,r["读者问题"],decisions[old,source_frag].coordinates()," ".join(dict.fromkeys(linked)),r["转写到新条目的内容与限制"]])
    put("opt02_a_controls.tsv",["old_path","line","reader_question","new_target","related_targets","retained_observation_or_boundary"],controls)
    assert len(controls)==18
    registered=tsv_file(R18/"r18_fix_a_ath_final_positions.tsv.gz")
    union=tsv_file(R18/"r18_fix_a_ath_union.tsv.gz")
    assert len(registered)==4908 and len(union)==4909
    uid_rows=[]
    for row in registered:
        p,frag=row["final_primary"].split("#",1)
        if p not in sources: continue
        n=int(row["answer_line"])
        assert sha(sources[p][n-1].encode())==row["answer_sha256"],(p,frag,n)
        d=decisions[p,frag]
        uid_rows.append([row['uid'],p,frag,n,d.action,d.coordinates(),d.reason])
    put("opt02_a_observations.tsv.gz",["editor_uid","old_path","old_fragment","answer_line","action","new_target","reason"],uid_rows)
    related=tsv_file(R18/"r18_fix_a_probe_sources.tsv.gz")
    for x in related: assert decisions[x["page"],x["reader_anchor"]].num is not None
    compound=tsv_file(R18/"r18_a_compound16.tsv")
    for x in compound:
        p,a=x["formal"].split("#")
        assert decisions[p,a].num
    verified_links={
        (10001,"execution-limits"),(10001,"tensor-core"),(20001,"credux-max-f32"),(20002,"pointer-chase"),
        (20003,"mma-issue"),(20004,"ldgsts-tma"),(20005,"p2p"),(20006,"load-wait")
    }
    for num,frag in verified_links:assert (CAT[num].path,frag) in sections
    target_org={p:len(targets(p)) for p in sources}
    distribution=Counter()
    for e in CAT.values():
        distribution["硬件" if e.number<20000 else ("B300微测" if e.number<21000 else "其他卡微测")]+=1
    facts={"baseline":REV,"manifest_sha256":SIGNATURE,"old_pages":len(sources),
           "old_explicit_anchors":len(decisions)-len(sources),"source_lines":sum(map(len,sources.values())),
           "partition_spans":len(chunks),"entries":len(CAT),"entries_by_domain":dict(distribution),
           "new_article_sections":len(sections)-4,"root_sections":4,"mapping_actions":dict(counts),
           "old_pages_split_across_articles":sum(v>1 for v in target_org.values()),
           "targets_receiving_multiple_source_pages":sum(len({p for p in sources if e.path in targets(p)})>1 for e in CAT.values()),
           "prior_hub_aliases_repointed":len(aliases),"old_uid_positions_checked_in_area":len(uid_rows),
           "uid_position_actions":dict(Counter(row[4] for row in uid_rows)),
           "r18_registered_with_position_all_wiki":len(registered),"r18_unique_all_wiki":len(union),"r18_unidentified_all_wiki":1310,
           "compound_probe_source_rows_checked":len(related),"compound_probe_distinct_cases":len(compound),
           "editor_relations_checked":len(controls),"unassigned_old_keys":0,"duplicate_source_keys":0,
           "target_id_collisions":0,"unpartitioned_or_double_assigned_lines":0}
    results["opt02_a_facts.json"]=(json.dumps(facts,ensure_ascii=False,indent=2)+"\n").encode()
    return results,facts

def planned_tree():
    resources=[
        ("examples/memory/pointer_chase.cu","E20002","依赖指针链的最小可编译实验","uint32、ld.global.cg.u32、clock64、CUDA","自写 4 B 索引随机单环，1 线程，预热后 7 次；CPU 可核末索引和静编，计时需 CUDA GPU"),
        ("examples/memory/warp_addresses.py","E21101","计算两个 warp 地址图的 sector 与半行分布","sector、half-line、lane、H100","Python 标准库，32 lanes 与对齐基址；输出是人工地址图"),
    ]
    for a,question,words,condition in [
        (20101,"查 kind/group/shape 的准入曲线与字段状态","tensor.pipe、N、cycles、kind","单行含 kind、cg、A、M/K/稀疏、major/max_shift、N→值；模型字段身份另列，保留零"),
        (20102,"查完成曲线与回退点","tensor.completion、fallback、cycles","同给定 shape/guard；登记仅及字段时不可把每个 N 说成实测"),
        (21302,"查同板 SGEMM 每一个形状和参数组合","L20、SGEMM、TF32、swizzle","原行的 M/N/K、方法、精度、stage、swizzle、时间与原吞吐分列，未给的数留空")
    ]:
        p=CAT[a].path.removesuffix(".md")+".tsv"
        resources.append((p,CAT[a].id,question,words,condition))
    files={e.path:(e.id,e.question,e.keywords,e.conditions) for e in CAT.values()}
    files.update({p: facts for p,*facts in resources})
    dirs={""}
    for fn in files:
        for up in PurePosixPath(fn).parents:
            dirs.add("" if str(up)=="." else str(up))
    subdirs=defaultdict(set)
    direct=defaultdict(list)
    for child in dirs-{""}:
        up,name=posixpath.split(child)
        subdirs[up].add(name)
    for fn in files:direct[posixpath.dirname(fn)].append(fn)
    out=["# R02 A 域新目录样张","","此表按冻结目标生成，供 R06 生成各层独立 README。正文、声明的数据文件与示例逐一列出。相对链接按粗体标题所在的目标目录解释。根/共享 examples 的 B 域入口由全局合并加入。",""]
    def title(d):
        if d=="":return "gpu_wiki/README.md"
        return d+"/README.md"
    for d in sorted(dirs):
        out += ["## "+title(d),"", "| 直接入口 | 主要问题 | 检索词与必要条件 |","| --- | --- | --- |"]
        for child in sorted(subdirs[d]):
            childprefix=(d+"/" if d else "")+child+"/"
            es=[e for e in CAT.values() if e.path.startswith(childprefix)]
            ids="、".join(sorted({e.id for e in es})[:2]) if es else "E20002、E21101"
            questions={"hardware":"查板型、精度与资源上限","microbench":"按设备和独立测量问题选择工况","examples":"运行条目用到的示例",
                       "arithmetic":"选择依赖等待或独立发射的算术观察","memory":"查工作集、逻辑/实测字节与搬运方向",
                       "measurement":"核实机、计时或曲线单位","scheduling":"查调度、参与者和同步范围",
                       "models":"按模型字段和 guard 查来源等级与限制","tensor":"确定参与组、矩阵形状与发起/完成"}
            q=questions.get(child,es[0].question if es else "指针链与 warp 地址图")
            kw=(es[0].keywords+"；"+es[0].conditions) if es else "CUDA GPU 或 Python；各例独立标环境"
            out+=[f"| [{child}/]({child}/README.md) · {ids} 等 | {q} | {kw} |"]
        for fn in sorted(direct[d]):
            i,q,k,c=files[fn]
            base=posixpath.basename(fn)
            out += [f"| [{i} · {base}]({base}) | {q} | {k}；{c} |"]
        if d=="":
            out += ["", "根页另外保留四个跳点。按卡由资源预算或精度进入；按指令由归约、访存或 MMA 进入；按工具选 NCU 版本及具体 action；按编程问题选真实栈。",
                    "", "| 问题 | 首选入口 |", "| --- | --- |",
                    f"| 每 block 的 opt-in shared 与每 SM shared | [E10001 设备预算]({CAT[10001].path}#execution-limits) |",
                    f"| CREDUX 依赖与独立吞吐、指针链越过 L2 | [E20001 归约窗口]({CAT[20001].path}#credux-max-f32) · [E20002 单环负载]({CAT[20002].path}#pointer-chase) |",
                    "| 一个 NCU action 的 bytes/ns 或 L20D 多次 capture | [E40001 同窗带宽](profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#one-launch) · [E40002 历史窗](profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch) |",
                    "| 同一 MXFP4 算例从实现到机器指令 | [E50001 CUDA 写回](programming/cuda-cpp/E50001-mxfp4-gemm-writeback.md#epilogue-oracle) · [E60001 CuTe 布局](programming/cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout) · [E70001 DSL 参考](programming/cute-dsl/E70001-blockscaled-gemm-reference.md#reference-inputs) · [E80001 PTX scale](programming/ptx/E80001-blockscaled-mma-operands.md#scale-vector) · [E90001 cubin 函数](programming/sass/E90001-cubin-function-offsets.md#same-cubin) |",
                    "", "合并时直属目录还需加入 [profile/](profile/README.md)、[programming/](programming/README.md)。"]
        out+=[""]
    text=table_bytes(["path","entry_ids","question","keywords","conditions"],resources)
    inventory=[{"path":fn,"kind":"entry"} for fn in CAT_PATH]
    inventory += [{"path":r[0],"kind":"example" if r[0].startswith("examples/") else "data"} for r in resources]
    inventory += [{"path":title(d) if d else "README.md","kind":"readme"} for d in dirs]
    return {"opt02_a_assets.tsv":text,"opt02_a_tree.md":("\n".join(out)+"\n").encode(),
            "opt02_a_tree.tsv":table_bytes(["path","kind"],[(r["path"],r["kind"]) for r in sorted(inventory,key=lambda r:r["path"])])}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--wiki",type=Path,help="optional read-only signed R18 wiki root; default reads original fixed Git blobs")
    ap.add_argument("--check",action="store_true",help="compare all regenerated data with the frozen handoff")
    args=ap.parse_args()
    sources=read_sources(args.wiki)
    owners=source_owners(sources)
    decisions,locs,rows,aliases=project(sources,owners)
    output,facts=export_files(sources,owners,decisions,locs,rows,aliases)
    output.update(planned_tree())
    for name,data in sorted(output.items()):
        file=D/name
        if args.check:
            if file.read_bytes()!=data:
                raise ValueError("Frozen output differs: "+name)
        else:
            file.write_bytes(data)
    print(json.dumps(facts,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
