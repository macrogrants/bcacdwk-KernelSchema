"""Independently reconcile each denominator with the reader edition. No H1 record can be inferred closed from its page route."""
from r15_b_publish_core import *
from collections import defaultdict,Counter
def run():
 roles={'read':'读者可在具名正文作答','catalog':'来源/配置登记','out':'范围/权利/无独立命题','pending':'需进一步判读','A':'A 类主文'}
 ath={r['uid']:r for r in allrows('r15_b_release_ath.tsv')};union={r['uid']:r for r in allrows('r15_a_ath_union.tsv.gz')};hist={r['record']:r for r in allrows('r15_b_release_history.tsv')};h3={r['physical']:r['primary']for r in allrows('r15_b_release_h3.tsv')};a3={r['source_line']:r['primary']for r in allrows('r15_a_h3.tsv')};reps={r['member']:r['primary']for r in allrows('r15_b_release_reports.tsv')};pc={r['R11_source']:r['primary']for r in allrows('r15_b_release_pc.tsv')};ops={r['operator']:r['primary']for r in allrows('r15_b_release_operators.tsv')};nmanual={r['physical']:r['primary']for r in allrows('r15_b_release_ncu_manual.tsv')};man={r['R11_line']:r['primary']for r in allrows('r15_b_release_manual.tsv')};bld=defaultdict(set)
 for r in allrows('r15_b_release_builds.tsv'):bld[r['toolkit'].split()[0],r['form']].add(r['primary'])
 fys={r['id']:r for r in allrows('r15_a_cross_published.tsv')};ix=defaultdict(lambda:defaultdict(list))
 for r in allrows('r15_b_release_direct.tsv.gz'):
  if r['line'].isdigit():ix[r['repo'],r['blob']][int(r['line'])].append((r['primary'],r['check']))
 # Direct type/shape statements are separately checked in all original line groups.
 for fname,kt,rt in [('r15_b_release_gmma_members.tsv.gz','operand','type'),('r15_b_release_trait_members.tsv.gz','field','value')]:
  for _,r in rows(fname):ix[r['repo'],r['blob']][int(r['line'])].append((r['primary'],r[kt]+' = '+r[rt]))
 byselector={};stateq=defaultdict(Counter)
 for i,r in rows('r13_b_questions.tsv.gz'):
  for ln in unpack(r['physical_underlying_starts']):byselector[r['underlying_table'],ln]=(r['physical_r11_selector'],r['primary'],r['disposition'])
 oldread={(r['source_table'],int(r['physical'])):r for _,r in rows('r15_b_selector_sources.tsv.gz')}
 admit={int(r['R3_source_line']):r for _,r in rows('r15_b_release_manual_coverage.tsv.gz')};ccbind={r['source_kind']+'|'+r['physical']:r['primary']for _,r in rows('r15_b_release_cccl.tsv.gz')};a_up={r['source_line']:r for _,r in rows('r15_a_upstream.tsv.gz')};out=[]
 for t in {k[0]for k in byselector}:
  for n,r in rows(t):
   sel,p,prior=byselector[t,n];old=oldread[t,n];num=str(n);d='';st='pending';why='待验证该原行的所有义项是否已入精炼主文；旧索引与生成分片不能证明覆盖'
   if not p:st='out';why=prior
   elif p.startswith(('hardware/','microbench/')):st='A';d=p;why='按已确认的原类与范围转交。'
   elif t=='r11_a_operators.tsv':d=ops[r['operator']];st='read';why='按此算子 ABI、参考和验收条件读'
   elif t=='r11_a_cccl.tsv':d=WRAP+'#'+r['family'].replace('_','-');st='read';why='具名家族选择与实际 ISA/目标门禁'
   elif t=='r11_a_ath.tsv':d=ath[r['atom']]['primary'];st='read';why=ath[r['atom']]['disposition']
   elif t=='r11_a_h3.tsv':
    d=h3.get(num,'') or a3.get(r['R9_row'],'');st='read' if d.startswith(('profile/','programming/'))else'A' if d else'out';why='按原资产、条件和实证范围'
   elif t=='r11_a_manual.tsv':d=man[num];st='read';why='版本化厂商规范、具体指令/语义'
   elif t=='r11_a_history.tsv':
    hr=hist[r['record']];d=hr['primary'];st='read'if d else'out';why=hr['semantic_basis']
   elif t=='r11_a_build_matrix.tsv':
    vs=bld[r['toolkit'].split()[0],r['form']]
    if len(vs)==1:d=next(iter(vs));st='read';why='同工具版本与完整操作数的三靶结果'
   elif t=='r11_a_real_kernels.tsv':d=reps[r['original_report']];st='read';why='对应同一公开报告和函数，下接 PC 证据层'
   elif t=='r11_a_r10_resolution.tsv':
    if r['id'] in fys:
     z=fys[r['id']];d=z['primary'];st='read'if d else'out';why=z['disposition']
    else:
     key=r['source'].split('@')[0].removeprefix('b300kb://')
     if key in ath:d=ath[key]['primary'];st='read';why='精确 UID 的源级/模型/实测口径'
     elif r['id'] in ('HIT-442','HIT-443','HIT-444'):d=H100+'#other-cards';st='read'if r['id']=='HIT-442'else'pending';why='作者 H100 研究与 H100 PCIe 原件分开；未给该条确值时不结清'
   elif t=='r11_a_targets.tsv.gz' and r['prior_specialized_evidence'].startswith(('r03_b_cccl_ptx.tsv.gz:','r03_b_cccl_ptx_tests.tsv.gz:')):
    tb,ln=r['prior_specialized_evidence'].split(':');d=ccbind.get(('overload' if 'tests'not in tb else 'compile-test')+'|'+ln,'');st='catalog'if d else'pending';why='固定重载/函数指针测试中的架构 guard，单独不构成实机反馈'
   elif old['state']=='已排除或仅定位':
    st='out';why=old['reason']
   elif t=='r11_a_source_facts.tsv.gz' and r['kind']=='测试定义':
    st='catalog';d='programming/cute-cpp/selecting-a-collective.md#test-name';why='该记录只有测试 suite/name，实际模板、断言和是否运行分别核'
   elif t=='r11_a_source_facts.tsv.gz' and r['kind']in('绑定','编译门禁'):
    subject=r['technical_subject'];eligible=True;seen=[]
    for ln in unpack(r['line_intervals']):
     xs=ix[r['fixed_repo'],r['blob']].get(ln,[]);wanted=[d0 for d0,term in xs if ''.join(term.split())==''.join(subject.split())]
     if not wanted:eligible=False;break
     seen.extend(wanted)
    if eligible and seen:d='|'.join(dict.fromkeys(seen));st='read';why='同一修订/源行的确切原表达式逐点符合正式参数公式'
   elif t=='r11_a_cutlass_manual.tsv':
    if r['table_rows']:
     included=[admit[i] for i in unpack(r['table_rows'])]
     if included:
      pubs=[v['reader_primary'] for v in included if v['H1_role']!='原父槽排除' and v['reader_primary']]
      if all(v['H1_role']=='原父槽排除' for v in included):
       st='out';why='已核原父槽排除；按官方固定副本独立解释的格另记 H3 增量'
      elif not pubs:
       st='catalog';why='原表格仅有目录或分隔，原章节正文另轴'
      else:
       d='|'.join(dict.fromkeys(pubs));st='read';why='逐格已核到具名主行，空结构与另源已分离；本结果限原选择器表格字段'
   if st=='pending' and not d and old['state']=='已排除或仅定位':st='out';why=old['reason']
   stateq[sel][st]+=1;out.append([sel,t,n,p,st,d,why])
 dump('r15_b_release_selected_sources.tsv.gz','selector table physical original_anchor state reader_primary decision',out)
 qs={str(i):r['reader_question'] for i,r in rows('r11_a_page_shards.tsv.gz')};dump('r15_b_release_questions.tsv','selector question readable source_role excluded A_owned pending denominator',([s,qs[s],n['read'],n['catalog'],n['out'],n['A'],n['pending'],sum(n.values())]for s,n in sorted(stateq.items(),key=lambda z:int(z[0]))))
 # Whole H3 source eligibility/results, including independent predecessor and assets not licensed for publication.
 facts=allrows('r11_a_h3.tsv');ownership=defaultdict(list)
 for n,r in enumerate(facts,2):
  d=h3.get(str(n))or a3.get(r['R9_row'],'');ownership[r['source']].append((r['key'],d))
 regs=[]
 for _,r in rows('r13_b_sources.tsv'):
  loc='|'.join(dict.fromkeys(z for _,z in ownership[r['source']] if z));regs.append((r['source'],r['origin'],r['release'],r['fixed_rights'],r['disposition'],len(ownership[r['source']]),loc))
 dump('r15_b_release_h3_sources.tsv','source original version rights use_state bounded_facts actual_anchors',regs)
 # Profiling work carries a different 68-selector denominator.
 pcases={r['R11_line']:r['primary']for r in allrows('r15_b_release_private.tsv')};rules={r['r11_line']:r['primary']for r in allrows('r15_b_release_rules.tsv')};cy={r['case']:r['primary'] for r in allrows('r15_b_release_cyclescope.tsv')};pf={r['key']:r for r in allrows('r15_b_release_h3.tsv')};hh={r['source']+'|'+r['key']:r['primary'] for r in allrows('r15_b_release_h3.tsv')};oldprof={(r['source_table'],r['physical']):r for _,r in rows('r15_b_profile_disposition.tsv.gz')};tb={r['input_table']for _,r in rows('r13_b_profile.tsv.gz')};ts={t:dict(rows(t)) for t in tb};ans=[]
 tmeth={r['R11_line']:r for _,r in rows('r15_b_release_tool_methods.tsv')}
 for _,r in rows('r13_b_profile.tsv.gz'):
  t=r['input_table'];n=r['input_physical_line'];z=ts[t][int(n)];old=oldprof[t,n];why='待匹配具体生成之外的可作答主行';d='';st='pending'
  if not r['primary']:st='out';why=r['disposition']
  elif t=='r11_b_private.tsv':d=pcases[n];st='read';why='同 case 的五窗及多 launch 的真实组合，原值在私有包'
  elif t=='r11_b_private_contracts.tsv':d=ops[z['operator_path'].split('/')[-1]];st='read';why=z['result_state']
  elif t=='r11_b_reports.tsv':d=reps[z['report']];st='read';why='SHA、action、kernel、物理读数与返回途径'
  elif t=='r11_b_pc.tsv':d=pc[n];st='read';why='实际同函数、同报告的静态分组，保留各自地址指纹'
  elif t=='r11_b_rules.tsv':d=rules[n];st='read';why='谓词与下一项可复核观察'
  elif t=='r11_b_h2.tsv.gz':
   uid=z['atom'];src=z['own_row']
   if uid=='p:data/knowledge/nvjet-kernel-naming.md':d=PR+'#kernel-name-decoding';st='read';why='七种旧编码、CGA padding、实际函数和 GB200 口径各有限定'
   elif uid in union and union[uid]['A_route'].startswith(('hardware/','microbench/')):d=union[uid]['A_route'];st='A';why='正式 UID 的原类/测法，保留原字段 '+z['original_field_or_section']+'；静态计数和动态结果需分别读'
  elif t=='r11_b_history_records.tsv.gz':
   h=hist[z['id']];d=h['primary'];st='read'if d else 'out'if old['status']=='已排除/受限'else'pending';why=h['semantic_basis']
  elif t=='r11_b_h3.tsv.gz':
   src=z['earlier_table'];key=z['source_key'];origin=z['original_case_or_source']
   if src=='r10_b_reference.tsv.gz' or src=='r09_a_capture.tsv':d=cy.get(origin) or cy.get(key,'')
   elif src=='r08_b_official.tsv':d=nmanual[z['logical_line']]
   elif src=='r09_b_h3_facts.tsv':d=hh.get(origin+'|'+key,'')
   elif src=='r09_b_h3_sources.tsv':
    row=next((r for r in regs if r[0]in (key,origin)),None);d=row[-1]if row else ''
   elif src=='r10_b_h3_observations.tsv.gz' and origin in reps:d=reps[origin]
   elif src=='r08_b_flash_missing.tsv':st='out';why='原作者登记六份未取得附件，仅记出处和影响'
   if d:st='read';why='同原 report、原 case 或版本化章节的实际落点；独立测窗不跨用'
  elif t=='r11_b_tools.tsv.gz' and n in tmeth:
   v=tmeth[n];d=v['primary'];why=v['basis'];st={'来源登记':'catalog','范围/限定位':'out','待判':'pending','原实现方法':'read','原报告事实':'read'}[v['status']]
  elif old['status']=='已排除/受限':st='out';why=old['basis']
  elif t=='r11_b_tools.tsv.gz' and z['path'].endswith('txl_fa_profile.ncu-rep'):st='read';d=H100+'#same-launch';why='受限 H100 PCIe 原件的字段、原版本和窗口'
  ans.append([r['physical_r11_selector'],t,n,r['source_key'],st,d,why])
 dump('r15_b_release_profile_sources.tsv.gz','selector table physical subject state reader_primary decision',ans)
 print('R11A',len(out),Counter(r[4]for r in out),'R11B',len(ans),Counter(z[4]for z in ans),'H3',len(regs),sum(z[5]for z in regs))
if __name__=='__main__':run()
