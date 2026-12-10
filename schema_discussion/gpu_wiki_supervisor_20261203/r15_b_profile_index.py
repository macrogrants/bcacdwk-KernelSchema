from r15_b_common import *
from r15_b_assert import source,url
from r03_b_source import valid_license
import re
def run():
 p=BF+'#metrics';official={}
 for i,r in rows('r08_b_official.tsv'):
  sid='ncu-guide-'+slug(r['section_title']);official[str(i)]=BF+'#'+sid;sub(p,region(BF,sid)+' **'+r['section_title']+'。** '+r['self_authored_scope']+' [NCU 2025.4 原章]('+r['versioned_anchor']+')')
 tbs={r['input_table'] for _,r in rows('r13_b_profile.tsv.gz')};tabs={n:dict(rows(n)) for n in tbs}
 phys={r['source_line'].split(':')[-1]:r for _,r in rows('r15_a_upstream.tsv.gz') if r['source_line'].startswith('r10_b_h3_observations.tsv.gz:')};hw={r['uid']:r for _,r in rows('r15_a_ath_union.tsv.gz')};hist={r['record']:r for r in allrows('r15_b_historical.tsv')};old={(r['file'],r['start'],r['end']):r for r in allrows('r15_b_history_intervals.tsv.gz')};rep={r['member']:r['primary'] for r in allrows('r15_b_public_reports.tsv')};pcs={r['r11_line']:r['primary']for r in allrows('r15_b_pc_groups.tsv')};cy={r['case']:r['primary']for r in allrows('r15_b_cyclescope.tsv')};h3={r['source']+'|'+r['key']:r['primary']for r in allrows('r15_b_h3_published.tsv')};mfields=defaultdict(set)
 for _,r in rows('r15_b_raw_metrics.tsv.gz'):mfields[r['key']].add(r['primary'])
 reg={r['source']:r for r in allrows('r13_b_sources.tsv')};opnames={r['operator']:r['primary'] for _,r in rows('r15_b_operator_contracts.tsv')};out=[];hgroups=defaultdict(dict)
 flag={'--kernel-name':'只选匹配的 kernel 名','--launch-count':'只采指定次数的匹配 launch','--launch-skip':'在已匹配到的 kernel 中跳过给定次数','--launch-skip-before-match':'按所有 launch 跳过指定次数后再匹配','--nvtx-include':'只保留指定的 NVTX 范围','--nvtx':'启用 NVTX 范围过滤或相关信息','--import':'离线导入已有报告','--page':'选择输出的 raw、session 或其他报告视图','--replay-mode':'在 kernel/application 等重放方法之间选择','--cache-control':'决定采样前是否清缓存等状态','--clock-control':'设置 NCU 采样时的时钟控制','--set':'选一组预定义 sections，会影响可得指标和遍数','--section':'按具名 section 选择要采的指标','--metrics':'按精确键采集；支持情况依架构和工具版','--csv':'以包括单位的 CSV 形式导出','--target-processes':'确定子进程是否随当前进程采集','--call-stack':'请求调用栈辅助归属','--profile-from-start':'控制是否在应用起点即开始采集','--print-units':'选择原始或换算显示单位','--print-kernel-base':'决定函数名的显示形式','--source-folders':'指定用来找 debug 对应源行的目录','--kernel-id':'按 context、stream、函数或发生顺序筛选一次 launch'}
 for _,r in rows('r13_b_profile.tsv.gz'):
  tab=r['input_table'];n=r['input_physical_line'];z=tabs[tab][int(n)];dst='';why=r['disposition'];state='待源义核实'
  if not r['primary']:state='已排除/受限'
  elif tab=='r11_b_private.tsv':dst=PR.rpartition('/')[0]+'/l20d-capture-accounting.md#'+slug(z['operator']);why='逐算子/case 在本页的具体窗口分组中出现，原私有值仍在对应 CSV'
  elif tab=='r11_b_private_contracts.tsv':
   key=z['operator_path'].split('/')[-1];dst=opnames.get(key,'');why=z['result_state']+'；该原包合同与计数逐题分开'
  elif tab=='r11_b_reports.tsv':dst=rep[z['report']]
  elif tab=='r11_b_pc.tsv':dst=pcs[n]
  elif tab=='r11_b_rules.tsv':dst=BF.replace('b300-bf16-gemm','b300-classifier-rules')+'#rule-'+slug(z['rule'])+'-'+str(int(n)-1)
  elif tab=='r11_b_history_records.tsv.gz':
   h=hist[z['id']];dst=h['primary'];why=h['disposition'];state='已排除/受限' if not dst else state
   if not dst and z['main_question']!='history' and r['primary']:state='待源义核实';why+='；另有原平台工具观察须按原章核'
  elif tab=='r11_b_history_sections.tsv.gz':
   h=old.get((z['old_path'],z['start'],z['end']))
   if h and h['primary'] and '已抽' in h['state']:dst=h['primary'];why='已读原具体片段。报告工具归属仍依原卡与窗口。'
   elif z['method_flags_and_metrics']:
    name=z['old_heading'];keys=z['method_flags_and_metrics'];pg=H100;id_='history-profiler-'+sh(z['old_path']+z['start']+z['end'])[:14];symbols=re.findall(r'(?:[a-z]+__\w+(?:\.\w+)*|--[\w-]+)',keys)
    rec=[(k,flag.get(k)) for k in symbols if k in flag]
    if rec:
     msg='旧版 '+code(name)+' 段在 '+code(z['old_path'])+' 第 '+z['start']+'–'+z['end']+' 行使用 '+', '.join(code(k)+'（'+v+'）'for k,v in dict(rec).items())+'。使用其他工具版本时，先在本版 help/原采集器核同名开关。';hgroups[pg+'#other-tools'][id_]=msg;dst=pg+'#'+id_
  elif tab=='r11_b_h2.tsv.gz':
   if z['atom']=='p:data/knowledge/nvjet-kernel-naming.md':dst=PR+'#kernel-name-decoding'
   elif z['atom'] in hw:dst=hw[z['atom']]['A_route'].split('|')[0];why='原权限 UID 的计量、方法与出处。静态代码计数和同窗动态计数按此原键各自的字段解释。'
  elif tab=='r11_b_h3.tsv.gz':
   t=z['earlier_table'];key=z['source_key'];origin=z['original_case_or_source']
   if t=='r10_b_reference.tsv.gz' or t=='r09_a_capture.tsv':dst=cy.get(key,'')
   elif t=='r08_b_official.tsv':dst=official[z['logical_line']]
   elif t=='r09_b_h3_facts.tsv':dst=h3.get(origin+'|'+key,'') or h3.get(key+'|'+origin,'')
   elif t=='r09_b_h3_sources.tsv':
    row=reg.get(key) or reg.get(origin);dst=row['primary'] if row else ''
    if row and not dst:state='已排除/受限';why=row['disposition']
   elif t=='r08_b_flash_missing.tsv':state='已排除/受限';why='原作者只列所需六份文件；从三个冻结树未取得该原件'
   elif t=='r10_b_h3_observations.tsv.gz':
    if (x:=phys.get(z['logical_line'])):dst=x['primary']
    if not dst:
     for rep0,actual in rep.items():
      if rep0 in str(z) or rep0.rsplit('/',1)[-1] in str(z):dst=actual;break
  elif tab=='r11_b_tools.tsv.gz':
   repo,p0=z['repo'],z['path'];bl=z['blob'];ns=list(unpack(z['matching_lines'])) if z['matching_lines'] else []
   if not valid_license(z['file_license']) or '/prs/' in p0:state='已排除/受限';why='该文件为未核权源或第三方附件，只保留原地址'
   elif z['main_question']=='history':state='已排除/受限';why='迁移索引与完整历史项同源，不另生工具结果'
   elif r['primary'] and ns:
    ll=source(repo,bl);evidence=defaultdict(list);metrics=defaultdict(list)
    for ln in ns:
     s=ll[ln-1]
     for ft in re.findall(r'--[\w-]+',s):
      if ft in flag:evidence[ft].append(ln)
     for mt in re.findall(r'\b(?:dram|smsp|sm|lts|l1tex|gpu|launch|profiler)__[\w.]+',s):metrics[mt].append(ln)
    if evidence or metrics:
     msg='该固定工具输入包含 '+('，'.join(code(ft)+' '+flag[ft]+'（'+str(ix[0])+' 行）'for ft,ix in evidence.items()) if evidence else '具名指标')+'。'
     if metrics:msg+='原键 '+', '.join(code(mt) for mt in metrics)+'，核该卡的 query-metrics 和 raw 单位后再使用。'
     msg+=' [原脚本位置]('+url(repo,p0,ns[0])+')'
     page=H100;id_='tool-'+sh(bl+p0+str(evidence)+str(metrics))[:14];hgroups[page+'#other-tools'][id_]=msg;dst=page+'#'+id_
    elif all(not re.search(r'--|sm__|dram__|timer|kernel replay|occupancy|cudaEvent',ll[nn-1],re.I) for nn in ns) and (p0.endswith(('.cmake','.toml','.yml','.yaml','.json')) or 'CMakeLists' in p0):
     state='已排除/受限';why='仅登记工具依赖或配置名称，没有本工具下可独立使用的 launch/指标事实'
  if dst:state='具体主行或已有实例'
  out.append([r['physical_r11_selector'],tab,n,r['source_key'],state,dst,why])
 for par,hh in hgroups.items():
  o='\n\n'.join(region(par,a)+' '+m for a,m in hh.items());sub(par,o)
 dump('r15_b_profile_disposition.tsv.gz','selector source_table physical key status primary basis',out);print(Counter(r[4] for r in out))
if __name__=='__main__':run()
