"""Validate both R16 coordinates and independent physical entities in selected fixed sources."""
import ast
from collections import Counter, defaultdict
import hashlib
from pathlib import Path
import subprocess
from r16_scope_max2_migration import D, OLD, compact, put, rows, sha
from r16_scope_max2_facts import H1ROOT, LOCK, paths

# Each entry demonstrates an independently writable proposition in a previous unresolved coordinate.
# An interval that also talks about a second problem stays open until that distinct problem has an owner.
confirmed = {
    "H1": {
        "Q-topk-contract": [67781,67782,67783,67784],
        "Q-softmax-schedule":[462152,462153,462157,462158],
        "Q-CE-dispatch":[66217],
    },
    "old": {
        "C-sector":[8538,8539],
        "C-AoS":[8554,8555],
        "C-bank":[8564,8567],
        "C-pipeline-depth":[21018],
        "P-communicator":[19105,19107],
        "P-replay":[19047],
        "H-B200-clock":[12381,12384,12385],
        "H-Orin-e2e":[12248,12250,12251],
        "H-Orin-traffic":[12277,12278],
        "H-Orin-time":[12289,12295],
        "Q-softmax-merge":[17585,17587],
        "Q-CE-dispatch":[17602,17607],
    }
}

def main():
    positions=list(rows("r16_scope_max2_fact_positions.tsv.gz"))
    axis={(z["axis"],int(z["physical_member"]),z["fact"]):z for z in positions}
    proof=[]
    for what, byfact in confirmed.items():
        for fact, ids in byfact.items():
            for i in ids:
                z=axis[what,i,fact]
                assert z["r16_state"].startswith("③"),(what,i,z)
                proof.append((what,i,fact,z["path"],z["source_blob"],z["start"],z["end"],"已证至少一个有用命题；原坐标的其他细节仍须单独闭合"))
    put("confirmed.tsv","axis prior_member fact origin blob start end credit",proof)
    source_alias=['ce','soft','top','qr','dk','bt','cp','mtp','sol','ssu','source','nu','hc','convnew','hbase']
    wanted={paths[k]:k for k in source_alias}
    spans=defaultdict(list)
    stats=Counter()
    for r,z in zip(rows("r16_b_h1.tsv.gz"),rows("r15_b_members.tsv.gz"),strict=True):
        assert r["member"]==z["member"]
        stats[r["status"]]+=1
        key=(r["repo"],r["path"])
        if key in wanted and r["line"].isdigit():
            lo=int(r["line"]);hi=int(z["end"]) if z["end"].isdigit() else lo
            spans[key].append((lo,hi,r["member"],r["status"],r["blob"]))
    assert sum(stats.values())==805644
    h=next(z for z in rows("r16_b_balance.tsv") if z["axis"]=="H1")
    assert stats["③ 证据未定"]==int(h["undecided"])
    out=[];fileevents=[];cxx={
        'hc': [('swizzle_A_j',292,302),('naive shared writer',338,349),('naive ldmatrix read A',362,368),('warp-tiled writer',456,464),('warp-tiled reader',472,483)],
        'convnew':[('rank and role type aliases',55,76),('packed constructor',161,183),('set_shape_stride_ABC operation mapping',345,381),('get_shape_A',398,420),('get_shape_B',422,451),('get_shape_C',453,478)],
        'hbase':[('host hgemm selection',331,370)],
    }
    for (repo,p),alias in wanted.items():
        pre=['git','-C',str(H1ROOT/repo)];rev=LOCK[repo]
        bl=subprocess.check_output(pre+['rev-parse',rev+':'+p]).decode().strip()
        src=subprocess.check_output(pre+['cat-file','blob',bl]).decode()
        ls=src.splitlines()
        assert all(w[4]==bl for w in spans[repo,p])
        events=[]
        if p.endswith('.py'):
            def visit(node,qual):
                for x in ast.iter_child_nodes(node):
                    if isinstance(x,ast.ClassDef):
                        visit(x,qual+x.name+'.')
                    elif isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)):
                        events.append((qual+x.name,x.lineno,x.end_lineno))
                        visit(x,qual+x.name+'.')
                    else:
                        visit(x,qual)
            visit(ast.parse(src),"")
        else:
            events=cxx[alias]
        for name,a,b in events:
            direct=[v for v in spans[repo,p] if v[0]<=b and v[1]>=a]
            states=Counter(k[3] for k in direct)
            out.append((repo,rev,p,bl,name,a,b,sha('\n'.join(ls[a-1:b])),len(direct),compact(z[2] for z in direct),states["③ 证据未定"],"回到正常调用、可观察约束及编译前提；暂存原实体、不给完成信用"))
        fileevents.append((repo,rev,p,bl,len(ls),len(events),len(spans[repo,p]),
                           min((z[0] for z in spans[repo,p]),default=""),max((z[1] for z in spans[repo,p]),default="")))
    put("source_entities.tsv.gz","repo commit path blob named_entity first last source_sha256 H1_overlapping H1_members H1_undecided meaning",out)
    put("source_files.tsv","repo commit path blob physical_lines reviewed_source_entities H1_exact_file first_H1_line last_H1_line",fileevents)
    facts={z['fact'] for z in rows('r16_scope_max2_fact_candidates.tsv')}
    evidence=list(rows('r16_scope_max2_fact_evidence.tsv'));assert {z['fact'] for z in evidence}==facts
    declared_families={z['probe_family'] for z in rows('r16_scope_max2_fact_candidates.tsv') if z['probe_family']}
    assert {z['fact'] for z in rows('r16_scope_max2_probes.tsv')} == declared_families
    assert len(list(rows("r16_scope_max2_field_spans.tsv.gz")))==1175
    pr=list(rows("r16_scope_max2_profile_661.tsv.gz"));assert len(pr)==661 and all(set(z['candidate_questions'].split(','))<=facts for z in pr if z['candidate_questions'])
    old=list(rows("r16_scope_max2_old_tasks.tsv.gz"));assert len(old)==10029 and len({x["r13_id"] for x in old})==10029
    olds=list(rows("r16_scope_max2_old_files.tsv"));assert len(olds)==446 and sum(int(x["original_intervals"]) for x in olds)==23198
    print("H1",stats,"writable source coordinates",Counter(x[0] for x in proof))
    print("entities",len(out),"; zero H1",sum(not z[8] for z in out),"files",len(fileevents),
          "questions",len(facts),"ranges",len(evidence))


if __name__=="__main__":
    main()
