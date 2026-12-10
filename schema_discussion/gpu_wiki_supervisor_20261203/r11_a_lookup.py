"""组装按问题/主段查的具名证据与 R9-H3 原件上限。"""
from collections import defaultdict,Counter
import json,re
from r09_b_common import D,rows,dump
from r11_a_source import spans
def main():
 primary=defaultdict(list)
 select=('cases','quantity','instruction','support','finding')
 for v in select:
  t='r10_b_'+v+'.tsv.gz'
  for i,r in rows(t):primary[r['key']].append((t,i,r))
 for i,r in rows('r10_a_ath.tsv'):
  k=r['source_coordinate'].split('@')[0].removeprefix('b300kb://')
  primary[k].append(('r10_a_ath.tsv',i,r))
 h2=[]
 for i,r in rows('r06_a_routes.tsv'):
  k=r['atom'];dest=r['target_page_anchor'];entry=primary.get(k) or primary.get(r['main_atom']) or []
  refs=defaultdict(list);items=[];g=[]
  for t,n,u in entry:
   refs[t].append(n);v=u.get('value',u.get('source_value',''));metric=u.get('metric',u.get('field',''));unit=u.get('unit',u.get('original_unit',''))
   if u.get('view')=='case':
    ctx=u.get('conditions','');lab=u.get('family','');value=''
    try:
     x=json.loads(ctx)
     val=x.get('A1_tested_instr') or x.get('instr') or x.get('instruction') or x.get('operation') or x.get('mode')
     if val:value='，操作 '+str(val)[:85]
    except (TypeError, ValueError):pass
    items.append(lab+' 原格，'+(u['access'][:68] or u['geometry'][:68] or u['role'])+value)
   elif v and len(str(v))<170 and not str(v).lstrip().startswith(('{','[')):items.append(metric+' '+str(v)+' '+unit)
   elif metric:items.append(metric+'；'+u.get('role',u.get('reader_use',''))[:100])
   if u.get('clock_window'):g.append(u['clock_window'][:150])
  if not items:
   own=r['own_evidence'];t,n=own.rsplit(':',1) if ':' in own else ('','')
   items=[r['kind']+' 的原主题 '+r['native_topic']+'；该键在原族负责 '+dest.partition('#')[2]+'。']
  h2.append([k,r['kind'],r['confidence'],' | '.join(dict.fromkeys(items))[:410], ' | '.join(dict.fromkeys(g))[:200],r['citation'],r['own_evidence'],' | '.join(t+':'+spans(ns) for t,ns in refs.items()),dest,'编程主段' if dest.startswith('programming') else '保留原类主行并交叉指已有代码条件'])
 dump('r11_a_ath_lookup.tsv.gz','native_atom kind native_confidence bounded_technical_values_or_case method_window source own_frozen_evidence R10_factual_rows original_anchor primary_or_cross',h2)
 h3=[]
 for i,r in rows('r09_b_h3_facts.tsv'):
  dest=r['proposed_anchor'];handoff='r11_a_五栈读稿.md / r11_a_manual.tsv / r11_a_build_matrix.tsv' if dest.startswith('programming') else 'r11_b.md' if dest.startswith('profile') else 'r10_a.md' if dest.startswith('hardware') else 'r10_b.md'
  h3.append([i,r['source'],r['evidence_key'],r['usable_statement'],r['condition_unit_or_limit'],r['original_locator'],r['evidence'],dest,handoff])
 dump('r11_a_h3.tsv','R9_row source key technical_fact condition origin specific_evidence candidate_anchor R11_or_cross',h3)
 sources=defaultdict(list)
 for idx,z in enumerate(h3,2):sources[z[1]].append(idx)
 o=[]
 for i,r in rows('r09_b_h3_sources.tsv'):
  o.append([i,r['id'],r['origin'],r['edition_or_original_coordinate'],r['acquisition'],r['usable_evidence'],spans(sources[r['id']]),r['limitation'],r['rights'],r['proposed_anchor']])
 dump('r11_a_h3_sources.tsv','R9_row source origin release use_state evidence_keys R11_H3_row_ranges remaining_scope rights destination',o)
 reports=[];instructions=defaultdict(list)
 for i,r in rows('r09_b_report_instructions.tsv'):instructions[r['report']].append(f"{r['selected_opcode']} / {r['static_occurrences']} / {r['first_PC']}")
 cd=defaultdict(list)
 for t in ('r09_b_debug_coordinates.tsv','r09_b_debug_header_coordinates.tsv'):
  for i,r in rows(t):cd[r['report']].append(t+':'+str(i))
 for i,r in rows('r09_b_debug.tsv'):
  n=int(r['joined_launch'].split(':')[-1]);f=dict(rows('r08_b_launches.tsv'))[n]
  assert f['sha256']==r['report_sha256']
  reports.append([r['report'],f['gpu'],f['cc'],f['collector'],f['kernel'],f['grid'],f['block'],r['status'],r['selected_PTX_within_entry'],' | '.join(instructions[r['report']]),r['source_at_acquisition_rev'],' | '.join(cd[r['report']]),r['report_sha256'],r['joined_launch'],r['boundary']])
 dump('r11_a_real_kernels.tsv','original_report board CC collector kernel grid block join_level same_entry_PTX opcode_static_count_first_PC acquired_CUDA_file line_links report_sha256 launch_row strength',reports)
if __name__=='__main__':main()
