"""Rebuild the two-reader ATH receipt delta and the frozen union from the authorized verbs."""
import csv
import gzip
import hashlib
import io
import json
import re
import shlex
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
W = D / "r14_sample/gpu_wiki"
Q = Path.home() / "athanor/b300kb/tools/query.sh"
HEAD = "4b36474c3b9525e96d13427d5a241792c306bb60"
assert subprocess.check_output(["git", "-C", Q.parents[2], "rev-parse", "HEAD"], text=True).strip() == HEAD

def table(name):
    path = D / name
    with (gzip.open(path, "rt") if path.suffix == ".gz" else path.open()) as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def save(name, cols, rows):
    data = io.StringIO()
    w = csv.writer(data, delimiter="\t", lineterminator="\n")
    w.writerow(cols.split())
    w.writerows(rows)
    b = data.getvalue().encode()
    (D/name).write_bytes(gzip.compress(b, mtime=0) if name.endswith(".gz") else b)

def query(args):
    b = subprocess.check_output(["bash", str(Q), *args])
    return json.loads(b), hashlib.sha256(b).hexdigest()

old_b = {r["uid"]:r for r in table("r13_b_ath.tsv.gz")}
old_a = {r["key"]:r for r in table("r13_a_upstream.tsv.gz") if r["source_line"].startswith("r10_b_h2_coverage.tsv.gz:")}
assert set(old_b) == set(old_a) == {r["atom"] for r in table("r06_a_exact.tsv")} and len(old_b) == 4842
receipts = table("r14_仲裁_ATH回执.tsv")
by_search = defaultdict(list)
for row in receipts:
    by_search[(row["查询文本"],row["主题过滤"],row["类型过滤"],row["limit"])].append(row)
diff = {}
grid_rows = []
counts = Counter()
formats = 'hardware/nvidia/B300_hardware_datasheet.md#payload-'
inst = 'microbench/nvidia/B300/instructions.md#'
warps = 'microbench/nvidia/B300/warp-collectives.md#'
for (term,topic,kind,limit),members in by_search.items():
    args = ["search",term,"--kind",kind,"--limit",limit]
    if topic:
        args += ["--topic",topic]
    result,search_sha = query(args)
    new = {r['id']:n for n,r in enumerate(result['results'],1) if r['id'] not in old_b}
    assert set(new) == {m["UID"] for m in members}
    for m in members:
        uid = m["UID"]
        answer,get_sha = query(["get",uid])
        assert uid == answer["id"] and answer["found"] and uid not in diff
        assert int(m["返回位置"]) == new[uid] and m["search_sha256"] == search_sha and m["get_sha256"] == get_sha
        key = uid.split('/')[-1]
        if uid.startswith('c:grid_sched/'):
            source = answer["source_text"]
            s = source["text"]
            # One official source_text ends partway through argv. Read only the named complete fields.
            def col(k):
                return json.loads(re.search(r'"'+k+r'"\s*:\s*("[^"]*"|[0-9.]+)',s).group(1))
            n,wall,cta,mode = [col(x) for x in ["G2_ncta","m_wall_us_med","m_cta_us_max","G3_imbalance"]]
            partial = bool(source.get('excerpt'))
            who = '本行正式 get 的源段尾部节选，未读到 GPU 序号和 repetitions' if partial else '原报 GPU5、5 次'
            shape = f"plain_multi_wave，{n} CTA×128，232448 B 动态 SMEM/block，1 CTA/SM，148 slots，{mode}，{who}"
            units = f"m_wall_us_med={wall} µs；m_cta_us_max={cta} µs；m_util={col('m_util')}（原比例）"
            anchor = warps+'grid-'+key
            grid_rows.append((n,mode,wall,cta,col('m_util'),uid,key,partial))
            tk = 'sync'
        elif uid.startswith('c:'):
            v = json.loads(answer["claim"])
            phase = v['provenance']['phase']
            op, conc = v['U2_instr'],v['U5_conc']
            shape = f"GPU{v['provenance']['gpu']}；{phase}；{op}/{v['U3_fmt']}，{conc['nthreads']} threads，mask={conc['mask']}，活动 warps={conc['warps']}，schedulers={conc['schedulers']}，累加器={v['U4_ilp_accumulators']}，{v['U6_dep_shape']}，{v['U7_coexist']}，{v['U8_predication']}"
            units = f"{v['m1_throughput_op_per_cyc_sm']} op/cyc/SM；{v['m3_issue_occupancy_cyc_per_unit_per_warp']} cyc/unit/warp"
            if v['m1b_elem_per_cyc_sm'] is not None:
                units += f"；{v['m1b_elem_per_cyc_sm']} elem/cyc/SM"
            if v['m5_coexist_degradation']:
                cv=v['m5_coexist_degradation']
                units+=f"；solo/coex {cv['solo_cyc_per_unit']}/{cv['coex_cyc_per_unit']} cyc/unit"
            partial = False
            anchor = inst+op.lower()+'-'+key
            tk = 'compute'
        else:
            shape = "紧凑数值 payload 逻辑宽度；scale/padding/事务独立"
            units = f"{answer['value']} {answer['unit']}"
            anchor = formats+key.split('.')[-1]
            partial = False
            tk = 'formats'
        diff[uid]=(m['提出者'],shlex.join(args),len(result['results']),new[uid],tk,kind,uid,answer['confidence'],shape,units,anchor,'claim 完整；source_text 尾段截取' if partial else '选定字段完整',answer['citation'],get_sha,HEAD,search_sha,answer.get('claim_chars',''),hashlib.sha256(answer.get('claim','').encode()).hexdigest(),answer.get('source_text',{}).get('lines',''),answer.get('source_text',{}).get('chars',''),len(answer['source_text']['text']) if 'text' in answer.get('source_text',{}) else '',answer.get('source_text',{}).get('excerpt',False) if 'source_text' in answer else '')
        counts[(tk,kind)] += 1
