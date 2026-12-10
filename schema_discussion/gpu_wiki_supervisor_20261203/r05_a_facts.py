"""Reconcile atomic findings/instruction fields with the approved page, CSV and query keys."""
from collections import defaultdict,Counter
from pathlib import Path
from r05_a_read import *
from r05_a_csv import get_rows
import urllib.parse

def drafts(name):
    out={}
    for l in (D/('r05_a_'+name+'_手稿.txt')).read_text().splitlines():
        if l.startswith('@'):
            family=l[1:]
            out[family]=[]
        elif l.strip():
            out[family]+=l.split('|')
    return out

def flags(t,definitions):
    return '、'.join(k for k,pattern in definitions.items() if re.search(pattern.replace(chr(8),r"\b"),t,re.I)) or '未明示'

METHOD={'SASS 静态检查':'sass|cuobjdump|nvdisasm','编译可接受性':'compil|ptxas|nvcc|合法|legal','clock64 计时':'clock64','GPU 全局时钟':'globaltimer','NCU 计数器':'\bncu\b|nsight','运行前后计时':'timing|wall.time|elapsed','随机输入/种子':'random|seed','host/CPU 参考':'\bhost\b|\bcpu\b','逐元素/位对照':'bit.exact|element|cell.verify|round.trip|逐','负对照':'neg.control|negative|disproof|反证','参数扫量':'sweep|扫描','与规格/库对照':'spec|reference.derived|vendor.lib|official','分析/估计':'estimate|deriv|analytic|推算|推导','运行返回/正确性':'\brun\b|correct|verify|pass|fail|hang','设备属性':'cudaGetDevice|occupancy API','计量斜率':'slope|斜率'}
CHAIN={'显式依赖链':'dep(?:endency)?[- ]chain|依赖链','依赖结果的回读':'load.to.use|consume.point|pointer.chas|pointer chase|指针追逐','独立工作':'independent (?:mma|acc|reg|instr|slot|stream)|独立(?:指令|累加器|流|地址)','背靠背':'back.to.back|连续提交|背靠背','完成往返':r'round.trip|commit\s*[+→].*wait|completion|往返','尾端等待':'burst|末尾等待|末尾.*wait','单次热态':'warm single|温态单发|热态单','初次冷态':'cold|冷态|冷首','估算/外推':'estimate|predict|估算|推估'}
UNITS=r'(?:cyc(?:les?)?|clk|ns|us|µs|μs|ms|[KMGT]?B|[KMGT]iB|[TGM]?FLOP[Ss]?|[TGM]?MAC|[TGM]?[Ee]lem|[TGM]?op|threads?|warps?|CTAs?|SMs?|bits?|regs?|lanes?|columns?|inst(?:rs?)?|blocks?|tiles?|ULP|MHz|GHz|dB|%|x|×)(?:[/·](?:cyc(?:les?)?|clk|s|SM|GPU|op|instr|read|elem|load|byte|mma|tile|warp|thread|CTA|stage|kernel))+|(?:cyc(?:les?)?|clk|ns|us|µs|μs|ms|[KMGT]?B|[KMGT]iB|[TGM]?FLOP[Ss]?|ULP|MHz|GHz|dB|%|threads?|warps?|CTAs?|SMs?|bits?|regs?|lanes?|columns?|instrs?|blocks?|tiles?)\b|%'
NUM=re.compile(r'(?<![\w.])(?:[-+~≈<>≤≥]?(?:0x[0-9a-fA-F]+|(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?))(?:\s*(?:–|→|~|×|/|\^|\.\.|[-])\s*(?:\d+(?:\.\d+)?))*\s*(?:'+UNITS+r')?',re.I)
def num(t):
    return [m.group().strip() for m in NUM.finditer(t)]
