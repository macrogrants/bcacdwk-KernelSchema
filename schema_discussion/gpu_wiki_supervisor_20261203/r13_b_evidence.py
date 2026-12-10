"""Index demonstrable cross-page edges by the object that establishes them."""
from collections import defaultdict
from r13_b_catalog import *
def graph():
 edges=[]
 def add(origin,dest,relation,key,where,limit):
  edges.append([origin,dest,relation,key,where,limit])
 for i,r in rows('r12_b_build.tsv'):
  if not r['cubin_sha256']:continue
  k=r['target']+' / '+r['cubin_sha256']+' / mangled SHA '+r['function_sha256']
  add(a(CPP,'example-89'),a(ISA,'build-target'),'同一编译输入与分支',k,f'r12_b_build.tsv:{i}',r['ptx_sha256'])
  add(a(ISA,'build-target'),a(SASS,'same-cubin'),'同一模块完整函数',k,f'r12_b_build.tsv:{i}',r['relative_pcs'].split(',')[0]+'；8+8 个静态位置，无逐条指令映射或动态次数')
 for i,r in rows('r08_a_dsl.tsv'):
  if not r['cubin_sha256']:continue
  k=r['requested_target']+' / '+r['archive_relative']+' / '+r['cubin_sha256']
  add(a(DSL,'compiled-modules'),a(SASS,'same-cubin'),'同一 DSL 产物',k,f'r08_a_dsl.tsv:{i}',r['ptx_sha256']+'；各自完整对象，未实跑')
 real={r['report_sha256']:(i,r) for i,r in rows('r11_a_real_kernels.tsv')}
 for i,r in rows('r11_b_pc.tsv'):
  j,rr=real[r['sha']]
  if not rr['same_entry_PTX']:p=a(BF,'hotspots');s=a(SASS,'report-limits');what='本报告静态 SASS；所选地址没有 PTX/源行'
  elif 'umma' in r['report']:p=a(CP,'umma');s=a(SASS,'report-source');what='本报告源行、PTX 与 SASS'
  elif 'calibration' in r['report']:p=a(BF,'tma-byte-calibration');s=a(SASS,'report-source');what='本报告 PTX、依赖头坐标与 SASS；发行头证据到构建配方'
  else:
   p=a(CP,'traffic-window');s=a(SASS,'report-source')
   what='本报告 PTX、依赖头坐标与 SASS；发行头证据到构建配方' if 'tma' in r['report'] else '本报告源行、PTX 与 SASS'
  k=r['sha']+' / 0:1:7 / '+rr['kernel']+' / '+r['first_PC']+' / '+r['ordered_PC_list_sha256']
  add(p,s,what,k,f'r11_a_real_kernels.tsv:{j} | r11_b_pc.tsv:{i}',str(r['selected_PC_count'])+' 个所选静态地址；无逐 PC 动态值')
 for i,r in rows('r11_b_private.tsv'):
  name=r['operator']
  if name=='mxfp4_gemm':
   begin=a(MX,'dispatch');end=a(PR,'launch')
  else:begin=oper(name);end=a(PR,'other-operators')
  add(begin,end,'同候选树与同 case；各 capture 的具名 launch',r['sha256']+' / case '+r['case'],f'r11_b_private.tsv:{i}','原有权读者按 header、单位和 NVTX/launch 行复核；正确性与采集非同时')
 dump('r13_b_evidence_edges.tsv.gz','section reciprocal_section relation joined_object original_location limit',edges)
if __name__=='__main__':graph()
