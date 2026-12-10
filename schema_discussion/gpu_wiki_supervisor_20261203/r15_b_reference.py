from r15_b_common import *
from r15_b_profile import table
from urllib.parse import unquote
import math
def val(v):
 if isinstance(v,list):return '、'.join(val(x) for x in v) or '未列'
 if isinstance(v,dict):return '，'.join(k+'='+val(x) for k,x in v.items() if x not in ([],{},'',None))
 if isinstance(v,bool):return '启用' if v else '关闭'
 return str(v)
def fields(key,v):
 if isinstance(v,str):return code(v)
 if isinstance(v,list) and key=='instr_kind_impl':
  return '；'.join(code(x.get('impl') or x.get('family',''))+' 用于 '+code(x.get('role',''))+('，输入 '+code(val(x['dtypes'])) if x.get('dtypes') else '')+('，scale '+code(val(x['block_scale'])) if x.get('block_scale') else '') for x in v)
 if isinstance(v,dict):
  trans={'chain':'关联指令','serial_steps':'串行步数','stall':'停顿归类','axis_touched':'改变的实验轴','cites':'作者交叉来源','tokens':'识别信号','what':'实验读法','contract_axis':'受测轴','contract_kind':'证据形式','validates_quantities':'可核的量','validates_techniques':'候选技术','expected_from':'控制条件','kernel':'参考 kernel','reads_as':'指标解释','kind':'编码','bits':'位宽','per':'分组'}
  return '；'.join(trans.get(k,k)+' '+code(val(x)) for k,x in v.items() if x not in ([],{},None,''))
 return code(val(v))
def run():
 rr=allrows('r11_a_ath.tsv');routing={r['uid']:r['primary'] for r in allrows('r13_b_ath.tsv.gz')};g=defaultdict(list)
 for r in rr:
  uid=r['atom'];dest=routing[uid];typ=r['kind'];family=uid.split('/')[0].split(':')[-1] if typ=='mapping' else typ
  g[dest,family].append(r)
 out=[]
 for (dest,fam),items in g.items():
  p,tag=dest.split('#');group='ath-'+slug(fam)
  if not (W/p).exists():continue
  sec=region(p,group)+'\n\n### '+({'finding':'有条件的原机观测','quantity':'数值与软件能力模型','schema':'原探针如何定义斜率','page':'技术笔记及其权限','technique':'可测试的改动'}.get(fam,fam.replace('_',' ')))+'\n\n'
  # One destination can contain more than one occurrence of a grouping name on the same page.
  if '<a id="'+group+'"></a>' in (W/p).read_text():sec=sec.replace('id="'+group+'"','id="'+group+'-'+tag+'"')
  if fam in ('page','technique','finding','schema'):items_out=[]
  else:items_out=None
  lines=[]
  for idx,r in enumerate(items):
   key=r['atom'];short=unquote(key.split('/',1)[-1]);id_='ath-'+sh(key)[:14];x=r['value_or_mapping'];unit=r['original_unit'];conf=r['confidence'];cond=r['condition'].strip();cond='' if cond in ('[]','{}','') else cond
   try:v=json.loads(x)
   except (ValueError,TypeError):v=x
   num=fields(fam,v) if x else '原条目未给定数值'
   if items_out is not None:
    if fam=='page' and '正文逐节据此转写' in cond:cond='以作者页中的具体变体、计量与工具版本为条件'
    if fam=='page':txt='可按正式页 '+code(key)+' 复核 '+r['reader_statement']+'。'
    else:txt=r['reader_statement']+' '+cond
    items_out.append(region(p,id_)+' '+txt+'（'+conf+'，`get '+key+'`）。')
   else:lines.append([region(p,id_)+' '+code(short),num+(' '+unit if unit else ''),esc(cond) if cond else ('软件分类' if fam!='quantity' else '原字段／模型'),code('get '+key)])
   out.append([key,r['original_key'],r['evidence'],p+'#'+id_])
  if items_out is None:sec+=('按原字段选择口径。' if fam=='quantity' else items[0]['reader_statement'])+' 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。\n\n'+table(['对象','值、适用角色或单位','条件','原权限键'],lines)
  else:sec+='\n\n'.join(items_out)
  sub(dest,sec)
 dump('r15_b_ath_published.tsv','uid original evidence primary',out);assert len(out)==417
 # Supply stable specification and source role near the arguments it governs.
 for r in allrows('r11_a_manual.tsv'):
  p=PTXC if r['authority'].startswith('PTX') else SASS;dest=p+('#operands' if p==PTXC else '#opcode-model')
  sub(dest,'**'+esc(r['anchor_or_opcode'])+'。** '+r['reading']+' ['+r['authority']+'，'+esc(r['coordinate'].split('；')[0])+']('+r['fixed_source']+')')
 desc={r['source']:r for r in allrows('r11_a_h3_sources.tsv')};routes={r['member']:r['primary'] for r in allrows('r15_b_public_reports.tsv')};runrows=allrows('r15_b_cyclescope.tsv');cyc={r['case']:r['primary'] for r in runrows};pub=[]
 for i,r in rows('r11_a_h3.tsv'):
  dest=norm(r['candidate_anchor']);src=desc[r['source']];key=r['key']
  if not dest.startswith(('programming/','profile/')):continue
  if r['source']=='E04' and key in cyc:pub.append([i,r['source'],key,cyc[key],'同一参考计数和原行']);continue
  if r['source']=='E01' and key.startswith(('GEM-','CAL-')):p=next(v for k,v in routes.items() if (('00_4096' in k) if key.startswith('GEM-') else ('calibration_tma' in k)));pub.append([i,'E01',key,p,'同一公开报告原字段']);continue
  p,tag=dest.split('#');sid='source-'+slug(r['source'])+'-'+slug(key)
  anchor=src['origin'].split(' ; ')[0];origin=r['origin'];ref=origin.split('；')[0].strip()
  if ref.startswith('#') and anchor.startswith('http'):anchor=anchor.split('#')[0]+ref
  if origin.startswith('http'):anchor=origin.split('；')[0].split(' | ')[0]
  url=' [原来源]('+anchor+')' if anchor.startswith('http') and ' ' not in anchor else ''
  txt=region(p,sid)+' **'+key+'。** '+r['technical_fact']+' '+r['condition']+' '+url
  sub(dest,txt);pub.append([i,r['source'],key,p+'#'+sid,'具名源字段和适用条件'])
 dump('r15_b_h3_published.tsv','r11_line source key primary disposition',pub)
if __name__=='__main__':run()