def feature(t):
    p=r'(?i)\b(?:ILP|NMMA|NCHAIN|NREP|STAGES?|CTA|WARPS?|blockdim|grid|threads?|concurrency|ncols|shape|tile|Klog|SMs?|N|K|M|R)\s*(?:=|:|×)\s*[-\d./×x~→–+]+|\b(?:single|one|two|one per|1|2|4|8|16|32|64|128|256|512|1024)[ -](?:warps?|lanes?|CTAs?|SMs?|threads?|independent streams?|independent mma)|\bM\d+N\d+(?:K\d+)?'
    return list(dict.fromkeys(s.strip() for s in re.findall(p,t,re.I)))
def ids(r):
    out=[]
    def scan(x):
        if isinstance(x,dict):
            for k,v in x.items():
                if k in ('claim','why','reason','basis'):continue
                scan(v)
        elif isinstance(x,list):
            for v in x:scan(v)
        elif isinstance(x,str):
            out.extend(re.findall(r'(?<!\w)(?:f|i|c|q|pr|t|p):[\w.%:+/\[\]~-]+',x))
    for k in ('counter_evidence','read_with','scope','overturns'): scan(r.get(k))
    return sorted(set(out))
def anchor(f):return 'microbench/nvidia/B300/instructions.md#'+f.replace('_','-')
def sequence_anchor(key):return re.sub(r'[^\w-]+','-',urllib.parse.unquote(key).lower()).strip('-')
def statements():
    dd=drafts('families')
    prior=readtab('verified_findings'); groups=defaultdict(list)
    for r in prior:groups[r['family']].append(r)
    allrows=[];fm={r['shard']:r for r in readtab('shards')}
    for family,rows in groups.items():
        rows=sorted(rows,key=lambda r:int(r['page_claim_line']))
        bowner=fm[family]['source_topic']=='memory'
        if not bowner:assert len(dd[family])==len(rows)
        for i,row in enumerate(rows):
            row['selfwritten']='' if bowner else dd[family][i]
            row['bowner']=bowner
    def build(row):
        f=row['family'];owner=row['bowner'];a=row['atom_id'];q=exact(a)
        c=q['claim'];assert digest(c)==row['claim_sha256'] and q['citation']==row['citation']
        loc=q['citation'];meth=str(q.get('measured_via',''))
        safety=a in {'f:tcgen05_alloc/M068','f:tcgen05_dealloc/M045','f:tcgen05_dealloc/M046','f:tcgen05_dealloc/M057','f:tcgen05_mma/M068'}
        return {'atom_id':a,'family':f,'finding_no':row['marker'],'topic':fm[f]['source_topic'],'owner':'B' if owner else 'A',
            'source':loc,'platform_page':row['page_id'],'platform_anchor':'r05_a_pages.tsv / '+row['page_id'],'confidence_as_returned':q.get('confidence'),
            'evidence_method':flags(meth,METHOD),'method_key':'get '+a+' /measured_via' if meth else '未给',
            'conditions_and_granularity':([] if safety else feature(c+' '+meth)),'chain_scope':('生命周期核验' if safety else flags(c,CHAIN)),
            'numeric_terms_in_claim':([] if owner or safety else num(c)),'numeric_terms_in_method':([] if owner or safety else num(meth)),
            'condition_result':row['selfwritten'] if not owner else '本族由 B 逐项编写。用同一 f: 键复核 B 主表中的条件、比较或结论。',
            'linked_scope_or_counteratoms':ids(q),'condition_source_keys':[k for k in ('scope','overturns','counter_evidence','read_with') if k in q],
            'proposed_page_anchor':('microbench/nvidia/B300/memory.md#'+f.replace('_','-') if owner else anchor(f)),'main_row':a,'state':'交叉转 B 主行' if owner else '讨论稿已实取'}
    allrows=pool(build,prior)
    write('findings',allrows)

