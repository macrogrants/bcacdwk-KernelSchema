"""Propose an explicit destination or a scoped pending disposition for each subsequent specialized evidence unit."""
import csv,gzip,hashlib
import r03_b_source as S
import r03_b_reconcile as R
tables=[
 ('residual_facts','path','kind','value',None),('behaviour','path','evidence','value',None),('final_units','source','type','technical_operands',None),
 ('doxygen_facts','generated_source_path','kind','value',None),('cccl_ptx','source_doc','','ptx_spelling','programming/ptx/instruction-wrappers.md#version-and-target'),
 ('cccl_ptx_tests','source_test','','ptx_spelling','programming/ptx/instruction-wrappers.md#compile-tests'),
 ('manual_cells','source_path','','typed_value','programming/cute-cpp/kernel-configuration.md#vendor-tables'),
 ('sm103_tests','path','','mainloop_schedule','programming/cute-cpp/b300-blockscaled-gemm-layout.md#test-configurations'),
 ('flashinfer_dispatch','','','routine','programming/cuda-cpp/target-selection.md#flashinfer-benchmarks'),
 ('ncu_rules','','','rule','profile/nsight-compute（按实际原平台/采集版链接）#classifier-rules'),
 ('cula_author_rows','source','','operator_and_regime','库内算子案例的原设备计时行；按原卡/实际测法链接对应 CuTe/CUDA 主文'),
 ('flashinfer_b200_join','','','routine','库内算子案例 / NVIDIA_B200 / FlashInfer 0.6.2 / 原 benchmark 窗口'),
 ('flashinfer_b200_runs','','','run_header_line','库内算子案例 / NVIDIA_B200 / FlashInfer 0.6.2 / 运行覆盖'),
 ('tail_evidence','path','kind','value',None),
 ('correctness_cache','source','role','operation','programming/cuda-cpp/correctness.md#reference-cache'),
 ('leetcuda','readme','kind','technical_identifier','programming/cuda-cpp/kernel-configuration.md#leet-operators（计时行回原案例）'),
 ('migration_origins','canonical_source','kind','payload_pointer','按 r03_b_records.tsv 该 record 的 primary_topic 及原作者许可核定；迁移器字段归元数据'),
 ('target_actions','path','knowledge_status','payload_or_next','按 canonical_evidence 归相应主行；未证原目标的线索保持待核'),
]
with gzip.open(S.BASE/'r03_b_supplement_routes.tsv.gz','wt',compresslevel=3) as f:
 w=S.tsv(f,'table|source_row|exact_evidence_fingerprint|destination_or_disposition|boundary')
 for stem,pfield,kfield,vfield,fixed in tables:
  tab='r03_b_'+stem+'.tsv';path=S.BASE/tab
  if not path.exists():tab+='.gz';path=S.BASE/tab
  with (gzip.open(path,'rt') if tab.endswith('.gz') else open(path)) as s:
   for n,r in enumerate(csv.DictReader(s,delimiter='\t'),2):
    kind=r.get(kfield,'');stage='依据用途及原作用域预分；技术稿尚待编排'
    if fixed:dest=fixed
    else:
     dest,stage=R.route(r.get(pfield,''),kind,r.get(vfield,''),r.get('repo',r.get('canonical_repo','')))
     if '导入' in kind or '依赖' in kind or '构建' in kind:dest='programming/cuda-cpp/target-selection.md#build-inputs'
     if '文档' in kind or '原句' in kind:stage='文档/接口文字；适用版本、表头与原作语气回原句'
    fp=hashlib.sha256('\0'.join(str(v) for v in r.values()).encode()).hexdigest()[:24]; w([tab,n,fp,dest,stage])
