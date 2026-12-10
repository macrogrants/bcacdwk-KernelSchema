"""离线验收：全量登记的实际物理行、目标/权利、重复 ID 和关键数据不变量。"""
import collections
import re
from decimal import Decimal
from r12_a_common import *

def require_count(name,n):
    rows=table(name)
    assert len(rows)==n,(name,len(rows),n)
    return [r for _,r in rows]

def main():
    decisions={r["id"]:r for _,r in table("r12_a_decisions.tsv")}
    assert collections.Counter(r["status"] for r in decisions.values())=={"已解":16,"有条件并存":32,"未取得":11}
    for r in decisions.values():
        assert all(r.values()) and "#" in r["main_anchor"]
        for local in re.findall(r"\br\d\d_[ab]_[A-Za-z0-9_]+\.tsv(?:\.gz)?",r["evidence"]):
            assert (D/local).is_file(),(r["id"],local)
    bindings=table("r12_a_bindings.tsv"); counts=collections.Counter()
    coverage=table("r12_a_coverage.tsv");src={r["input"]:dict(table(r["input"])) for _,r in coverage}
    seen=set();groups=collections.defaultdict(list);all_decisions=set()
    for _,r in bindings:
        f=r["source_table"];i=int(r["physical_line"]);k=(f,i)
        assert k not in seen and i in src[f] and r["source_key"],k
        assert r["target_anchors"] and r["audience_or_disposition"] and r["evidence_or_replacement"] and r["operation"]
        chosen=r["decision_ids"].split("|");assert set(chosen)<=decisions.keys()
        all_decisions.update(chosen);seen.add(k);counts[f]+=1;groups[f].append(r)
    assert all_decisions>=decisions.keys()-{"CYCLE-EMPTY","CYCLE-UNREGISTERED"}
    for _,r in coverage:
        f=r["input"];assert counts[f]==int(r["bound_rows"]) and len(src[f])==int(r["input_rows"])
        if r["coverage"]=="全部逐行绑定":assert {(f,i) for i in src[f]}<=seen
    for f,n in {"r09_a_gaps.tsv":17,"r09_b_gaps.tsv":14,"r09_a_primary.tsv":33,"r10_a_conflicts.tsv":18,"r10_b_pending.tsv":156,
                "r11_a_pending.tsv":12,"r06_b_corrections.tsv":8,"r08_a_windows.tsv":10,"r06_b_curves.tsv":30,"r09_a_tma.tsv":12,
                "r09_b_h3_facts.tsv":200,"r11_a_h3.tsv":200,"r11_b_h3.tsv.gz":773,"r09_a_candidates.tsv":19}.items():
        assert counts[f]==n,(f,counts[f])
    assert len(require_count("r12_a_builds.tsv",480))==480
    assert collections.Counter(r["evidence"] for _,r in table("r12_a_builds.tsv"))=={"static object":314,"assembler rejection":166}
    assert all(not r["runtime_value"] for _,r in table("r12_a_builds.tsv"))
    assert len(require_count("r12_a_ath.tsv",184))==len({r["id"] for _,r in table("r12_a_ath.tsv")})
    assert {r["selected_peak"] for _,r in table("r12_a_peak.tsv")}=={"9164.0","8196.7","2290.0","2048.3"}
    old=groups["r10_b_h1.tsv.gz"]
    assert sum(r["decision_ids"]=="QUACK-H100" and "/H100/" in r["target_anchors"] for r in old)==4
    watts=[r for r in old if r["decision_ids"]=="PAPER-WATTS"];assert len(watts)==10 and sum(r["specific_statement"].endswith(" W") for r in watts)==7
    assert sum("/H100-PCIe/" in r["target_anchors"] for r in watts)==5
    for f in ("r09_b_h3_facts.tsv","r11_a_h3.tsv"):
        for tag in ["linear-one-service-16384","linear-one-completion-16384"]:
            z=[r for r in groups[f] if r["source_key"]==tag];assert len(z)==2
            assert sum("destination_count=2-4294967295" in r["evidence_or_replacement"] for r in z)==1
            assert sum("destination_count=0-1" in r["evidence_or_replacement"] for r in z)==1
    model=require_count("r12_a_model.tsv.gz",12344)
    assert len({r["coordinate"] for r in model})==12344 and len({r["file"] for r in model})==57
    assert sum(r["published_evidence"]=="unmeasured completion / structural fallback" for r in model)==409
    assert sum(r["published_evidence"]=="placeholder" for r in model)==89
    assert [r["source_ids"] for r in model if r["decision"]=="CYCLE-UNREGISTERED"]==["structural.nanosleep_requested"]
    assert sum(r["decision"]=="TMA-WINDOWS" for r in model)==12
    x=require_count("r12_a_moral_reports.tsv",34);assert len({r["report_scoped_id"] for r in x})==34
    assert {(r["local_launch"],r["context"],r["stream"]) for r in x}=={("0","1","7")}
    assert len(require_count("r12_a_moral_groups.tsv",42))==42
    replay=require_count("r12_a_replay.tsv",44);assert sum(r["asset"]=="Moral fresh import" for r in replay)==34
    assert len({r["sha256"] for r in replay if r["asset"]=="CycleScope device"})==1
    assert len(require_count("r12_a_migration.tsv",10))==10 and len(require_count("r12_a_h1_syntax.tsv",48))==48
    assert sum(r["status"]=="present" for r in require_count("r12_a_case.tsv",16))==5
    flags=[r for _,r in table("r12_a_official.tsv") if r["id"].startswith("PCI-pci")]
    assert len(flags)==2 and all("私有" in r["rights"] and "NVIDIA L20" in r["result"] for r in flags)
    assert Decimal(287428640768-287416123392)/2**20==Decimal("11.9375")
    psrc=require_count("r12_a_p2p.tsv",30);assert sum("different orientation" in x["correction"] for x in psrc)==8
    licenses=[r for _,r in table("r12_a_licenses.tsv") if "4.4.0" in r["asset"]]
    assert len(licenses)==3 and {r["sha256"] for r in licenses}=={"9ed3a0344d6bf9f08420f268d8aa70f7e3930d248edc2cf1a8107a560b483433"}
    assert {r["ordinal"] for _,r in table("r12_a_source_rights.tsv")} >= {str(n) for n in range(1,20)}
    md=(D/"r12_a.md").read_text()
    for link in re.findall(r"\]\(([^() ]+)\)",md):assert (D/link.split("#")[0]).is_file(),link
    # R2 permits private field names and lookup status. Raw PCI numerics and the private input/time series stay at source.
    case=case_csv();header=case[3]
    protected={case[5][header.index("device__attribute_"+c)] for c in ("gpu_pci_device_id","gpu_pci_sub_system_id")}
    for r in flags:
        assert not any(token in r["result"] for token in protected)
    assert not any(token in md for token in protected)
    print(f"{len(decisions)} decisions; {len(bindings)} unique physical rows in {len(coverage)} source tables; 12,344 model coordinates; 184 exact ATH receipts; 34 independent report reimports.")
if __name__=="__main__":
    main()
