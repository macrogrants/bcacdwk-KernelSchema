from collections import defaultdict
from pathlib import Path
from r09_b_common import D,rows,dump
from r11_a_source import spans
P={'cuda':'programming/cuda-cpp/target-selection.md','cute':'programming/cute-cpp/kernel-configuration.md','dsl':'programming/cute-dsl/b300-blockscaled-gemm.md','ptx':'programming/ptx/b300-blockscaled-mma.md','sass':'programming/sass/b300-blockscaled-mma.md','test':'programming/cuda-cpp/correctness.md'}
SOURCE={'cuda':P['cuda']+'#source-contracts','cute':P['cute']+'#tiled-operations','dsl':P['dsl']+'#source-contracts','ptx':P['ptx']+'#source-spellings','test':P['test']+'#test-contracts'}
def main():
 c=defaultdict(list)
 def here(tab,answer,key,limit,r):
  c[(tab,answer,key,limit)].append(r)
 for i,r in rows('r11_a_operators.tsv'):
  name=r['operator'];p='programming/cuda-cpp/'+('b300-mxfp4-gemm' if name=='mxfp4_gemm' else 'l20d-operator-contracts')+'.md'
  here('r11_a_operators.tsv',p+'#'+('input-contract' if name=='mxfp4_gemm' else name.replace('_','-')),name+' 的输入、参考、候选和验收覆盖到哪一层','同名跨批按原合同；原数据权限分别核。',i)
 for i,r in rows('r11_a_source_facts.tsv.gz'):here('r11_a_source_facts.tsv.gz',SOURCE[r['stack']],r['stack']+' '+r['kind'],'只写可核原行局部意义；未给运行结果的测试仍是测试定义。',i)
 for i,r in rows('r11_a_history.tsv'):
  src=r['original_target'];desc=r['disposition'];arch=src.split('/')[1]
  if desc in ('非指定编程平台或语言','其他前端段；独立观察回原栈'):p='排除：语言/平台；硬件工具另核'
  elif desc in ('合成症状导航','原来源导航/框架或者整负载边界'):p='原记录导航或原案例；不作独立编程结果'
  elif desc=='跨卡片/Profiling 解释':p='R10A/R11B 对应原卡或工具页'
  else:
   sym=r['problem_or_heading'].lower();st='cute-dsl' if 'cutedsl' in src else 'ptx' if any(s in sym for s in ('tcgen','ptx','mma','tmem')) else 'cuda-cpp';p=f'programming/{st}/historical-techniques.md#{arch}'
  here('r11_a_history.tsv',p,arch+' / '+desc,'保留该记录的原目标与手稿层级、同一源区间和权限。',i)
 for tab,route,statement in [
 ('r11_a_cccl.tsv',P['ptx'].replace('b300-blockscaled-mma','instruction-wrappers'),'CCCL 重载/guard 如何按照家族与参数查'),
 ('r11_a_build_matrix.tsv',P['ptx'],'某个具体输入在哪几个 10.3 目标生成 cubin'),
 ('r11_a_manual.tsv',P['ptx'],'哪个章节定义了操作数与集体协议'),
 ('r11_a_real_kernels.tsv',P['sass'],'报告内哪一个函数、PC、原行可互相找到'),
 ('r11_a_cutlass_manual.tsv',P['cute'],'固定手册、API 版本及章节'),
 ('r11_a_project_docs.tsv',P['cuda'],'库项目的文档/接口或归属'),
 ('r11_a_targets.tsv.gz',P['cuda'],'源目标是执行 gate、预处理条件或名称'),
 ('r11_a_generated_facts.tsv.gz',P['cute'],'旧 HTML 所属版本的局部源事实'),
 ('r11_a_remaining_facts.tsv.gz',P['cuda'],'源码中的额外调用、实例或条件'),
 ('r11_a_last_facts.tsv.gz',P['cuda'],'末端工具/源实体的技术约束、参数与作用域')]:
  for i,r in rows(tab):
   if tab=='r11_a_cccl.tsv':sub=r['family'].replace('_','-')
   elif tab=='r11_a_build_matrix.tsv':sub='build-target'
   elif tab=='r11_a_real_kernels.tsv':sub='report-source'
   elif tab=='r11_a_manual.tsv':
    sub='isa-rules' if r['authority'].startswith('PTX') else 'opcode-table'
   elif tab=='r11_a_targets.tsv.gz':sub='target-evidence'
   else:sub='versioned-sources'
   true_route=P['sass'] if tab=='r11_a_manual.tsv' and sub=='opcode-table' else route
   here(tab,true_route+'#'+sub,statement,'归并到技术问题段；保留版本与逐项逆查。',i)
 for tab,col in [('r11_a_ath.tsv','main_anchor'),('r11_a_h3.tsv','candidate_anchor'),('r11_a_r10_resolution.tsv','proposed_resolution')]:
  for i,r in rows(tab):
   p=r[col]
   if p.startswith('R10 '):p='R10 原字段；非指定编程目标'
   here(tab,p,'原键、术语、应用条件与证据层级','主文按本主题；交叉资料保留原卡、原类计量/名称与授权。',i)
 out=[]
 for (tab,p,q,limit),ns in c.items():out.append([p,q,tab,len(ns),spans(ns),limit])
 dump('r11_a_page_shards.tsv.gz','candidate_page_or_disposition reader_question actual_R11_table records physical_starts limit',out)
 print('page selectors',len(out))
if __name__=='__main__':main()
