"""Join all H4 reader selectors to R13 addresses. Keep R12 corrections and public/private scopes attached."""
from collections import Counter,defaultdict
from r13_b_routes import *
from r13_b_catalog import *
import itertools
his={r['record']:(r['primary'],r['disposition']) for _,r in rows('r13_b_history.tsv.gz')}
xhist={r['id']:r for _,r in rows('r13_b_history.tsv.gz')}
xcl={int(r['r11_resolution_line']):r for _,r in rows('r12_b_exclusions.tsv')}
h3_ref={r['source']:r for _,r in rows('r11_a_h3_sources.tsv')}
h3_nopub={'E07','E08','E09','E10','E12','E13','E16','E17','E19'}
a_routes={r['source_line']:r for _,r in rows('r13_a_upstream.tsv.gz')}
a_named={r['key']:r for source,r in a_routes.items() if source.startswith('r10_b_h2_coverage.tsv.gz:')}
a_originals={r['row_id']:r for _,r in rows('r13_a_records.tsv.gz')}
def h3_source(r):
 k=r['source']
 if k=='NV.bblog':return a(CARD,'execution-limits'),'两独立原行分别入执行组织与通信，见 R11 H3 4–5 行'
 if k=='NV.occup':return a(CARD,'execution-limits'),'版本化 occupancy 模型，原机实际资源另证'
 if k in h3_nopub:return '',r['use_state']+'；'+r['remaining_scope']
 if k=='E11':return a(BF,'other-captures'),'仅作者实验决策/汇总；六个未公开文件无单独结果'
 if k=='E14':return a(KERN,'target-evidence'),'版本支持声明；运行或新增性能仍缺'
 if k=='E15':return a(ISA,'operands'),'作者 ISA 审计；与原规范对照，真机未得'
 if k=='E18':return a(CARD,'interconnect'),'仅 DCGM 插件的检查条件；链路原始矩阵未得'
 return norm(r['destination'].split(' | ')[0]),r['use_state']+'；'+r['rights']
def arow(n,i,r):
 if n=='r11_a_operators.tsv':return oper(r['operator']), '原权限下自述合同与原函数，原时长、原输入不转出'
 if n=='r11_a_history.tsv':return his[r['record']]
 if n=='r11_a_cccl.tsv':return a(WRAP,r['family'].replace('_','-')),'签名、guard、ISA、wrapper 原定义行一起核'
 if n=='r11_a_build_matrix.tsv':return a(ISA,'build-target'),'具体形式 × ptxas 版本；三个目标成功与拒绝并列'
 if n=='r11_a_real_kernels.tsv':return a(SASS,'report-source' if r['same_entry_PTX'] else 'report-limits'),'逐份报告 SHA、函数和本报告 PC'
 if n=='r11_a_manual.tsv':return (a(ISA,'operands') if r['authority'].startswith('PTX') else a(SASS,'opcode-model')),'官方版本化章节，逐式自述，在本目标的 lowering 另核'
 if n=='r11_a_ath.tsv':return norm(r['main_anchor']),'原 UID、用途、原方法和更正；受限自述'
 if n=='r11_a_h3.tsv':
  if r['R11_or_cross'] in ('r10_a.md','r10_b.md'):
   aa=a_routes['r09_b_h3_facts.tsv:'+r['R9_row']]
   return aa['formal_anchors'],aa['usable_statement_or_disposition']+'；按 A 定版专题'
  return norm(r['candidate_anchor']),'回独立来源及原事实依据；保留 R12 命题覆盖'
 if n=='r11_a_r10_resolution.tsv':
  if i in xcl:return '',xcl[i]['source_eligibility']+'；'+xcl[i]['implementation']
  if r['id'] in ('HIT-442','HIT-443','HIT-444'):return a(H100,'other-cards'),'QuACK 作者报告的方法及原版本；不得归入本页 H100 PCIe 原 launch'
  return norm(r['proposed_resolution']),r['disposition']
 return row_fact(r)
