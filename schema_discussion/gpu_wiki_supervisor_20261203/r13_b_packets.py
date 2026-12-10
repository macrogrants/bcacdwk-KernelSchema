"""Build the revision overlays and exact supplementary selections for editorial batches."""
from collections import defaultdict
from r13_b_catalog import *
from r13_b_routes import excluded
def main():
 history={r['id']:r for _,r in rows('r13_b_history.tsv.gz')}
 tool={(r['old_path'],r['start'],r['end']):(i,r) for i,r in rows('r11_b_history_sections.tsv.gz')}
 out=[]
 for i,r in rows('r11_a_history_sections.tsv.gz'):
  keys=['H'+format(j-1,'03d') for j in unpack(r['R3_record_table_rows'])]
  parents=[history[k] for k in keys]
  non=excluded('',r['path']) or '非目标' in r['disposition']
  ds=sorted({h['primary'] for h in parents if h['primary'] and (not non or not h['primary'].startswith('programming/'))})
  toolrec=tool.get((r['path'],r['start'],r['end']))
  diag=''
  if toolrec:diag=a(H100,'other-tools' if toolrec[1]['main_question'] in ('old-amd','old-timeline') else 'other-cards')
  why='拒绝该前端/来源作为编程材料；独立测法需核来源' if non else '回同一旧段所属的独立命题；同段可涉及多条原记录' if ds else ' | '.join(sorted({h['disposition'] for h in parents}))
  out.append((i,r['path'],r['start'],r['end'],r['interval_text_digest16'],','.join(keys),' | '.join(ds),diag,why))
 dump('r13_b_sections.tsv.gz','r11_section_line source_path start end fingerprint history_ids admissible_parents separate_tool_note disposition',out)
 ruled={r['id']:(r['primary'],r['required_condition']) for _,r in rows('r13_b_final_rulings.tsv') if r['input_table']=='r12_a_decisions.tsv'}
 overlay=[]
 for i,r in rows('r12_a_bindings.tsv'):
  for k in r['decision_ids'].split('|'):
   dest,limit=ruled[k]
   if dest.startswith(('programming/','profile/')):
    overlay.append([r['source_table'],r['physical_line'],k,dest,i,r['source_key'],r['audience_or_disposition']])
 dump('r13_b_overrides.tsv.gz','original_table physical_line decision primary binding_record original_key audience',overlay)
 c=defaultdict(lambda:defaultdict(int))
 for name,unit,weight in [('questions.tsv.gz','R11选题底行','records'),('relations.tsv.gz','语义来源位置','members'),('history.tsv.gz','旧记录',''),('ath.tsv.gz','实名原子',''),('profile.tsv.gz','工具专向索引',''),('sources.tsv','H3来源行',''),('final_rulings.tsv','R12命题或读者问题',''),('overrides.tsv.gz','R12原行绑定','')]:
  for i,r in rows('r13_b_'+name):
   if r['primary'].startswith(('programming/','profile/')):c[r['primary']][unit]+=int(r[weight]) if weight else 1
 selector=dict(c)
 jobs=[]
 for i,r in rows('r13_b_anchors.tsv'):
  dest=a(r['page'],r['anchor']);d=c[dest]
  jobs.append([dest,r['reader_question'],'、'.join(k+' '+str(v) for k,v in d.items()) or '同页技术原件/证据边', '按本页原件及去重命题展开，数量各有自己的分母'])
 dump('r13_b_jobs.tsv','section question source_axis_counts acceptance',jobs)
if __name__=='__main__':main()
