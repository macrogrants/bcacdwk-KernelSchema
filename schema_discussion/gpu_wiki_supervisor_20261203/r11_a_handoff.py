"""按每个原仓、原分片和逐载体给 R12/13/15 具体读取入口。"""
from collections import defaultdict,Counter
from pathlib import Path
import hashlib
from r09_b_common import D,rows,dump
from r11_a_source import spans,NON,GEN
def digest(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
def main():
 rr={r['repo']:r for _,r in rows('r09_b_h1_locks.tsv')};f=defaultdict(list);counts=defaultdict(Counter);ts=defaultdict(lambda:defaultdict(list));fr=defaultdict(set)
 for i,r in rows('r11_a_source_files.tsv.gz'):
  rp=r['repo'];f[rp].append(i);counts[rp][r['R11_disposition']]+=1
  if r['source_facts_span']:
   a,b=map(int,r['source_facts_span'].split('-'));fr[rp].add((a,b))
 for tab,col in [('r11_a_remaining_sources.tsv.gz','repo'),('r11_a_project_docs.tsv','repo'),('r11_a_history.tsv',None),('r11_a_generated_headers.tsv.gz','repo'),('r11_a_cutlass_manual.tsv','repo'),('r11_a_targets.tsv.gz','repo')]:
  for i,r in rows(tab):ts[r[col] if col else '.'][tab].append(i)
 notes={'cutlass':'依架构和版本核 3.x collective/2.x 接口、layout/shape、SM103 operator 和 TEST；相同源码跨父锁可合并。','cccl':'63 个 PTX 家族逐重载核定义；通用 cuda::std compatibility 和 CUDA extended API 分开。','flashinfer':'C++ JIT 和 CuTe DSL runner 取不同分发，查实际 tactic；55×8 支持表、B200 作者日志另归原设备。','DeepGEMM':'按 SM90/100 选择 scale 表示及其转置/对齐；低精度与 grouped/masked 分开。','FlashMLA':'原文给 dense/sparse、decode/prefill、heads 与 KV dtype 的支持矩阵；按同版 kernel 分发核。','flash-attention':'按 SM90 或 SM100 与 causal/varlen 分支确定 tile、调试 flag 和源指令；R2P 的作者时间限原算子。','quack':'CuTe DSL reduction/GEMM 的目标、dtype 与 shape 定 kernel；旧 trace.py 的 ImportError 转实际 iket tracing。','cutex':'CuTe DSL 的 warp ring 诊断按每 CTA 分配、每 warp segment、8 B 对齐；调试读数归原板。','cute-gemm':'根仓许可未明；其 3rd 下携带的有明示许可实现按原文件/版本单判，教程代码正文参照独立证据。','cuLA':'按目标与序列是否变长选择 chunk state / output；作者时间区分 kernel-only 与 wrapper 及原 GB300 标签。','LeetCUDA':'逐算子的标量、向量与 packed 路径需核 dtype/launch；作者展示整核运行时间不作硬件单指令计量。','ffpa-attn':'在固定版本的 attention 入口、head/tile 约束及 named barrier 枚举按类查。','HGEMM':'HGEMM 的 tile 与 half/packed 实现逐变体；源包 GPL 组件和下层 CUTLASS BSD 分列。','hpc-ops':'fused MoE/sampler 的 CUDA Graph NVTX projected durations 与 eager CUDA event 是不同窗口。','nccl':'通信 API 逐 rank、stream、buffer 建立；tuner callback 依 V1…V4 的签名查。多卡工具结果原设备保留。','nixl':'传输 backend 的注册、request、completion 边界与 CUDA 计算分开；Meson/依赖不作设备性能。','cutlass_fpA_intB_gemm':'浮点 activation、量化 integer 权重与 scale、layout 的 CUTLASS 扩展；该子仓有自己的 CUDA 构建和测试。','libflash_attn':'独立 CUDA attention 子仓的 launch/参数按其 gitlink；另带 CUTLASS 下一层再核。','KernelWiki':'PR 摘录/供应商文件按实际文件头，未明权利只定位；可核的 CUDA/头分片回实际 upstream。','modern-gpu-programming-for-mlsys':'根文档与 TIRx 教程分开；第三方资料未见许可时仅定位。','.':'AKA 主仓负责工具、硬件 schema 与迁移记录；程序本体按各自子项目及原证据读。'}
 repos=[]
 for rp,r in rr.items():
  c=rp.split('/')[-1];detail=notes.get(c) or ('宿主通用工具、ABI 或工程依赖；其 API 名称不产生单 GPU kernel 结论。' if c in GEN else '本项目主要实现非指定语言、硬件或其编译器；独立硬件读数、性能和工具回原 R10/R11B。具名指定子仓按自己的锁另列。')
  refs=' | '.join(t+':'+spans(ns)for t,ns in sorted(ts[rp].items()))
  repos.append([rp,r['rev'],r['verified_blobs'],r['verified_gitlinks'],detail,r['root_license'],spans(f[rp]),sum(b-a+1 for a,b in fr[rp]),refs,r['file_shard'],r['relation_shard']])
 dump('r11_a_repositories.tsv','repo rev blob_paths gitlinks reader_fact_or_scope root_rights file_table_rows distinct_concrete_facts_at_this_lock R11_additional_rows original_rights_index original_relation_index',repos)
 proj={
 'behaviour':'r11_a_relation_members.tsv.gz','cccl':'r11_a_cccl.tsv','chain':'r11_a_五栈读稿.md','contracts':'r11_a_source_facts.tsv.gz','contract_coverage':'r11_a_source_files.tsv.gz','correctness_cache':'r03_b_correctness_cache.tsv.gz','coverage':'r11_a_repositories.tsv','cula':'r03_b_实取.md','dispositions':'r11_a_source_files.tsv.gz','doxygen':'r11_a_generated_headers.tsv.gz','final_units':'r11_a_relation_members.tsv.gz','flashinfer':'r03_b_实取.md','leetcuda':'r03_b_实取.md','manual':'r11_a_cutlass_manual.tsv','migration':'r11_a_history.tsv','mixed':'r11_a_source_files.tsv.gz','ncu_rules':'r11_b.md','old':'r11_a_history_sections.tsv.gz','open':'r11_a_last_sources.tsv.gz','record':'r11_a_history.tsv','remaining':'r11_a_source_files.tsv.gz','reports':'r11_b.md','residual':'r11_a_relation_members.tsv.gz','routes':'r11_a_relation_groups.tsv.gz','sm103':'r11_a_五栈读稿.md','supplement':'r11_a_relation_members.tsv.gz','tail':'r11_a_remaining_facts.tsv.gz','target':'r11_a_targets.tsv.gz'}
 bs=[]
 for i,r in rows('r09_b_shards.tsv'):
  tab=r['table'];route='';resp=''
  if r['batch']=='R03B':
   name=tab.removeprefix('r03_b_');route=next((v for k,v in proj.items()if name.startswith(k)),'');assert route,tab;resp='R11A；工具 R11B'
  elif r['batch'] in ('R07A','R08A'):route='r11_a_manual.tsv / r11_a_build_matrix.tsv / r11_a_五栈读稿.md' if any(k in tab for k in ('manual','build','compile','dsl','programming','case0','34','locator','sources','archive','gap','license','window')) else 'r10_b_h3_observations.tsv.gz / r10_b_model.tsv.gz';resp='R11A 或原 R10A/B'
  elif r['batch'] in ('R07B','R08B'):route='r09_b_debug.tsv / r11_b.md / r10_b_h3_observations.tsv.gz';resp='R11B / R10B，编程只引同函数关联'
  elif r['batch']=='R03A':route='r11_a_r10_resolution.tsv / r10_a.md / r10_b.md';resp='R10A/B 原卡/微测，转来的软件常量单列'
  else:route='r11_a_ath.tsv / r11_a_ath_cross.tsv.gz / r10_b_h2_coverage.tsv.gz';resp='H2 硬件、计量与编程逐实名键'
  last=0;count=0
  for line,_ in rows(tab):last=line;count+=1
  assert count==int(r['data_records']),(tab,count,r['data_records'])
  bs.append([i,tab,r['batch'],count,last,digest(D/tab),route,resp,'完整遍历该讨论分片；原数据已在对应的专门表、源层事实和正式责任内处置。'])
 dump('r11_a_batches.tsv','R9_shard_row original_table batch records_checked last_physical_record_start sha256 concrete_destination owner_or_scope reading_level',bs)
if __name__=='__main__':main()