def selectors():
 for _,r in rows('r11_a_source_files.tsv.gz'):file_index[r['repo'],r['path']]=(r['license'],r['R11_disposition'])
 bytab=defaultdict(dict); qmeta={}
 for i,r in rows('r11_a_page_shards.tsv.gz'):
  qmeta[i]=r
  dest=bytab[r['actual_R11_table']]
  for phys in unpack(r['physical_starts']):assert phys not in dest;dest[phys]=i
 parts=defaultdict(list)
 for tab,sel in bytab.items():
  for phys,r in rows(tab):
   q=sel.pop(phys)
   dest,why=arow(tab,phys,r)
   parts[q,dest,why].append(phys)
  assert not sel
 out=[]
 for (q,d,why),ix in sorted(parts.items()):
  r=qmeta[q];out.append([q,r['reader_question'],r['actual_R11_table'],d,why,len(ix),spans(ix)])
 assert len(qmeta)==277 and sum(len(v) for v in parts.values())==sum(int(r['records']) for r in qmeta.values())
 dump('r13_b_questions.tsv.gz','physical_r11_selector question underlying_table primary disposition records physical_underlying_starts',out)
 print('selectors',len(qmeta),'partitions',len(out),flush=True)

def topic_lookup():
 prog={r['atom']:i for i,r in rows('r11_a_ath.tsv')}
 cross={r['atom']:r for _,r in rows('r11_a_ath_cross.tsv.gz')}
 out=[]
 for i,r in rows('r11_a_ath_lookup.tsv.gz'):
  k=r['native_atom'];assert (k in prog)!=(k in cross)
  out.append([k,'Programming 主段' if k in prog else '原类主段',norm(r['original_anchor']),r['native_confidence'],r['own_frozen_evidence'],r['R10_factual_rows'],r['source'],('r11_a_ath.tsv:'+str(prog[k])) if k in prog else cross[k]['primary']])
 assert len(out)==4842 and len(prog)==417
 if (D/'r13_a_upstream.tsv.gz').exists():
  the_a={r['key']:r for _,r in rows('r13_a_upstream.tsv.gz') if r['source_line'].startswith('r10_b_h2_coverage.tsv.gz:')}
  assert len(the_a)==4842
  for record in out:
   original=record[2]
   if original.startswith(('microbench/','hardware/')):record[2]=the_a[record[0]]['formal_anchors']
   record.append(the_a[record[0]]['usable_statement_or_disposition'] if not record[2] else '具名键保留自己的原返回与原受众')
 dump('r13_b_ath.tsv.gz','uid owner primary evidence_class original_receipt r10_physical_rows authorized_source native_primary_or_program_record disposition',out)
 dump('r13_b_sources.tsv','source origin release primary disposition fixed_rights original_facts',([r['source'],r['origin'],r['release'],*h3_source(r),r['rights'],r['R11_H3_row_ranges']] for r in h3_ref.values()))

