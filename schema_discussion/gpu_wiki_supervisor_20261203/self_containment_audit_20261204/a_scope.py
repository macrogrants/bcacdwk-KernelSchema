"""Reproduce A's line/page indexes. No sources outside the delivered Wiki are consulted."""
from pathlib import Path
from collections import Counter, defaultdict
import csv,re,hashlib,unicodedata,html
from a_routes import W,D,EXPLICIT,NAMES,write
A='microbench/nvidia/B300/'
P=lambda stem:A+stem+'.md'
ML='hardware/amd/MI300X_hardware_datasheet.md'; HC='hardware/nvidia/B300_hardware_datasheet.md'; HB='hardware/nvidia/B200_hardware_datasheet.md'; HC100='microbench/nvidia/H100/memory.md'
HAND={'probe-methods-instructions','probe-methods-memory','probe-methods-warp-collectives'}
BLOCK={P(s) for s in HAND|{'reported-observations','derived-quantities','probe-aggregate-metrics'}}
EXTRA={'README.md',ML,*[P(t) for t in ['cycle-cyclescope','model-sources-execution','model-sources-storage','model-sources-umma','flashkda-phase-budget']]}
CAT={
    'get_uid':r'(?<![A-Za-z0-9_])get\s+[`\x27\x22]?[A-Za-z]+:[^\s`|,;]+',
    'query_script':r'b300kb/tools/query\.sh',
    'derive_call':r'(?:`|^ath\s+)derive\s+(?:[a-z_]+|--[a-z-]+)',
    'cells_call':r'`cells\s+c:[\w/]+', 'verify_call':r'query\.sh\s+verify\s+--group',
    'raw_typed_key':r'(?<![A-Za-z0-9_:])(?:f|pr|c|n|i|p|q|t|d):[A-Za-z][\w%.:/-]*/',
    'query_template':r'bash b300kb/tools/query\.sh get <原键>',
    'historical_repo':r'kernel_wiki/|schema_discussion/|(?:^|[^\w])collect/|source_record|<repo>',
    'local_runtime':r'(?<![A-Za-z0-9_:/.-])(?:~/|/(?:home|tmp|mnt|opt|usr|workspace|root|scratch|data)/|(?:\./)?tools/input_att\.yaml|\.\./(?:src|build|data|scripts)/)|\$(?:\{)?[A-Z][A-Za-z0-9_]*',
    'origin_path_marker':r'(?<![\w-])(?:data/idioms/|data/arch/|(?:analysis|campaign-[^/ ]+|probe|reference-projects|experiments|registries|raw|tools|configs)/|[a-z_]+\.csv:\d+|\w+\.jsonl\b|reconcile_report\.md)',
    'probe_source':r'驱动脚本=|探针=[^；;\s]+\.(?:cu|py|cc)',
    'access_notice':r'原授权|原包访问权|授权(?:受众|查询)|未公开本例',
    'author_private':r'原样本仅有私有位置|作者的运行产物|原 \$A 本地样本未发布|六份 NCU 输入未随固定树发布',
    'earlier_handoff':r'前期资料(?:\s*[A-Za-z][A-Za-z0-9_/-]*)?|cross_ref\.md|csv_facts|repro/hw_context|内部附注',
    'known_limit':r'完整回显需 ATH 维护者|1,310 个身份未定|物理轴未列|in_flight 档位未定|原格未给具体计时边界|固定 sources\.json 未找到这个 ID|未发布数表|未公开本例|尾注截断',
    'lookups':r'(?:参考|参见|详见|另参|另行核验|回查|回到原(?:行|件|包)|见原(?:文|事实|行|件)|按原(?:权限|包|授权)|授权查询|原键|原始记录|同一(?:原)?报告|原 UID|原证|原方)',
}
CRE={k:re.compile(v,re.I if k!='local_runtime' else 0) for k,v in CAT.items()}
KEYCATS={'get_uid','query_script','derive_call','cells_call','verify_call'}

def nearest(lines):
 current=''; section=''; out=[];seen=Counter(); ids=[]
 for ln,line in enumerate(lines,1):
  if extr:=re.findall(r'<a\b[^>]*\bid="([^"]+)"',line):
   ids=extr
   if line.lstrip().startswith('<a '):section=extr[0]
  else:ids=[]
  if h:=re.match(r'^(#{1,6})\s+(.+?)\s*$',line):
   t=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',h[2]); t=html.unescape(t).lower().replace(' ','-');t=''.join(c for c in t if c in '_-' or unicodedata.category(c)[0] not in 'PCSZ');z=seen[t];seen[t]+=1;current=t+(f'-{z}' if z else '');
   if not any(x.lstrip().startswith('<a ') for x in lines[max(0,ln-4):ln-1] if x.strip()):section=''
  out.append(ids[0] if ids else section or current)
 return out

