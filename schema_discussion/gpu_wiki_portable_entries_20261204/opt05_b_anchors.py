from pathlib import Path
import csv,gzip
D=Path(__file__).parent;P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki';W=Path.home()/'KernelSchema/gpu_wiki'
with gzip.open(D/'opt03_b_mapping.tsv.gz','rt') as f:records=list(csv.DictReader(f,delimiter='\t'))
by={(Path(r['old_path']).stem,r['old_fragment']):r for r in records}
checked=[]
def row(stem,old,target,frag,needle,fact,verification):
    src=by[stem,old];file=W/src['old_path'];assert '<a id="'+old+'"></a>' in file.read_text()
    dst=next(P.rglob(target+'-*.md'));idx=dst.read_text().index('<a id="'+frag+'"></a>');assert needle in dst.read_text()[idx:idx+18000],(old,frag,needle)
    checked.append([src['old_path']+'#'+old,src['old_line'],src['decision'],src['new_fragment'],str(dst.relative_to(P))+'#'+frag,fact,verification])
for key in ('fmha-bf16','fmha-fp16'):
 row('attention-cache-contracts',key,'E50002','contract','是否提供缓冲','原位 out；有 LSE 缓冲必写 log2；无缓冲 True 返回 (out,None)','opt05_b_extra.log')
row('attention-cache-contracts','fmha-fp8-per-token-head','E50002','fp8-visible-output','3.5','两个 E4M3 输入入口固定 flags、只写 out；-0.5 权重分母与 PV 不同舍入','opt05_b_source_run.log')
row('moe-routing-and-combine','bf16-fused-moe','E50004','contract','0.4375','三道 BF16 的独立对照，最后一次在两路合并后仍可辨别','opt05_b_extra.log')
row('b300-mxfp4-gemm','epilogue-oracle','E50001','epilogue-oracle','尾行的 128','合法 129×128×256，alpha=.25，旧C=D=2，主体9末行15','opt05_b_extra.log')
row('b300-mxfp4-gemm','dispatch','E50001','dispatch','16×64','K32 scale、K64 入口、K256 native，后备按 M 选 4 个 CTA tile','固定候选 mxfp4_forward / mxfp4_run')
row('b300-blockscaled-gemm-layout','source-nv-cpp-p23','E60001','example-89','59b61c60','旧修订 tile 128×128×768、固定 2×4×1；新修订运行时 cluster 与两种 tile。R03 merge 不是原先独有几何已保留的证据','两固定版本例89与 R18 修订来源表')
for a in ('source-run-build-p8-08','compile-target'):
 row('b300-blockscaled-gemm',a,'E70001','compile-target','OpError','三目标几何可过；4.4.0 对 103、103f 抛错；103a 成功','固定构建日志与 R18，教学 PTX 三目标另见 opt05_b_targets.log')
for a in ('select-35756e71b2aa','selector-dtype'):
 row('hopper-mma-operands',a,'E60005','selector-dtype','uint8_t A','普通 U8×S8 以及其余有序 INT8/INT32，旧父门和新叶门都要 A/B K-major','8 组独立 nvcc 测试 opt05_b_selector.log + 70 旧行核对')
for a,fact in [('rule-c-4','load sectors/requests>5 抑制后备'),('rule-d-5','store bytes/sector 严格<16'),('rule-e-6','long>3 且 DRAM read<10 为 E-high；原方法表缺该行'),('rule-e-7','缺 DRAM 或 ≥10 为 E-medium'),('rule-h-10','short>2 抑制后备'),('rule-m-16','long>2 且 DRAM read>30 可与后备共存'),('rule-mem-18','仅 C D E H 抑制后备')]:
 row('b300-classifier-decisions',a,'E40004','detail-3','E high',fact,'同版分类器与人工边界，opt05_b_source_run.log + opt05_b_verify.py')
row('b300-bf16-gemm','other-captures','E40001','other-captures','pos49','六份冷/热计数缺件；实际可知 API 驻留 2/6','R18 提取三树各六个位点，r18_fix_b_flashkda_trees.tsv')
# Match verified cases to the actual row anchor, also when old mapping pointed at the start of a section.
casefiles={r['old_fragment']:r for r in records if r['old_fragment'].startswith(('blf-','cuf-','dgf-','faf-','fif-','trf-','mlf-'))}
with (D/'opt05_b_case_checks.tsv').open() as f:cs=list(csv.DictReader(f,delimiter='\t'))
for r in cs:
    id=r['case'].lower();o=casefiles[id];p=Path(o['new_path']);e=p.name[:6];row(Path(o['old_path']).stem,id,e,id,r['case'],r['checked_runtime_axes_or_CLI']+'; active.max median '+r['active_max_median'], 'opt05_b_case_checks.tsv fixed manifest, runner and raw reference')
with (D/'opt05_b_anchor_delta.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['old_anchor','old_line','r03_action','r03_landing','actual_r05_landing','answer','evidence']);w.writerows(checked)
print(len(checked))