def instructions():
    variants,rr,raw=get_rows();dd=drafts('csv')
    primaries=defaultdict(list);csvrs=[];tables=defaultdict(list)
    for pos,(k,(row,rv,note)) in enumerate(raw.items()):
        file,line=k.rsplit(':',1);table=Path(file).stem;i=len(tables[table]);tables[table].append(k)
        op=row['ptx_or_probe_label'];iid=next(x['atom_id'] for x in variants if x['ptx_or_probe_label']==op)
        metric,v,u,mode=rv;summary=dd[table][i];head=rr[iid]
        meth=(mode if table=='instruction_measured' else '源行未单列测法。详见所引族 finding 或本行条件')
        role='定性判词' if u=='verdict' else '源行的 '+metric
        if any(s in summary for s in ('不可复现','无法重现','未重现')):role+='；旧项受复测反证'
        if metric=='throughput' and 'vs-' in u:role='相对元素吞吐/基线，不是独立指令绝对速率'
        if table=='tensorcore' and int(line) in (11,12):role='逐次提交的批量均值（来源键 latency）'
        src={'atom_id':iid,'source_line_key':k,'carrier_get_id':row['get_primary'],'carrier_pointer':'/source_text/text','row_family':row['source_row_family'],'op':op,'operand_kind':row['operand_kind_in_csv'],'sass':row['sass_in_csv'],'metric':metric,'original_value':v,'original_unit':u,'source_method':meth,'evidence_status':mode if table!='instruction_measured' else 'measured','measurement_role':role,'measure_scope':flags(note,CHAIN),'scope_inputs':feature(note),'row_condition':summary,'primary_anchor':anchor(row['source_row_family']),'row_state':'原值及可见条件已取，尾注截断' if row['notes_reach_next_row_or_end']=='False' else '实取','main_row':iid}
        csvrs.append(src);primaries[iid].append(src)
    assert all(len(dd[k])==len(v) for k,v in tables.items())
    for b in readtab('csv_boundaries'):
        if b['origin'] not in raw:csvrs.append({'source_line_key':b['origin'],'row_state':'该原行首不可见','row_condition':'见 r05_a_partial.tsv 的正式替代入口及可见范围'})
    write('csv_facts',csvrs)
    fields=[];vs=[]
    for r in variants:
        iid=r['atom_id'];q=rr[iid];records=primaries[iid];fam=r['get_claim_family'];main=anchor(fam)
        for container in ('measured','verdict'):
            for mk,val in q.get(container,{}).items():
                split=mk.split(' (',1);base=split[0];unit=split[1][:-1] if len(split)>1 else ''
                hits=[x for x in records if x['metric']==base and (not unit or x['original_unit']==unit)]
                note=[x['row_condition'] for x in hits]
                fields.append({'atom_id':iid,'family':fam,'container':container,'metric':mk,'pointer':'/'+container+'/'+mk.replace('~','~0').replace('/','~1'),'projected_value_as_returned':val,'row_units':list(dict.fromkeys(x['original_unit'] for x in hits)),'matching_source_rows':[x['source_line_key'] for x in hits],'source_field_without_matching_csv_row':('见原子合并投影；该历史 CSV 行没有返回或指标名称不同' if not hits else ''),'atom_citation':q['citation'],'row_methods':list(dict.fromkeys(x['source_method'] for x in hits)),'conditions':note,'anchor':main,'combined_row_count_in_field':int(m.group(1)) if (m:=re.search(r'\[(\d+) rows?',str(val))) else '', 'disposition':'合并投影已取；各历史观测按源行分列'})
        vs.append({'atom_id':iid,'formal_opcode_or_probe':r['ptx_or_probe_label'],'family':fam,'classification':r['variant_groups'],'get_citation':q['citation'],'exact_instr':'instr '+r['ptx_or_probe_label'],'recorded_opcode_sass':r['sass_returned'],'recorded_operand_kind':r['operand_kind_returned'],'csv_rows':[x['source_line_key'] for x in records],'further_pending':r['pending_ids'],'measured_metrics':list(q.get('measured',{})),'verdict_keys':list(q.get('verdict',{})),'summary':[x['row_condition'] for x in records],'scope':main,'state':'变体实取；数值按 fields 和 csv_facts 的原单位/作用域'})
    write('fields',fields);write('variants',vs)
if __name__=='__main__':
    {'findings':statements,'instructions':instructions}[sys.argv[1]]()