save("r14_a_ath_delta.tsv","reviewer search returned_count position native_topic kind uid confidence condition observed_units primary_in_A_and_B source_scope citation get_sha256 ath_head search_sha256 full_claim_chars full_claim_text_sha256 source_span_lines source_span_chars displayed_span_chars source_span_excerpt",diff.values())
# The two precision UIDs existed in R13. Preserve that history and give their current reader rows.
card='hardware/nvidia/B300_hardware_datasheet.md#'
fp4base='q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2E'
peaks={}
model_rows=[]
for suffix,anchor in [('fp4_nvfp4_mxf4_blockscale','fp4-blockscale-model'),('fp4_e2m1_dense','fp4-e2m1-model')]:
    uid=fp4base+suffix
    ans,digest=query(['get',uid])
    assert uid in old_a and ans['id']==uid and ans['value'] in (4582,9164) and not ans.get('unit')
    peaks[uid]=card+anchor
    model_rows.append(('get '+uid,ans['value'],'','TFLOPS','原 get 无单独 unit；derive 的 per_precision.fp4.unit 与字段族相互印证',ans['confidence'],ans['provenance'],peaks[uid],digest))
for precision in ['fp4','bf16']:
    for form in ['ss','ts']:
        args=['derive','peak_tflops','--precision',precision,'--operand-form',form]
        ans,digest=query(args)
        modeled=ans['gemm_peak_by_operand_form']['per_operand_form'][form]['peak_tflops'][precision]
        basis=ans['per_precision'][precision]
        assert (ans['inputs']['sm_count']['value'],ans['inputs']['tensor_ghz']['value'])==(148,1.902)
        if precision=='fp4':assert {r['value'] for r in basis['cross_check']['stored']}=={4582,9164}
        model_rows.append((shlex.join(args),modeled,basis['unit'],basis['unit'],'148 SM×1.902 GHz；SS由shared供A；TS模型通过cp供A','derived',f"raw={basis['peak_tflops']}；pipe=64.4 cyc/tile-mma；cp≈72 cyc/cp",card+('fp4-blockscale-model' if precision=='fp4' else 'tensor-core'),digest))
save('r14_a_fp4_models.tsv','exact_verb value raw_unit interpreted_unit unit_or_operand_basis grade provenance actual_anchor returned_sha256',model_rows)
union=[]
for uid in sorted(set(old_b)|set(diff)):
    if uid in diff:
        d=diff[uid]
        union.append((uid,'R14 '+d[0],d[10],d[10],d[7],d[12],'',''))
    else:
        a=old_a[uid]; b=old_b[uid]
        union.append((uid,'R13',peaks.get(uid,a["formal_anchors"]),peaks.get(uid,b["primary"]),b["evidence_class"],b["authorized_source"],a["formal_anchors"],b["primary"]))
assert len(union)==4857
save("r14_a_ath_union.tsv.gz","uid first_baseline A_route B_route grade citation original_R13_A original_R13_B",union)
coverage=[]
for r in table('r06_a_topic_coverage.tsv'):
    topic,kind=r['topic'],r['kind']; orig,old=int(r['native']),int(r['certified_native'])
    n=counts[(topic,kind)]
    coverage.append((topic,kind,orig,old,n,old+n,orig-old-n))
assert sum(r[2] for r in coverage)==6219 and sum(r[5] for r in coverage)==4857
save('r14_a_ath_coverage.tsv','native_topic kind formal_count previously_named reviewer_new named_union previous_requests_still_unnamed',coverage)
rows=[]
for n,mode,wall,cta,util,uid,key,partial in sorted(grid_rows):
    modezh='均匀' if mode=='uniform' else '单个长尾，其余 CTA 早退'
    rows.append(f'| <a id="grid-{key}"></a>{n} | {modezh} | {wall:g} | {cta:g} | {util:g} | `get {uid}` |')
body="""<a id="grid"></a>

### 网格尾部：最后一波只有一个 CTA 时多久结束？

ATH 的普通多波次网格（`plain_multi_wave`）没有跨 CTA 同步，每 CTA 128 threads、动态共享内存 232,448 B，限制为 1 CTA/SM，全卡 148 个槽。取 `work_iters_ffma=20000`。下表分别列整个 kernel 的 `m_wall_us_med`、单 CTA 的最长用时与原探针的利用率。四个长尾格是 GPU5 各 5 次。185 CTA 的均匀格能读到这三个结果及形状，其正式返回保留了完整 claim，附带源段在 argv 尾截取，未给出该行的 GPU 序号与重复数。

| CTA 数量 | 负载分布 | 整核 wall 中位（µs） | 最长 CTA（µs） | 利用率（原比例） | 授权原键 |
|---|---|---:|---:|---:|---|
"""+'\n'.join(rows)+"""

148→149 跨过一波的容量，单长尾组的 wall 中位仍约 696 µs，最长 CTA 已用去约 690 µs。185 个均匀 CTA 的第二波有 37 个 CTA，wall 中位为 144.96 µs。估 tail 时应先知道 CTA 的工作量分布，两种负载的波数本身不足以预测时间。

"""
page=W/'microbench/nvidia/B300/warp-collectives.md'; s=page.read_text()
start='<a id="grid"></a>'; end='<a id="lookup"></a>'
if start in s: s=s[:s.index(start)]+s[s.index(end):]
page.write_text(s.replace(end,body+end))