def profile():
 out=[]
 for i,s in rows('r11_b_shards.tsv'):
  for j in unpack(s['physical_data_lines']):
   r=prows[s['ledger']][j]
   tag=s['read_draft'].partition('#')[2]; d=norm(s['primary_page_or_existing_owner']);why='按原判读和实际条件合并'
   tab=s['ledger']; k=''
   if tab=='r11_b_private.tsv':
    k=r['operator']+' / '+r['case']
    d=a(PR,'launch' if r['operator']=='mxfp4_gemm' else 'other-operators')
    why='只给单位、行身份、核对状态及计数；原值留原 case'
   elif tab=='r11_b_private_contracts.tsv':
    k=r['operator_path'].rstrip('/').rsplit('/',1)[-1];d=oper(k);why='回本算子合同；无原报告的状态不生成采集版本'
   elif tab in ('r11_b_reports.tsv','r11_b_pc.tsv'):
    k=r['sha']; rr=reps[k];fam=rr['family']
    if tab=='r11_b_pc.tsv':d=a(SASS,'report-limits' if int(rr['with_PTX'])==0 else 'report-source')
    else:d=a(BF,'tma-byte-calibration' if 'calib' in rr['report'] else 'one-launch') if 'gemm-profile' in rr['report'] else a(CP,'umma' if 'umma' in r['report'] else 'traffic-window')
    why='报告 SHA + action + 同函数地址；聚合值只归原 launch'
   elif tab=='r11_b_history_records.tsv.gz':
    k=r['id']
    if r['main_question']=='history' or r['type']=='symptom-card':d,why=his[k]
    else:d=a(H100,'other-tools' if r['main_question'] in ('old-amd','old-timeline') else 'other-cards');why='原作者历史方法，只按该卡、工具/版本和独立来源自述'
   elif tab=='r11_b_history_sections.tsv.gz':
    k=r['blob']+':'+r['start']+'-'+r['end'];d=a(H100,'other-tools' if r['main_question'] in ('old-amd','old-timeline') else 'other-cards')
    why='按原章及版本作方法简注；非目标实现代码不转写'
   elif tab=='r11_b_tools.tsv.gz':
    k=r['blob']; d=PROFILE_TAG[r['main_question']]
    why=r['usable_or_limit']+'；'+r['rights']
    if r['file_license'] in unknown and r['main_question']!='old-h100':d='';why='该文件权利未核，限定位；独立手册/工具可另证'
    elif r['main_question']=='history':d='';why='迁移记录/工具索引；原技术事实由逐历史记录与原段重建'
    elif excluded(r['repo'],r['path']):d=a(H100,'other-tools');why='仅独立 profiler 的命令与窗口旁注；本文件的集成代码/样例不发布'
   elif tab=='r11_b_h2.tsv.gz':
    k=r['atom'];d=norm(r['main_anchor']);why=r['interpretation']+'；原 UID/计量窗限定'
    if d.startswith(('microbench/','hardware/')):d=a_named[k]['formal_anchors'];why+='；'+a_named[k]['usable_statement_or_disposition']
   elif tab=='r11_b_h3.tsv.gz':
    k=r['source_key']; origin=r['original_case_or_source']
    if k in h3_nopub or origin in h3_nopub or r['earlier_table']=='r08_b_flash_missing.tsv':d='';why='缺可用原报告或权利；依 '+r['readback']+' 留原件定位'
    elif k=='E11' or origin=='E11':d=a(BF,'other-captures');why='只取作者决策；缺失原件不用于该 case'
    else:why=r['disposition_and_limit']
    if r['earlier_table']=='r10_b_h3_observations.tsv.gz':
     obs=r['original_case_or_source'].lower()
     d=a(BF,'tma-byte-calibration' if 'calib' in obs else 'gemm-hot') if 'gemm-profile' in obs else a(CP,'umma' if 'umma' in obs else 'traffic-window')
   elif tab=='r11_b_rules.tsv':k=r['rule'];d=PROFILE_TAG[r['main_question']];why='分类器分支与缺省；原键原分母及正反输入'
   out.append([i,tab,j,k,d,why])
 dump('r13_b_profile.tsv.gz','physical_r11_selector input_table input_physical_line source_key primary disposition',out)
def corrections():
 out=[]
 for i,r in rows('r12_a_decisions.tsv'):
  out.append(['r12_a_decisions.tsv',i,r['id'],norm(r['main_anchor']),r['status'],r['scope_or_missing']])
 for i,r in rows('r12_b_questions.tsv'):
  d=norm(r['candidate_anchor']); k=r['id']
  if k=='Q31':d=a(PR,'other-operators')
  elif k=='Q30':d=a(KERN,'flashinfer-dispatch')
  elif k=='Q25':d=a(BF,'hotspots')
  elif k in ('Q22','Q23'):d=a(SASS,'report-source')
  elif k=='Q24':d=a(SASS,'report-limits')
  elif k=='Q15':d=a(SASS,'same-cubin')
  elif k=='Q16':d=a(DSL,'compiled-modules')
  out.append(['r12_b_questions.tsv',i,k,d,r['original_grade'],r['revision_or_limit']])
 dump('r13_b_final_rulings.tsv','input_table physical_line id primary status required_condition',out)
def main():
 selectors();topic_lookup();profile();corrections()
 for _,r in rows('r10_b_page_shards.tsv'):
  if r['anchor'].startswith(('programming/','profile/')):aliases[r['anchor']]=norm(r['anchor'])
 for _,r in rows('r11_a_page_shards.tsv.gz'):norm(r['candidate_page_or_disposition'])
 dump('r13_b_aliases.tsv','previous_proposed_anchor primary',sorted((k,v) for k,v in aliases.items() if v))
if __name__=='__main__':
 prows={s['ledger']:dict(rows(s['ledger'])) for _,s in rows('r11_b_shards.tsv')}
 reps={r['sha']:r for r in prows['r11_b_reports.tsv'].values()}
 main()