def main():
 fs=[W/'README.md',*sorted((W/'hardware').rglob('*.md')),*sorted((W/'microbench').rglob('*.md'))]; enum=[];loc=[];case=[];cc=Counter(); pages=defaultdict(set)
 for f in fs:
  p=str(f.relative_to(W));lines=f.read_text().splitlines();anchors=nearest(lines);allhits=defaultdict(list);hitnames=set();asets=defaultdict(list)
  for i,line in enumerate(lines,1):
   masked=EXPLICIT.sub('',line); hits={k:m[0] for k,r in CRE.items() if (m:=r.search(masked))}; names=[m[1].lower() for m in NAMES.finditer(masked)]
   for name in sorted(set(names)):
    k='name_'+name;hits[k]=name;hitnames.add(name)
   if hits:
    for k in hits:allhits[k].append(i)
    loc.append([p,i,anchors[i-1],','.join(hits.keys()),' / '.join(sorted(set(v[:60] for v in hits.values())))])
  hasquery=bool(KEYCATS & allhits.keys()); local=hasquery or p in EXTRA; hasblock=p in BLOCK
  role=('①–步骤与字段' if hasblock else '②–仅核原件或重放' if local else '③–域内正文或公开来源')
  tags=[]
  if hasquery: tags.append('原 ATH 查询脚本/UID/verb')
  if p=='README.md': tags.append('原授权包/ATH UID 总说明')
  if p in [HC,P('device-query')]:tags.append('KernelSchema 固定提交内历史 L20D 原包')
  if p==ML:tags.append('rocprofv3 旧命令/YAML/decoder/$KERNEL；原章有 URL')
  if p in [P('source-conditions'),P('cycle-cyclescope')]:tags.append('CycleScope 作者 $A 未发布样本')
  if p in [P('model-sources-'+x) for x in ['execution','storage','umma']]:tags.append('CycleScope 登记/未发布原始样本')
  if p==P('flashkda-phase-budget'):tags.append('FlashKDA 作者缺六份 NCU 输入')
  if p in {P(s) for s in HAND}:tags.append('前期资料 B 跨表映射/原 UID')
  if p==P('probe-methods-instructions'):tags.append('csv_facts 域内无资源')
  if p==P('reported-observations'):tags.append('42 条上报的 repro/hw_context 转给原 UID')
  if p in [P('probe-aggregate-metrics'),P('derived-quantities')]:tags.append('正文给裸 cells/derive 和结果；逐字回放缺查询后端')
  if p in [HB,P('cycle-ublkcp')]:tags.append('前期资料标记与明确 URL 并列')
  if p==HC100:tags.append('pattern 定义转公开原文，保留测值/若干解释')
  if p.startswith('microbench/t-head'):tags.append('原项目未发布数表')
  if p==P('instructions'):tags.append('维护者才可补完整回显；1310 原身份未定')
  if p==P('memory'):tags.append('旧 CSV 缺行首/尾；对照已知与未知')
  if p==P('warp-collectives'):tags.append('页内独立 PTX，正常依赖 Toolkit')
  if 'known_limit' in allhits:tags.append('明载原材料边界；筛选标记')
  if 'probe_source' in allhits:tags.append('原探针/驱动文件名')
  if 'earlier_handoff' in allhits and not any('前期资料' in x for x in tags):tags.append('前期资料等出典标记，逐行定位')
  if 'query_template' in allhits:grant='固定版/原授权+相对根命令'
  elif hasquery and (re.search(r'原授权|授权受众|原包访问权',f.read_text())):grant='页内明示原授权'
  elif hasquery and '授权' in f.read_text():grant='表头或正文写授权查询'
  elif hasquery:grant='本页未注明原授权或工具'
  else:grant='参见定位'
  first=min([i for k in KEYCATS for i in allhits.get(k,[])],default=0)
  enum.append([p,len(lines),role,int(local),int(hasquery),int(hasblock),';'.join(tags),grant,first,' / '.join(f'{k}={len(v)}' for k,v in sorted(allhits.items()))]);
  for k in allhits:pages[k].add(p)
  cc.update([role]);cc['local']+=local;cc['query']+=hasquery;cc['extra']+=p in EXTRA
 write('a_scope_pages.tsv',[['relative_page','lines','primary_reader_role','nonnetwork_reference_or_replay','explicit_ATH_backend_call','higher_priority_reading_or_primary_step_gap','evidence_types','query_access_wording','first_query_line','pattern_counts']]+enum)
 write('a_scope_localizers.tsv.gz',[['relative_page','line','anchor_at_row_or_section','pattern_classes','first_matched_terms_only']]+loc)
 print('count',cc,'lines',len(loc),'pgs patterns',[(k,len(v)) for k,v in sorted(pages.items())]);print('all checked',sum(len((W/r[0]).read_text().splitlines()) for r in enum),'query',sum(int(r[4]) for r in enum))
if __name__=='__main__':main()
