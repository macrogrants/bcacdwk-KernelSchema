from r15_b_publish_core import *
from r15_b_reference import fields
from urllib.parse import unquote
def run():
 prev={r['uid']:r for r in allrows('r15_b_ath_published.tsv')};r13={r['uid']:r['primary'] for r in allrows('r13_b_ath.tsv.gz')};r11=allrows('r11_a_ath.tsv');out=[];groups=defaultdict(lambda:defaultdict(list));singles=defaultdict(list)
 def markers(seq):
  return ''.join(region('',prev[r['atom']]['primary'].partition('#')[2]) for r in seq)
 def match(seq,dest,what):
  for r in seq:out.append([r['atom'],r['original_key'],r['confidence'],prev[r['atom']]['primary'],dest,what])
 def value(v):
  try:return json.loads(v)
  except ValueError:return v
 def encode(v):return fields('',v)
 for r in r11:
  dest=r13[r['atom']];kind=r['kind']
  if kind=='mapping':
   fam=r['atom'].split('/')[0].removeprefix('m:');groups[(dest,fam)][r['value_or_mapping'],r['condition'],r['confidence']].append(r)
  else:singles[kind].append(r)
 titles={'instr_dtype_preserving':'哪些变换只重排现有元素','instr_family_chain':'模型将哪些链归到同一种停顿','instr_kernel_level':'从整核机制追到哪些指令族','instr_kind_family':'某个算子动作应优先查什么指令','instr_kind_impl':'同一动作可能由哪些实际机制实现','instr_opclass':'SASS 名在模型中如何归类','instr_operand_form':'模型怎样标记寄存器目的','technique_lever':'改动会影响哪个测量轴','wf_inline_signal':'哪些源标记可帮助找到内联实现','wf_lever_probe':'怎样为一次改动选对照探针','wf_metric_calibration':'有对照值时如何检查分子与分母','wf_op_source_token':'有哪些源内信号可以找实际下沉','wf_probe_contract':'探针实际验证什么','wf_symptom_technique':'从症状挑第一项可证伪的改动','wf_track_group':'怎样区分计算、内存与容量限制','wf_track_technique':'改变某一资源瓶颈用哪些控制','wf_work_op':'建模时工作项使用哪一类标签'}
 for (dest,fam),subgroups in groups.items():
  p=dest.split('#')[0];rows0=[]
  if fam=='wf_work_op':
   allr=[r for seq in subgroups.values()for r in seq];sid='work-operations';msg='建模输入把一个 workload 分成操作种类，例如原子、cluster barrier 或 commit。这些是工作分类，手上只有标签时不能推出动态指令数。可用的具名操作为 '+', '.join(code(unquote(r['atom'].split('/')[-1])) for r in allr)+'。';sub(dest,markers(allr)+region(p,sid)+' '+msg);match(allr,p+'#'+sid,'分类标签沿同一工作项定义，不当作测量');continue
  ordered=sorted(subgroups.items(),key=lambda x:(-len(x[1]),x[1][0]['atom']))
  for (val,cond,grade),rs in ordered:
   keys=[unquote(r['atom'].split('/',1)[1]) for r in rs];v=value(val);sid='model-'+slug(fam)+'-'+sh(val+cond+grade)[:8]
   if fam=='instr_opclass':output=code(v)+'；以此筛同类 PC，实测延迟要核同一指令变体与依赖链。'
   elif fam=='instr_operand_form':output=code(v)+'；这是该软件模型的标记，真实读写寄存器应看同一函数的操作数与数据依赖。'
   elif fam=='instr_dtype_preserving':output='重排坐标时模型保留每个元素的数据格式。通过 layout 变化或搬运实现时，另核实际地址映射和事务宽度。'
   elif fam in ('wf_track_group','wf_lever_probe','instr_kind_family'):output=code(v)
   elif fam=='instr_kind_impl':
    output='；'.join(str(x.get('impl') or x.get('family',''))+'（'+str(x.get('role',''))+'）'+('，要求 '+','.join(x['dtypes']) if x.get('dtypes')else'') for x in v)
   elif fam=='wf_metric_calibration':
    actual={k:w for k,w in v.items() if k not in ('reads_as','expected_from','kernel','source','cites')};output='对照 '+code(v.get('kernel','作者已列工况'))+'。'+', '.join(code(k)+'='+code(w) for k,w in actual.items())+('。条件：'+str(v['expected_from']) if v.get('expected_from')else'')+('。'+str(v['reads_as']) if v.get('reads_as') else '')
   elif isinstance(v,dict):output=fields(fam,v)
   elif isinstance(v,list):output='、'.join(code(x) for x in v)
   else:output=code(v)
   rows0.append([markers(rs)+region(p,sid)+'、'.join(code(k)for k in keys),output]);match(rs,p+'#'+sid,'同资料类型、适用条件与模型输出；每个具名键保留原身份')
  intro='原授权软件模型按下列关系组织问题；分类或候选并不自动构成某次运行使用它的证据。'
  sub(dest,'### '+titles[fam]+'\n\n'+intro+'\n\n'+table(['输入或具名对象','原模型给出的解释 / 可检查的条件'],rows0))
 for typ in ('finding','schema','page','technique'):
  gr=defaultdict(list)
  for r in singles[typ]:
   gr[r13[r['atom']],r['reader_statement'],r['condition']].append(r)
  for (dest,reading,cond),rs in gr.items():
   p=dest.split('#')[0];key=rs[0]['atom'];sid='author-'+sh(key)[:9]
   if typ=='page':
    old=prev[key]['primary'];op,oid=old.split('#');es=(EV/op).read_text();line=next(s for s in es.splitlines()if '<a id="'+oid+'">'in s);body=line.split('</a>',1)[1].strip()
   elif typ=='finding':body=reading+' '+cond+'。观测按原卡、候选版本和后续分配/结果核对。'
   elif typ=='technique':body='**'+unquote(key.replace('t:','')).replace('_',' ')+'。** '+reading
   else:body=reading+' 此 schema 规定拟合方法，延迟与饱和吞吐是不同量。'
   sub(dest,markers(rs)+region(p,sid)+' '+body);match(rs,p+'#'+sid,'独立算法、实验或具名资料页；按照原证据等级使用')
 # Quantities with the same unit but different model origins receive separate families, never fill blank raw units.
 quant=defaultdict(list)
 for r in singles['quantity']:
  key=unquote(r['atom'].split('/',1)[-1]);cat='precision' if 'arch_res.PRECISION.'in key else 'candidate' if 'throughput_tflops_per_precision.'in key else 'fallback' if 'SASS_OPCLASS_LATENCY' in key else 'overhead' if 'block_scaled_format_overhead.'in key else 'bytes' if 'bytes_per_elem.'in key else 'capability' if 'capabilities.'in key else 'block' if 'block_scale.'in key else 'inputs'
  quant[cat].append((key,r))
 qtitles={'precision':'同一份代码的格式、scale 与吞吐口径','candidate':'tcgen05 的吞吐候选必须匹配乘数和供数路径','fallback':'无更具体模型时采用的指令类延迟','overhead':'scale 和 payload 分别占什么空间','bytes':'只计算裸 payload 的字节','capability':'能力布尔值能回答到什么层次','block':'block-scale 工况的占用与发射','inputs':'描述符与公式模型的输入'}
 descs={'precision':'这是代码表的静态参数。同一 precision 的 payload 位宽、scale 格式、scale 覆盖范围和 peak 模型分别读；没有记录的数值保持缺项。','candidate':'本组是单独的原字段族。若原 unit 为空，只按派生过程核单位；FP4 dense 的 4582 与带 scale 的 9164 是不同候选。实际可达到的值还取决于 SS/TS 供给及真实时钟。','fallback':'软件默认值按自己的 opclass 取 cycle，不能代替同一目标上的实测依赖链；内存类尤应区分访问层级、命中及并发。','overhead':'按原作者的 block shape 与 scale 元数据读。每 tile 几个 scale block 和每 block 的字节分开，不能把原 GB200 工况填到 B300。','bytes':'元素数乘此值给紧凑 payload，scale、alignment/padding、缓存与物理传输是额外开销。','capability':'这是固定模型的布尔标记。若要决定某条代码可用，还要核具体 PTX 修饰、目标 guard 和真实编译。','block':'只在原 shape/供数条件判断 SF 的 TMEM 列占用及 cyc/MMA；它们不能按字节、每线程寄存器或整卡吞吐解释。','inputs':'描述符骨架与派生入口用来选择原模型，不作为有单位的观测。'}
 for cat,entries in quant.items():
  dst=r13[entries[0][1]['atom']];p=dst.split('#')[0];tb=defaultdict(list)
  for key,r in entries:
   if cat=='precision':obj,field=key.split('arch_res.PRECISION.')[1].split('.',1)
   elif cat=='overhead':
    short=key.split('block_scaled_format_overhead.')[1];obj,_,field=short.partition('.');field=field or '出处'
   else:obj=key.rsplit('.',1)[-1];field='原值'
   tb[obj].append((field,r))
  outs=[]
  for obj,rs in sorted(tb.items()):
   sid='quantity-'+slug(cat+'-'+obj);group=[r for _,r in rs]
   st=[]
   for field,r in rs:
    raw=r['value_or_mapping'];v0=value(raw)
    if field=='scale' and isinstance(v0,list):rep='；'.join(f'{t["bits"]}-bit {t["kind"]} / '+(str(t['per'])+' 个元素' if isinstance(t['per'],int) else str(t['per'])) for t in v0)
    elif not raw:rep='原条目没有标量结果'
    else:rep=str(v0)
    st.append((field+' ' if field!='原值'else '')+code(rep)+(' '+r['original_unit']if r['original_unit']else ''))
   outs.append([markers(group)+region(p,sid)+code(obj),'；'.join(st)]);match(group,p+'#'+sid,'只有在字段、模型及单位相同才合并，保留原单位空缺')
  sub(dst,'### '+qtitles[cat]+'\n\n'+descs[cat]+'\n\n'+table(['对象','按本模型原字段解释'],outs))
 assert len(out)==417;dump('r15_b_release_ath.tsv','uid citation grade stable_UID_alias primary disposition',out)
 # Put finite H3 claims with source authority and condition near the problem, using the report row for already-published observations.
 hsrc={r['source']:r for r in allrows('r11_a_h3_sources.tsv')};reports={r['member']:r['primary']for r in allrows('r15_b_release_reports.tsv')};cy={r['case']:r['primary'] for r in allrows('r15_b_release_cyclescope.tsv')};hrows=[];regs=defaultdict(list)
 for i,r in rows('r11_a_h3.tsv'):
  dst=norm(r['candidate_anchor']);src=hsrc[r['source']];key=r['key']
  if not dst.startswith(('programming/','profile/')):continue
  if r['source']=='E04' and key in cy:hrows.append([i,r['source'],key,cy[key]]);continue
  if r['source']=='E01' and key.startswith(('GEM-','CAL-')):
   d=next(v for k,v in reports.items()if(('00_4096' in k) if key.startswith('GEM-')else'calibration_tma'in k));hrows.append([i,r['source'],key,d]);continue
  p=dst.split('#')[0];sid='source-'+slug(r['source']+'-'+key);d=src['origin'].split(' ; ')[0];point=r['origin'].split('；')[0].strip()
  if point.startswith('#') and d.startswith('http'):d=d.split('#')[0]+point
  if r['origin'].startswith('http'):d=r['origin'].split('；')[0].split(' | ')[0]
  exp=r['condition'].replace('H1 r03_b_sm103_tests.tsv 的 VS32 工况按其本身 commit 单列。','VS32 测试依自身版本另验。')
  text_=r['technical_fact']+' '+exp;where='[固定原来源]('+d+')' if d.startswith('http') and ' 'not in d else code(r['origin'])
  regs[dst].append([region(p,sid)+esc(text_),where]);hrows.append([i,r['source'],key,p+'#'+sid])
 for d,rows0 in regs.items():sub(d,table(['原文、实作或模型怎样限定这个判断','回源'],rows0))
 dump('r15_b_release_h3.tsv','physical source key primary',hrows)
if __name__=='__main__':run()
