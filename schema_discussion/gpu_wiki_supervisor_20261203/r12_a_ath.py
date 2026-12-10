"""只从 README 允许的 get/topic/verify verb 复核。保留坐标、指纹和带级。"""
import os
import re
from concurrent.futures import ThreadPoolExecutor
from r12_a_common import *

ENV = {**os.environ, "PATH":"/opt/venv/python3.13.12/bin:/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE":"1"}
def query(args):
    raw = subprocess.check_output(["bash", "tools/query.sh", *args], cwd=KB, env=ENV)
    data = json.loads(raw)
    return data, digest(raw)

def main():
    sha = subprocess.check_output(["git", "-C", KB, "rev-parse", "HEAD"], text=True).strip()
    assert sha == ATH_SHA
    keys = {r["identity_or_group"] for _,r in table("r10_b_pending.tsv") if r["identity_or_group"].startswith(("i:","q:","pr:"))}
    for _,r in table("r06_b_corrections.tsv"):
        for k in re.findall(r"get ([^ ；;]+)", r["复核入口"]):
            keys.add(k)
        k = r["主键"].split("#")[0]
        keys.add(k)
    for _,r in table("r06_b_curves.tsv"):
        keys.update(r["事实主键"].split(","))
    for _,r in table("r06_b_registers.tsv"):
        keys.update([r["新cell"],r["对应dead"]])
    for _,r in table("r10_a_ath.tsv"):
        if r["id"] in {"ATH-3499","ATH-3500","ATH-3501","ATH-4724","ATH-4723","ATH-4722","ATH-4479","ATH-4794","ATH-3938","ATH-4473"}:
            u = re.search(r"b300kb://([^@\s；]+)",r["source_coordinate"])
            if u:keys.add(u[1])
    keys.update(["c:nvlink_p2p/a7903131","c:latency/0427abf3","i:redux.sync.max.f32/merged","f:warp_reduction/M030",
                 "q:arch/chip_scale.sm_count","q:arch/chip_scale.gpc_count","q:arch/issue_cost.tmem_ld.default.issue_occupancy_cyc"])
    # The parent of a curve may be an object with only individually addressable indexed entries.
    keys.discard("q:arch/issue_cost.tmem_ld.default.issue_occupancy_cyc.curve")
    def one(k):
        j,h=query(["get",k])
        assert j.get("found") and j["id"]==k, k
        s=j.get("claim","")
        if j.get("claim_file"):
            # The get response is the authority for this temporary full-claim output.
            s=Path(j["claim_file"]).read_text()
        nums = json.dumps(j.get("source_text",""), ensure_ascii=False) + " " + s
        markers = {
          "f:tcgen05_shift/M034":["16384"], "f:tcgen05_mma/M105":["ptxas"],
          "c:mma_shape_ext/35988d47":["45.53","46.51","45.5"],
          "p:data/gap_spec_v2.md":["E7", "5/5", "0/5"],
          "c:nvlink_p2p/105a39bd":["138.71","tmalocal"],
          "c:nvlink_p2p/a7903131":["30.24"],
          "d:compute_units_ext/f9baccad":["57408"],"d:compute_units_ext/c440793a":["61824"],
        }.get(k,[])
        assert all(w in nums for w in markers), (k,markers)
        return [k,sha,"get",j.get("kind"),j.get("confidence"),j.get("citation"),h,digest(s.encode())," ".join(markers) or "原键与引文","ATH 原授权受众；自写事实和坐标"]
    with ThreadPoolExecutor(4) as pool:
        rows=list(pool.map(one, sorted(keys)))
    write("ath", "id revision verb kind confidence citation response_sha256 claim_sha256 matched scope", rows)
    topicrows = []
    for topic in ["chip","compute","sync","formats","pending"]:
        j,h=query(["topic",topic])
        topicrows.append((topic,h,j.get("total",j.get("count",j.get("by_kind",{})))))
    j,h=query(["verify","--group","anchors"])
    assert "6219" in json.dumps(j) and "6177" in json.dumps(j)
    topicrows.append(("verify --group anchors",h,"6177+42=6219"))
    write("ath_topics","query response_sha256 official_result",topicrows)
if __name__=="__main__":
    main()
