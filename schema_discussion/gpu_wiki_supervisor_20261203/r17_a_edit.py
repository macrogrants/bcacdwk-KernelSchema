"""Produce the hardware and microbenchmark publication from the signed R16 byte stream."""
import csv
import gzip
import hashlib
import io
import os
from collections import Counter, defaultdict
from pathlib import Path
import posixpath as pp
import re
import tarfile
from urllib.parse import unquote, urlsplit

D = Path(__file__).resolve().parent
W = D.parents[1] / 'gpu_wiki'
B300 = 'hardware/nvidia/B300_hardware_datasheet.md'
MB = 'microbench/nvidia/B300/'
AID = re.compile(r'<a id="([^"]+)"></a>')
LINK = re.compile(r'\[([^\]\n]*)\]\(([^()\s]+)\)')
GET = re.compile(r'`get ([qfic]:[^ `]+)`')
SPLIT = re.compile(r'(?<!\\)\|')
stats = Counter()
reloc = {}
aliases = {}
old_location = {}
section_titles = {}
events = []
def digest(b):
    return hashlib.sha256(b).hexdigest()
def rows(name):
    with (gzip.open if name.endswith('.gz') else open)(D/name,'rt',newline='') as f:
        yield from csv.DictReader(f,delimiter='\t')
def write(name, header, records):
    import contextlib
    with contextlib.ExitStack() as stack:
        raw=stack.enter_context(open(D/name,'wb'))
        if name.endswith('.gz'):
            raw=stack.enter_context(gzip.GzipFile(filename='', fileobj=raw,mode='wb',mtime=0))
        f=stack.enter_context(io.TextIOWrapper(raw,encoding='utf-8',newline=''))
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow(header.split());wr.writerows(records)
def baseline():
    signed={r['page']:r['sha256'] for r in rows('r16_a2_final_pages.tsv')}
    with tarfile.open(D/'r17_a_r16_input.tar.gz') as tf:
        old={m.name:tf.extractfile(m).read() for m in tf if m.isfile()}
    assert len(old)==193 and all(digest(v)==signed[p] for p,v in old.items())
    return {k:v.decode() for k,v in old.items()}
def fields(s):
    return [x.strip() for x in SPLIT.split(s.strip()[1:-1])]
def line(cells):
    return '| '+' | '.join(cells)+' |'
def table(header, body):
    return [line(header),line(['---']*len(header)),*[line(r) for r in body]]
def sourcejoin(a,b):
    return a+'#'+b if b else a
def dest(origin,link):
    u=urlsplit(link)
    if u.scheme or u.netloc or (u.path and not u.path.endswith('.md')):return None
    return sourcejoin(pp.normpath(pp.join(pp.dirname(origin),unquote(u.path))) if u.path else origin,unquote(u.fragment))
def href(origin,target):
    p,_,a=target.partition('#')
    return (pp.relpath(p, pp.dirname(origin)) if p!=origin else (pp.basename(p) if not a else ''))+ ('#'+a if a else '')
def follow(ref):
    visited=set()
    while ref in aliases or ref in reloc:
        assert ref not in visited,ref
        visited.add(ref);ref=aliases.get(ref) or reloc[ref]
    return ref
def alias(p,k,target,reason):
    a=sourcejoin(p,k);assert a!=target
    assert a not in aliases or aliases[a]==target,a
    aliases[a]=target;stats[reason]+=1
def refix(s,old,new):
    def repl(m):
        ref=dest(old,m[2])
        if not ref:return m[0]
        target=follow(ref)
        if old==new and target==ref:return m[0]
        return '['+m[1]+']('+href(new,target)+')'
    return LINK.sub(repl,s)
def one_uid(s):
    matches=GET.findall(s)
    return matches[0] if len(matches)==1 else None

# Moving these groups keeps the nine-section card usable while allowing each
# experimental or model table to be read and cited at its physical row.
groups={
 'device-query':('怎样从同一实例核对资源上限、拓扑与工具版本？','Moral 的设备属性按原 CSV 列读。CUDA 能力表、occupancy 模型与编译工具的接受条件分别标来源及版本。',
  [238,641,1302,1434,1893,2252,2415,2678,2696,2741,2770,2818,3062]),
 'clock-and-scaling':('负载、时钟和参与 SM 数怎样改变观测结果？','比较整卡与局部 SM 时先选相同的操作和计时窗。板功耗、SM 时钟与 event 算力各有独立的观测量。',[296,522,1212,2556]),
 'instance-memory-and-links':('这台 B300 的拷贝、缓存与通信路径分别测到了什么？','拷贝方向以请求方和端点为准。HBM 控制器、L2 分区、TLB、NVLink 与跨栏模型分别给出实例返回的数值、推导或缺项。',[1421,1732,1748,1772,1783,1813,1824,1835,1861,1995,2009,2113,2481]),
 'tensor-and-sm-models':('SM 模型、两 CTA 协作与精度怎样影响峰值分母？','实机测值、软件模型与系列规格在各表带有来源。双 CTA 的操作数分布、线程束发射、FP4 的 scale 和操作数来源分别选择。',[367,403,463,1447,2274,2785,2871]),
}
named_titles = {
 'cross architecture peaks':'跨架构代码采用的峰值', 'effective clock':'活跃 SM 数与有效时钟','实例 / gpc tpc':'双 CTA 和 SM 子部件的模型与实测','实例 / hbm controller hbm stack':'HBM stack 的模型','实例 / l2 cache l2 partition':'L2 分区的模型与实例字段','实例 / mmu tlb':'地址转换的模型与实例字段','实例 / xbar observability':'片上互联的可观察量','resource registers':'寄存器分配与驻留','resource smem':'共享内存分配','resource tmem':'Tensor Memory 分配','resource warps':'warp 驻留','source assumptions':'资料中使用的设备假设','lds bank groups':'LDS bank 分组',
}
def split_card(old):
    ls=old[B300].splitlines()
    head=ls[:235]
    assert not head[-1].strip() and AID.search(ls[235])
    hdrs=[i for i,l in enumerate(ls) if (l.startswith('### ') or l.startswith('## ')) and i>=235]
    starts=[]
    for idx in hdrs:
        j=idx-1
        while not ls[j].strip():j-=1
        starts.append(j if AID.fullmatch(ls[j]) else idx)
    defs={t.partition(']:')[0]+']':t for t in ls if re.match(r'^\[[^]]+\]: ',t)}
    sub={i+1:n for n,(_,_,items) in groups.items() for i in [k-1 for k in items]}
    result=defaultdict(list);out={}
    for idx,start,end in zip(hdrs,starts,starts[1:]+[len(ls)]):
        n=sub.get(idx+1)
        target=MB+n+'.md' if n else B300
        block=ls[start:end];out.setdefault(target,[])
        if target!=B300:
            for a in AID.findall('\n'.join(block)):
                reloc[sourcejoin(B300,a)]=sourcejoin(target,a)
            for k,v in defs.items():
                if any(re.search(r'\]'+re.escape(k),s) for s in block):out[target].append(v)
        else:
            assert idx+1 in (591,3237), (idx+1,ls[idx])
        block=[s.replace(' · [正文](', ' · [卡型概览](') if s.startswith('#') else s for s in block]
        result[target].extend(block)
    head=[t for t in head if not t.startswith('[查看此题的其他工况与出处]')]
    # Keep independent specification questions within the corresponding numbered section.
    result[B300]=head+result[B300]
    for n,(h,desc,_) in groups.items():
        p=MB+n+'.md'
        result[p]=['# B300 · '+h,'',desc+' [B300 九项规格]('+href(p,B300)+') · [Wiki 入口](../../../README.md)','',*result[p],*dict.fromkeys(out[p])]
    return result
def tidy_legacy(s):
    subs={
     '原字段复核；原字段复核；原字段复核':'原记录','来源中的参数与具名操作见同一行的条件字段。':'',
     'H1/H2 按各自设备':'公开工程与 ATH 按各自设备','H2 的 TMA':'ATH 的 TMA','H2 旧 linear':'ATH 的 linear','归 H2 原 vector/alignment 条件':'按 ATH 的 vector/alignment 条件',
     'H2 现场':'ATH 现场','H1 读写/归约混跑':'工程中读写/归约混跑','H2 原':'ATH 原',
     '（依原稿）；原稿仅据 SM100，B300 须有 10.3 的版本化合同。':'（SM100；B300 另核工具版本和 10.3 目标）',
     '按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。 ':'',
     '以下各项按具名操作、来源修订和出现该结果的工况列出。 ':'',
     ' · 参数选择':'','的方法与判读 · 测法及适用条件':'的测法与边界','`原字段复核` · ':'',
     '原字段复核；原字段复核':'原记录','`原记录` · ':'','均为 null':'为 null',
     '原变体未单列测法 · 独立试验 ':'旁证 ','方法类别见本行报告方法/试验名；':'',
     '源行未单列测法。详见所引族 finding 或本行条件；各独立旁证的测法和结果 ':'族探针旁证：',
     '源格未单列计时窗':'未列计时窗','适用键与约束':'准入条件','原卡历史资料怎样区分指令、峰值和用途':'历史规格',
     '固定历史资料的原卡与字段':'历史字段','已返回的原曲线能回答什么？ · 固定测量或模型曲线的逐点值':'按原下标读曲线',
     '的参数与测量口径 · 参数选择':'的测量和模型参数','ATH 原授权实例与模型':'ATH 实例与模型',
     '各自的原记录身份是':'原记录类型为','单实例重复查询合引':'同一实例',
     '采用返回下标，物理轴需回原测具名工况':'下标为返回顺序，物理轴未列','；须按原证据身份使用':'',
     '源行未逐项写明测法':'原行未列测法','证据与独立的测量轴':'来源与测量轴',
     '按各卡原查询字段处置。':'','四个 HIT 是示意或比较。':'','H1 具名 H100 卡档':'H100 卡档',
    }
    for a,b in subs.items():s=s.replace(a,b)
    if s.startswith('#'):
        for a,b in named_titles.items():s=s.replace(' '+a,' '+b)
        s=re.sub('：这台实例给出了哪些值？$', '的实例返回',s)
    if s.startswith('|'):
        s=s.replace('published model coordinate; attribution by field only','发布模型值，来源按字段登记').replace(' ·  · ',' · ').replace('—；[','[')
        s=re.sub(r'(?<![A-Za-z])((?:G|M)Hz|TB/s|GB/s|B/clk/SM|TFLOPS|TOPS|KB/SM|GB) \1(?=[ ；|。])',r'\1',s)
    return s
def build_aliases(old, section):
    # Select the richer record only for identical formal UID and a compatible
    # scalar. Extra application conditions from an older row travel with it.
    candidates=defaultdict(list);supplement=defaultdict(list)
    for p,v in section.items():
        for s in v:
            if not s.startswith('|'):continue
            cells=fields(s);uid=one_uid(s)
            if uid and len(cells) in (3,4) and re.search(r'<a id="v-[^"]+"></a>',cells[0]) and uid.startswith('q:'):
                candidates[uid].append((p,s,cells))
    removed=set()
    for p,ls in section.items():
        for s in ls:
            if not s.startswith('| <a id="ath-'):continue
            c=fields(s);uid=one_uid(s)
            if not uid or uid not in candidates:continue
            choices=sorted(candidates[uid],key=lambda x:(x[0]!=p,-len(x[1])))
            target,main,mc=choices[0]
            v=c[1].strip();mv=mc[1]
            if v not in mv and v not in ('未给单标量','无单标量') and not v.startswith('text_chars='):
                # A repeated UID with a different scalar or unit remains its own answer.
                if not (v.startswith('未给单标量 ') and '无单标量' in mv and v.split()[-1] in mv):continue
            extra=c[2] if len(c)==4 else ''
            extra=extra.replace('ATH B300 / sm_103 系列；','')
            if extra.startswith('原机/编译版本只取'):extra=''
            # Identical array displays introduced by the same lookup path.
            extra=re.sub(r'^(\[[^]]+\]) \1$',r'\1',extra)
            if extra and extra not in main:
                if extra.replace('"','').lower() not in main.lower():
                    supplement[target,main].append(extra)
            a=AID.findall(s)[0]; t=AID.findall(mc[0])[-1]
            alias(old_location[p],a,sourcejoin(old_location[target],t),'same_uid')
            removed.add((p,s))
    return removed,supplement

def clean_hist_units(c):
    # Undo the slash split in historical materialization, for example
    # "FP32 (Tensor Core / TF32)" and "FP16 / BF16 (Tensor Core)".
    if ' / ' in c[2] and ' = ' in c[2]:
        prefix,sep,tail=c[2].partition(' / ')
        if sep and ' = ' not in prefix and (')' in prefix or prefix in ('FP6','FP8','TF32','BF16','FP16','INT4','FP4','FP32','INT8')):
            c[1]+=' / '+prefix
            c[2]=tail.replace('；'+prefix+' / ','；')
    return c

def normval(s):
    m=re.match(r'([\d.,]+)\s+(TFLOPS|TOPS|GFLOPS)\b',s, re.I)
    return (float(m[1].replace(',','')),m[2].upper()) if m else None

def hw_pairs(p,ls):
    hist=[];joins=defaultdict(list);remove=set()
    for l in ls:
        if ('?plain=1#L' not in l or 'hardware_specs_' not in l or not l.startswith('| <a ')):continue
        c=clean_hist_units(fields(l))
        if len(c)!=4 or not re.search(r'Peak (?:T|G)FLOPS|Peak TOPS',c[2],re.I):continue
        vals=[normval(x.split(' = ',1)[-1]) for x in c[2].split('；')[:2]]
        hist.append((l,c,vals))
    for l in ls:
        if not l.startswith('| <a ') or 'dtype=' not in l or 'provenance=architecture-analysis' not in l:continue
        c=fields(l)
        if len(c)!=4:continue
        match=re.fullmatch(r'([\w]+) (dense|sparse_2to4)',AID.sub('',c[0]))
        if not match:continue
        typ,mode=match.groups();v=normval(c[1]);idx=int(mode!='dense')
        if v is None:continue
        opts=[x for x in hist if re.search(r'\b'+re.escape(typ)+r'\b',x[1][1],re.I) and len(x[2])>idx and x[2][idx]==v]
        # Same provenance, value, phase, unit, card page and precision. Keep
        # the independent JSON engine label even if the Markdown uses another.
        if len(opts)!=1:continue
        h,cc,_=opts[0];aid=AID.findall(c[0])[0];tid=AID.findall(cc[0])[0]
        engine=re.search(r'raw engine=([^;；]+)',c[2])
        arch=re.match(r'([^；]+)；arch=([^;]+); sm_arch=([^;]+); cc=([^;]+)',c[2])
        desc=typ.upper()+' '+('dense' if not idx else '2:4')
        if engine:desc+='，'+engine[1]
        if arch:desc+='，'+', '.join(x for x in arch.groups() if x!='None')
        tail=c[2].partition('provenance=architecture-analysis')[2].lstrip('; ')
        if tail and tail not in cc[3]:desc+='，'+tail
        joins[h].append((desc,c[-1]));remove.add(l)
        alias(old_location[p],aid,sourcejoin(old_location[p],tid),'same_card_peak')
    return joins,remove

def mk_probe(header, data):
    # Rows for each tested setting retain all original fields. Split scalar
    # columns only where a stable unit and a genuinely comparable axis exist.
    kind=header[0]; used=set()
    if kind=='受影响的操作':
        return table(['操作','这些工况未给的字段','对应工况数'],[
            [c[0],c[1],m[1] if (m:=re.search(r'回引此行的 (\d+) 个具体工况',c[2])) else c[2]] for c in data])
    if kind=='对应工况' and header[1]=='按原顺序配对的轴与单位':
        for c in data:
            pts=c[-1].split('；')
            if len(pts)>3:
                import itertools
                chunks=[(k,len(list(g))) for k,g in itertools.groupby(pts)]
                new='；'.join(k if n==1 else k+' × '+str(n) for k,n in chunks)
                if len(new)<len(c[-1]):c[-1]=new;used.add('runs')
        return (['“值 × 次数”表示连续相同的原样点。',''] if used else [])+table(header,data)
    if kind=='对应工况' and header[1]=='状态':keycol=2
    elif kind=='原操作、窗口与状态':keycol=2
    else:return None
    rc=[dict() for _ in data];cols=[];units=defaultdict(set)
    for i,c in enumerate(data):
        for v in c[keycol].split('；'):
            m=re.fullmatch(r'([^=]+)=(-?[\d.]+(?:[eE][+-]?\d+)?)\s+(.+)',v)
            if not m:break
            k,val,u=m.groups()
            if k in rc[i]:break
            if k not in cols:cols.append(k)
            units[k].add(u);rc[i][k]=(val,u)
        else:continue
        return None
    if not cols or len(data)<3 or all(len(k)==1 for k in rc):return None
    stable=[k for k in cols if len(units[k])==1]
    if len(stable)!=len(cols) or len(cols)>40:return None
    common=[k for k in cols if all(k in x for x in rc) and len({x[k] for x in rc})==1]
    varying=[k for k in cols if k not in common]
    out=[]
    if common:
        out+=['共同值：'+'，'.join(k+' = '+' '.join(rc[0][k]) for k in common)+'。','']
    # Up to 7 columns are directly named. Larger sparse records have groups
    # of 3 related metrics sharing a unit-bearing header and an ordered tuple.
    sparse=[k for k in varying if sum(k in x for x in rc) < len(rc)*0.68]
    if len(varying)<=7:sparse=[]
    dense=[k for k in varying if k not in sparse]
    chunks=[[k] for k in dense] if len(dense)<=7 else [dense[i:i+3] for i in range(0,len(dense),3)]
    if any(len(g)>1 for g in chunks):
        out+=['同一格的值依表头顺序排列。— 表示该工况未给此项。','']
    heads=[' / '.join(k+' ('+next(iter(units[k]))+')' for k in g) for g in chunks]
    if sparse:heads.append('该工况的其他量')
    h=header[:keycol]+heads+header[keycol+1:]
    body=[]
    for c,rec in zip(data,rc):
        measures=[' / '.join(rec[k][0] if k in rec else '—' for k in g) for g in chunks]
        if sparse:measures.append('；'.join(k+'='+' '.join(rec[k]) for k in sparse if k in rec) or '—')
        body.append(c[:keycol]+measures+c[keycol+1:])
    stats['pivoted_measurement_rows']+=len(data)
    return out+table(h,body)
CYSHA='8cc965b1593e5e050b178bb62fbbdc9be0d184e8'
CYROOT=Path.home()/'gpu_wiki_collect_20261203/h3/CycleScope-project/CycleScope'/CYSHA/'configs/mechanism_tree/blackwell'
CYURL='https://github.com/CycleScope-project/CycleScope/blob/'+CYSHA+'/configs/mechanism_tree/blackwell/'
def service_branches(path):
    """Locate guarded field objects in the publisher's actual pretty-printed JSON."""
    import json
    source=path.read_text();tree=json.loads(source)
    assert json.dumps(tree,ensure_ascii=False,indent=1)==source.rstrip()
    positions={}
    def index(obj,trail,ln):
        if trail and (trail[-1]=='fields' or len(trail)==1):positions[trail]=ln
        if not isinstance(obj,(dict,list)):return
        cursor=ln+1
        items=obj.items() if isinstance(obj,dict) else enumerate(obj)
        for key,value in items:
            index(value,trail+(key,),cursor)
            cursor+=len(json.dumps(value,ensure_ascii=False,indent=1).splitlines())
    index(tree,(),1)
    leaves={}
    def visit(op,n,tr,guards):
        g=n.get('guard')
        if g:guards=guards+((str(g['axis']),str(g['operator']),str(g['value'])),)
        if 'fields' in n:
            leaves[op,guards]=(positions[tr+('fields',)],n['fields'])
        if 'parameter' in n:visit(op,n['parameter'],tr+('parameter',),guards)
        for i,c in enumerate(n.get('children',[])):visit(op,c,tr+('children',i),guards)
    for op,n in tree.items():visit(op,n,(op,),())
    return leaves

def service_table(d):
    root='leaves/instruction.service.json'
    leaves=service_branches(CYROOT/root)
    controls=[]
    fields_=['issue_interval_cycles','result_latency_cycles','completion_latency_cycles']
    out=[]
    for c in d:
        ss=AID.sub('',c[0]); guard=ss.partition('；[')[2]
        sections=re.split(r'；(?=谓词)',ss.partition('；[')[0])
        positions=[];actual_data=[]
        conds=tuple(re.findall(r'axis=([^，]+)，operator=([^，]+)，value=([^,;；\]]+)',guard))
        for b in sections:
            a=b.replace('谓词开','predicated_on=1').replace('谓词关','predicated_on=0').replace(' / ','/operation_class=').replace('，不同值数=','/match_distinct_values=')
            p='instruction.service.root/'+a
            if (p,conds) not in leaves:raise ValueError((p,conds))
            ln,raw=leaves[p,conds];positions.append(ln);actual_data.append((p,ln,raw))
        vals=dict(x.split('=',1) for x in c[1].split('；') if '=' in x)
        extra_cycle_fields=[k+'='+v for k,v in vals.items() if k not in fields_]
        for path,ln,raw in actual_data:
            for k,v in vals.items():
                value=raw[k]['model']['value']
                assert float(v.partition(' ')[0])==float(value),(p,k,v,value)
            for field,record in raw.items():
                controls.append([AID.findall(c[0])[0],path,str(conds),ln,field,record['model'].get('value',''),','.join(record['sources'])])
        evidence=defaultdict(list)
        for clause in c[3].split('；'):
            g=re.fullmatch(r'(.*?) ← (.*?)（([^（）]+)）',clause)
            if not g:return None
            # Exact field-to-registered-ID lists remain in the cited leaf;
            # preserve the distinct evidentiary classes for each field here.
            kind={'published model coordinate; attribution by field only':'发布模型值','structural convention':'结构约定','placeholder':'占位'}.get(g[3],g[3])
            evidence[kind].extend(g[1].split(', '))
        # A branch URL goes to the complete set of per-field sources and guards.
        if not positions: return None
        loc=' · '.join('[L'+str(n)+']('+CYURL+root+'#L'+str(n)+')' for n in positions)
        label=c[0].replace('；谓词开 / ','、').replace('谓词开 / ','')
        def short(k):
            return {'completion_latency_cycles':'完成','result_latency_cycles':'结果','issue_interval_cycles':'发射','issue_group_resource':'发射组','resource':'资源','max_inflight':'在途上限','queue_class':'队列'}.get(k,k)
        ev='；'.join(kind+'：'+'、'.join(short(x) for x in cols) for kind,cols in evidence.items())
        other=c[2].replace('issue_group_resource=','发射组=').replace('max_inflight=','在途上限=').replace('queue_class=','队列=').replace('resource=','资源=')
        if extra_cycle_fields:other+='；'+'；'.join(extra_cycle_fields)
        out.append([label,*[vals.get(k,'—').removesuffix(' cycles') for k in fields_],other,ev+' · '+loc])
    write('r17_a_model_field_sources.tsv.gz','reader_anchor branch guards source_fields_line field value publisher_source_ids',controls)
    stats['service_rows']+=len(out)
    return ['除标出“谓词关”的行，其余操作均在谓词开时选择。发射、结果、完成三列均以 cycles 计；— 表示该分支未给此字段。每行源链接指向对应操作的模型分支，含守卫与逐字段来源。','']+table(['谓词、SASS 操作和分支条件','发射间隔','结果可用','完成','路由与在途资源','字段证据与原分支'],out)

def reduce_generic(header,data):
    if len(data)<3:return table(header,data)
    # Hoist repeated whole columns, including the true method or experimental
    # evidence shared by every point. Keep the row ID in a varying column.
    repeated=[i for i in range(len(header)) if len({r[i] for r in data})==1 and not AID.search(data[0][i])]
    if len(repeated)==len(header) or not repeated:return table(header,data)
    keep=[i for i in range(len(header)) if i not in repeated]
    common='。'.join(header[i]+'：'+data[0][i] for i in repeated if data[0][i] not in ('—',''))
    result=[common+'。',''] if common else []
    return result+table([header[i] for i in keep],[[c[i] for i in keep] for c in data])

def optimize_table(p,raw,removed,sup,joins,rm,by_phase=True):
    header=fields(raw[0]);data=[]
    if header[0]=='原操作、窗口与状态' and by_phase:
        phases=defaultdict(list)
        for s in raw[2:]:
            c=fields(s)
            m=re.search(r'(?:^|；)(阶段|cell)=([^；]+)',c[1])
            phases[m[2] if m else ''].append(s)
        if '' not in phases and 1<len(phases)<=16:
            names={'ilp':'独立累加器','div':'谓词与分歧','chain':'依赖链','coex':'共存负载','sweep':'参数扫描','warp':'warp 并发'}
            out=[]
            for phase,part in phases.items():
                out+=['**'+names.get(phase,phase)+'**','']+optimize_table(p,raw[:2]+part,removed,sup,joins,rm,False)+['']
            return out
    for l in raw[2:]:
        if (p,l) in removed or l in rm:continue
        c=fields(l)
        if len(c)!=len(header):return raw
        if p.startswith('hardware/') and header[0]=='板型或原架构':
            c=clean_hist_units(c)
            if c[2].startswith(AID.sub('',c[0])+' = '):c[2]=c[2].partition(' = ')[2]
        if l in joins:
            c[-1]+=' · '+' · '.join(s.replace('[','['+name+'，',1) for name,s in joins[l])
        if (p,l) in sup:
            idx=2 if len(c)==4 else 1
            c[idx]+='；'+ '，'.join(dict.fromkeys(sup[p,l]))
        data.append(c)
    if not data:return []
    data=same_scope_rows(p,header,data)
    if header[0]=='参数或技术问题' and len(data)>3:
        source_groups=defaultdict(list)
        for c in data:
            m=re.fullmatch(r'(?:(\[Moral 数据包\]\([^ )]+\)) )?`([^ `；]+)；同名作者 CSV row (\d+) col (\d+)`',c[-1])
            if m:
                key=(m[1] or '',m[2],m[3],c[2] if len(c)==4 else '')
                source_groups[key].append((c,m[4]))
            else:source_groups[None].append((c,''))
        if any(k for k in source_groups):
            out=[]
            for group,part in source_groups.items():
                if not group:
                    hh,dd,notes=table_scope(p,header,[c for c,_ in part]);out+=notes+reduce_generic(hh,dd)+[''];continue
                pub,path,rn,scope=group
                allblank=all(c[1].endswith(' CSV 单位行为空') for c,_ in part)
                note=f'Moral 的 `{path}`，同名 CSV 第 {rn} 行，列号从 1 计。'
                if scope:note+=' '+scope
                if allblank:note+=' 表内字段的 CSV 单位行为空。'
                if pub:note+=' '+pub
                out+=[note,'',*table(['NCU 设备字段','报告值','CSV 列'],[[c[0],c[1].removesuffix(' CSV 单位行为空') if allblank else c[1],col] for c,col in part]),'']
                stats['moral_csv_fields']+=len(part)
            return out
    header,data,scope_note=table_scope(p,header,data)
    if scope_note:
        return scope_note+reduce_generic(header,data)
    if header[0]=='测量主题' and header[-1]=='取得方法与原定位':
        bucket=defaultdict(list);other=[]
        for c in data:
            k=AID.sub('',c[0]);m=re.fullmatch(r'`get d:([^ `]+)`',c[2])
            if m and m[1]==k:bucket[c[1]].append(c)
            else:other.append(c)
        if bucket:
            group=[]
            for reason,matching in bucket.items():
                first=matching[0]
                aid=AID.findall(first[0])[0]
                for c in matching[1:]:
                    for a in AID.findall(c[0]):alias(old_location[p],a,sourcejoin(old_location[p],aid),'identical_negative_control')
                group.append([AID.search(first[0])[0]+reason.replace('。；','；'), '、'.join(c[2] for c in matching)])
            return table(['失败原因、输入与证据边界','ATH 负对照原键'],group)+(['',*table(header,other)] if other else [])
    if header[0]=='谓词、操作和守卫':
        v=service_table(data)
        if v:return v
    if header[0]=='固定形状及操作' and header[-1]=='来源与解释':
        groups=defaultdict(list)
        for c in data:groups[c[-1]].append(c[:-1])
        out=[]
        for note,subset in groups.items():
            note=note.replace('published model coordinate; attribution by field only','发布模型值，来源登记到字段').replace(' ·  · ',' · ').replace('&#124;','、')
            out.extend([note+'。','',*table(header[:-1],subset),''])
        stats['model_coordinates']+=len(data)
        return out
    if header[0]=='参数、探针或派生请求':
        compact=[]
        merged_count=0
        for c in data:
            uid=one_uid(c[-1]);name=AID.sub('',c[0])
            field=unquote(uid.partition('/')[2]) if uid else ''
            if field and (name.endswith(field) or field==name.removesuffix(' /value') or field.endswith('/'+name)):
                ids=''.join(m[0] for m in AID.finditer(c[0]))
                compact.append([ids+c[-1],*c[1:-1]]);merged_count+=1
            else:compact.append([c[0]+' · '+c[-1],*c[1:-1]])
        if merged_count:
            stats['direct_quantity_keys']+=merged_count
            return reduce_generic(['ATH 字段与授权查询',*header[1:-1]],compact)
    if header[0]=='适用操作或分支' and len(data)>=5:
        groups=defaultdict(list);ungrouped=[]
        for c in data:
            ax=re.fullmatch(r'(.*?)([a-zA-Z_][a-zA-Z0-9_]*)=(-?[0-9]+(?:[.][0-9]+)?)',c[1])
            mv=re.fullmatch(r'([a-zA-Z_][a-zA-Z0-9_]*) = (-?[0-9.]+(?:[eE][+-]?[0-9]+)?)(?: (.+))?',c[2])
            if ax and mv:
                key=(AID.sub('',c[0]),ax[1],ax[2],mv[1],mv[3] or '',c[3])
                groups[key].append((c,ax[3],mv[2]))
            else:ungrouped.append(c)
        out=[];matrix=[]
        for (op,guard,axis,metric,unit,ev),hits in groups.items():
            if len(hits)<2:ungrouped.extend(c for c,x,v in hits);continue
            # Overlapping selectors stay separate if the same axis coordinate
            # has two distinct values.
            if len({x for _,x,_ in hits})<len(hits):ungrouped.extend(c for c,x,v in hits);continue
            pairs='，'.join(''.join(m[0] for m in AID.finditer(c[0]))+x+'→'+value for c,x,value in sorted(hits,key=lambda z:float(z[1])))
            matrix.append([op,guard.strip(' ·，；') or '—',axis+' → '+metric+(' ('+unit+')' if unit else ''),pairs,ev])
            stats['guarded_coordinate_rows']+=len(hits)
        if matrix:
            if ungrouped:out+=reduce_generic(header,ungrouped)+['']
            return out+reduce_generic(['适用操作或分支','共同守卫','输入 → 模型量','坐标 → 值','字段来源'],matrix)
    if header[0]=='原操作、窗口与状态' and len(data)>2:
        # Keep fields with differing values in their original rows, hoist
        # common experimental setup and remove verbatim operation repeats.
        # Where a probe already gives the operation and resource before the
        # first divider, their identical argument aliases add no condition.
        for c in data:
            label=AID.sub('',c[0])
            parts=label.split('<br>',1)
            operation=parts[0].split(' · ')[0]
            resource=parts[1].split('；')[0] if len(parts)>1 else ''
            c[1]='；'.join(k for k in c[1].split('；') if k not in ('被测操作='+operation,'所探资源='+resource))
        methods=[AID.sub('',c[0]).partition('<br>')[2].split('；') for c in data]
        cm=[t for t in methods[0] if t and all(t in row for row in methods)]
        for c in data:
            op,br,tags=c[0].partition('<br>')
            if br:
                tail='；'.join(x for x in tags.split('；') if x not in cm)
                c[0]=op+(br+tail if tail else '')
        shared=set.intersection(*(set(c[1].split('；')) for c in data))
        firsts=[AID.sub('',c[0]) for c in data]
        same=len(set(firsts))==1
        ss=list(cm)
        if same:ss.append(firsts[0].replace('<br>','，'))
        for k in data[0][1].split('；'):
            if k in shared and k and k!='—':ss.append(k)
        for c in data:
            c[1]='；'.join(v for v in c[1].split('；') if v not in shared) or '—'
            if same:c[0]=''.join(x[0] for x in AID.finditer(c[0]))+c[1];c.pop(1)
        if same:
            h=['操作数、并发及工作集',*header[2:]]
            rows2=[['',c[0],*c[1:]] for c in data]
            v=mk_probe(header,rows2)
            if v:
                v=[line(fields(s)[1:]) if s.startswith('|') else s for s in v]
            else:v=table(h,data)
        else:v=mk_probe(header,data) or table(header,data)
        return (['固定条件：'+'；'.join(ss)+'。',''] if ss else [])+v
    v=mk_probe(header,data)
    if v:return v
    if header[0]=='参数或技术问题' and len(header)==4 and len(data)>4 and all(AID.sub('',c[0])=='SharedMemPerCC' for c in data):
        captures=[re.fullmatch(r'CC ([0-9]+)（库或项目条件）；(.+)',c[2]) for c in data]
        if all(captures) and len({m[2] for m in captures})==1:
            return ['CUTLASS `SharedMemPerCC` 的 CC 选型表。'+captures[0][2],'',*table(['CC','库中可用量','固定代码'],[[''.join(m[0] for m in AID.finditer(c[0]))+v[1],c[1],c[3]] for c,v in zip(data,captures)])]
    if header[0]=='适用操作或分支' or header[0]=='确切原字段':
        return reduce_generic(header,data)
    if header[0]=='板型或原架构':
        if len({AID.sub('',c[0]) for c in data})==1 and len(data)>1:
            card=AID.sub('',data[0][0])
            return ['**'+card+'**','',*table(['参数',*header[2:]], [[''.join(m[0] for m in AID.finditer(c[0]))+c[1],*c[2:]] for c in data])]
    return reduce_generic(header,data)
def routes(p,ls):
    if p not in (MB+'instructions.md',MB+'memory.md',MB+'warp-collectives.md'):return ls
    # Only rewrite paragraphs that consist exclusively of a heading and
    # already-published destinations. Never swallow a substantive section.
    starts=[i for i,s in enumerate(ls) if AID.fullmatch(s)]
    out=ls[:starts[0]];pending=[]
    def flush():
        if not pending:return
        links=defaultdict(list)
        for aid,h,url in pending:links[url].append((aid,h))
        body=[]
        for url,names in links.items():
            body.append(['、'.join(a+h for a,h in names),url])
        out.extend(['',*table(['指令、访存或模型分支','对应工况与字段'],body),''])
        stats['compact_routes']+=len(pending);pending.clear()
    for a,b in zip(starts,starts[1:]+[len(ls)]):
        block=ls[a:b];parts=[s for s in block[1:] if s.strip() and not s.startswith('按 `')];title=next((s[4:] for s in parts if s.startswith('### ')),None)
        if title and len(parts)==2 and parts[0].startswith('### ') and LINK.search(parts[-1]) and not LINK.sub('',parts[-1]).strip(' ·') and '[正文]' not in title:
            title=title.removeprefix('如何读 ')
            pending.append((ls[a],title,parts[-1]))
        else:
            flush();out+=block
    flush();return out
def optimize(p,ls,removed,supplement):
    joins,rm=hw_pairs(p,ls) if p.startswith('hardware/') or p.startswith(MB) and old_location[p]==B300 else ({},set())
    ls=routes(p,ls)
    out=[];i=0
    while i<len(ls):
        if ls[i].startswith('|') and i+1<len(ls) and re.match(r'^\|\s*[-:]',ls[i+1]):
            j=i+2
            while j<len(ls) and ls[j].startswith('|'):j+=1
            v=optimize_table(p,ls[i:j],removed,supplement,joins,rm)
            out.extend(v);i=j;continue
        out.append(ls[i]);i+=1
    # Remove empty prefatory headings left after a complete alias group is joined.
    s='\n'.join(tidy_legacy(x) for x in out)
    s=re.sub(r'<details>\s*<summary>[^<]*</summary>\s*</details>','',s)
    # R16 group counts describe pre-merge layout, not hardware conditions.
    s=re.sub(r'(<summary>[^<]+)（\d+ 组）(</summary>)',r'\1\2',s)
    s=s.replace('<summary>参数选择</summary>','<summary>条件、模型字段与读数</summary>')
    s=re.sub(r'(?m)^\*\*(?:Aaron Jarmusch 等论文的固定行|历史字段|ATH 实例与模型)\*\*\s*(?=\*\*|<a id=|</details>|\Z)','',s)
    s=re.sub(r'(?m)^<!-- end [\w-]+ -->\s*','',s)
    s=re.sub(r'\n{3,}','\n\n',s)
    return s.strip()+'\n'

card_links={
'identity':('实例名、驱动 SKU 与可识别字段','details-identity'),
'toolchain':('采集器版本与汇编目标','details-toolchain'),
'execution-limits':('寄存器分配与启动准入','details-execution-limits'),
'synchronization':('cluster 的同步与参与者','details-synchronization'),
'tensor-core':('矩阵吞吐的实测与模型','details-tensor-core'),
'numeric-behavior':('输入宽度、scale 与转换','details-numeric-behavior'),
'memory':('容量、通道与实测带宽','details-memory'),
'on-chip-memory':('L2、SMEM 和 TMEM 的工况','details-on-chip-memory'),
'roofline':('计算访存比分母','details-roofline'),
'interconnect':('设备端点与方向','details-interconnect'),
'power-thermal':('时钟与板功耗的采样窗','clock-power'),
'eight-gpu':('HGX 与 DGX 的额定口径','details-eight-gpu'),
}
def add_card_links(p,s):
    # Add the precise variant at the end of its own section, after the answer.
    for key,(label,a) in card_links.items():
        m=re.search(r'<a id="'+key+r'"></a>\n(.*?)(?=\n<a id=|\n\[mig\]:|\Z)',s,re.S)
        if not m:continue
        i=m.end();s=s[:i].rstrip()+'\n\n['+label+'](#'+a+')\n'+s[i:]
    return s

openers={
'hardware/nvidia/H100-PCIe_hardware_datasheet.md':'Aaron Jarmusch 等的 GH100 PCIe 实例表列每 SM 128 个 FP32、64 个 FP64 执行单元。读带宽或功耗对照时选同文 GH100 一列。下表引自 arXiv 2507.10789v2，CC BY 4.0。[FP32](#v-a1c0db81178d) · [FP64](#v-2032f52bd1b7)',
'hardware/nvidia/RTX-5080_hardware_datasheet.md':'Aaron Jarmusch 等将 RTX GeForce 5080 标为 GB203。论文将 FP32 与 INT32 记作统一单元，另列每 SM 两个 FP64 执行单元。下表引自 arXiv 2507.10789v2，CC BY 4.0。[FP32/INT32](#v-0b16d3c38c28) · [FP64](#v-68c8f8b26dc2)',
'hardware/nvidia/H100-SXM_hardware_datasheet.md':'旧 SXM 规格将 FP32 CUDA Core 列作 67.0 TFLOPS，将 TF32 matrix 列作 494.7 TFLOPS dense、989.4 TFLOPS sparse。计算利用率时先核执行单元与稀疏列。[FP32 CUDA](#v-156a5b60574c) · [TF32 Tensor](#v-8174845f98e5)',
'hardware/amd/MI300X_hardware_datasheet.md':'gfx942 的 FP64 vector、matrix 峰值分别为 81.7、163.4 TFLOPS。同一工作量改用 matrix 指令后，roofline 的计算分母也随之改变。[FP64 Vector](#v-231e4dbb6fef) · [FP64 Matrix](#v-dd718fa7ea65)',
'hardware/nvidia/B200_hardware_datasheet.md':'读旧 B200 峰值表时留意原列的单位。FP8 Tensor dense / 2:4 两列为 4,500 / 9,000 TFLOPS；同表 FP4 两列写作 9,000 / 18,000 TOPS。架构对照页另以 PFLOPS 记 FP4，引用时保留各自来源。[FP8](#v-e60a88a1c464) · [FP4 原列](#v-bfb13079c494) · [架构对照](#v-f50ad2d544b2)',
MB+'probe-async-occupancy.md':'同段 SMEM 的读取探针遇到四连发 `tcgen05.cp` 时，148 CTA 下的探针基线与峰值为 57.0 / 278.99 cyc，发射窗为 195 cyc；同一工况的完成窗为 459 cyc。前两项衡量被探资源受阻，后两项分别界定发起与完成。[工况与发射](#v-35f02e23d1f9) · [完成](#v-bc8497042833)',
MB+'probe-compute-units-ext-ffma.md':'64 线程、两个活动 warp、每 warp 64 个独立累加器时，FFMA 得 50.524 op/cyc/SM；回边的 68 条静态指令中有 64 条目标指令。单 warp、8 个累加器、四路分歧只得 1.008 useful lane-op/cyc/SM。比较谓词策略时需同时核活跃 lane 和工作量。[独立累加器](#v-cdf789ae8df5) · [回边](#v-59d5c8fd1adb) · [分歧](#v-349d54d886e4)',
}
def same_scope_rows(p,header,data):
    # Only group rows inside one table; the surrounding SKU, evidence layer
    # and measurement method therefore remain common. Distinct row labels and
    # tuple values are never approximated.
    if header[-1] not in ('证据','来源','适用范围与固定来源','原件','可复核的证据','回源','取得方法与原定位','固定章节','适用代码与修订','对应的公开查询入口'):return data
    buckets={};out=[]
    for c in data:
        ids=AID.findall(c[0]);sig=tuple(AID.sub('',v) for v in c[:-1])
        if not ids or not (LINK.search(c[-1]) or GET.search(c[-1])):
            out.append(c);continue
        if sig not in buckets:
            buckets[sig]=c;out.append(c);continue
        parent=buckets[sig];parent_ids=AID.findall(parent[0])
        for aid in ids:alias(old_location[p],aid,sourcejoin(old_location[p],parent_ids[-1]),'identical_condition_and_value')
        if c[-1] not in parent[-1].split(' · '):parent[-1]+=' · '+c[-1]
    return out

def table_scope(p,header,data):
    # Capture-instance fields can be verified in one fixed report, single row,
    # different CSV columns. Quote the common report once and the column per field.
    if header[0]=='参数或技术问题' and len(data)>2:
        ev=[re.fullmatch(r'`(.+?)；同名作者 CSV row (\d+) col (\d+)`',c[-1]) for c in data]
        if all(ev) and len({(m[1],m[2]) for m in ev})==1:
            suffix=' CSV 单位行为空'
            missing=all(c[1].endswith(suffix) for c in data)
            note='Moral 的 `'+ev[0][1]+'`，同名作者 CSV 第 '+ev[0][2]+' 行，列号从 1 计。'+('下列字段的 CSV 单位行为空。' if missing else '')
            for c,m in zip(data,ev):
                c[-1]=m[3]
                if missing:c[1]=c[1].removesuffix(suffix)
            return [*header[:-1],'CSV 列'],data,[note,'']
    if header[0]=='板型或原架构' and len(data)>2:
        # The same source table has a verbose publication+subsection caption
        # on every line, followed by the independently clickable cell locator.
        caps=[c[-1].split(' · [',1)[0] if ' · [' in c[-1] else '' for c in data]
        if min(map(len,caps))>0 and len(set(caps))==1:
            for c in data:c[-1]=c[-1][len(caps[0])+3:]
            one=len({AID.sub('',c[0]) for c in data})==1
            if one:
                cc=AID.sub('',data[0][0]);data=[[''.join(m[0] for m in AID.finditer(c[0]))+c[1],*c[2:]] for c in data]
                return ['参数','值与原单位','出处'],data,['**'+cc+'** · '+caps[0],'']
            return [*header[:-1],'出处'],data,[caps[0],'']
    if header[0]=='参数或技术问题' and len(header)==4 and len(data)>2:
        # Repeated per-repository target guards move above the table only if
        # the entire CPU / GPU / software scope is byte-identical across rows.
        if all(c[2]==data[0][2] for c in data):
            return [header[0],header[1],header[3]],[[c[0],c[1],c[3]] for c in data],[data[0][2],'']
        scopes=[c[2].partition('; dtype=') for c in data]
        if all(s[1] for s in scopes) and len({s[0] for s in scopes})==1:
            return header,[[c[0],c[1],s[1][2:]+s[2],c[3]] for s,c in zip(scopes,data)],[scopes[0][0],'']
    return header,data,[]

def correct_papers(section):
    from bs4 import BeautifulSoup
    root=Path.home()/'gpu_wiki_collect_20261203/h1/arxiv';trees={};audit=[]
    for v in ('2507.10789v2','2512.02189v3'):
        f=root/v/(v+'.html');trees[v]=(BeautifulSoup(f.read_bytes(),'html.parser'),digest(f.read_bytes()))
    for p,ls in section.items():
        corrected=[];dups={};cite=None
        for i,s in enumerate(ls):
            if (m:=re.search(r'arxiv.org/html/(2507\.10789v2)#(S\d+\.T\d+)\)',s)):cite=m[2]
            if not s.startswith('| <a '):continue
            if (m:=re.search(r'\btr (\d+) td (\d+)',s)) and cite:
                dups[cite,int(m[1]),int(m[2])]=(i,s)
            if not (' =  |' in s or ' = ；' in s):continue
            c=fields(s);tableid,version,*_=AID.sub('',c[0]).split(' · ')
            if version not in trees:continue
            rn=int(re.search(r'tr=(\d+)',c[-1])[1]);bs,sha=trees[version]
            tbl=bs.find(id=tableid);trs=tbl.find_all('tr');hdr=[t.get_text(' ',strip=True) for t in trs[0].find_all(['th','td'],recursive=False)]
            src=trs[rn-1];td=src.find_all(['th','td'],recursive=False)
            if tableid=='S7.T10':
                col=hdr.index('B200');scope='B200；H200 列为 —；'+td[1].get_text(' ',strip=True)
            else:
                silicon='GH100' if 'H100-PCIe' in p else 'GB203'
                col=next(j for j,h in enumerate(hdr) if silicon in h);scope=silicon
            val=td[col].get_text(' ',strip=True);key=td[0].get_text(' ',strip=True)
            if tableid=='S3.T2' and 'L2 Cache' in key:scope+='；作者表头作 MB/SM，数字的归一分母未另证'
            if tableid=='S3.T2' and silicon=='GB203' and 'Shared Memory' in key:scope+='；该格仅写 unified，容量未列'
            aid=AID.findall(c[0])[0];url='https://arxiv.org/html/'+version+'#'+td[col]['id']
            corrected.append((i,aid,tableid,rn,col+1,key,val,scope,url,sha))
        drops=set()
        for i,aid,t,rn,cn,key,val,scope,url,sha in corrected:
            ptr='['+t+'，行 '+str(rn)+' 列 '+str(cn)+']('+url+')'
            if (t,rn,cn) in dups:
                j,s=dups[t,rn,cn];aa=AID.findall(s)[0]
                alias(p,aid,sourcejoin(p,aa),'paper_same_physical_cell')
                # Keep the old matched row's explicitly written unit when the
                # table expresses it only in the heading.
                c=fields(s);assert val in c[1] or c[1] in val,(p,c,val)
                c[0]=AID.search(c[0])[0]+key;c[-1]=ptr
                if len(c)==4:c[2]=scope
                elif scope not in (val,'GB203','GH100'):c[1]+='（'+scope+'）'
                ls[j]=line(c);drops.add(i);target=aa
            else:
                c=fields(ls[i]);c[1]=key+' = '+val;c[2]=scope;c[-1]=ptr;ls[i]=line(c);target=aid
            audit.append([p+'#'+aid,p+'#'+target,t,rn,cn,key,val,scope,url,sha])
        section[p]=[s for i,s in enumerate(ls) if i not in drops]
    assert len(audit)==27
    write('r17_a_original_paper_cells.tsv','old_row actual_row table tr td parameter cell scope original_cell original_html_sha256',audit)


leaf_guides={
 MB+'device-query.md':'用共享内存时，Moral 单个 block 默认 49,152 B，opt-in 可达 232,448 B，每个 SM 为 233,472 B。寄存器准入还要看按 warp 分配的取整；138 reg32/thread 的 416 线程案例给出静态记账与准入检查的差别。[实例预算](#reading-reg-smem) · [138 个寄存器的反例](#v-90cbd07dd912) · [数组与纹理字段](#array-limits)',
 MB+'instance-memory-and-links.md':'同一实例的 H2D 与 D2H 分别为 55.8、57.4 GB/s，其中 H2D 行注明 64GB。固定页内存拷贝的 64B、1KB 小载荷另有 10.33 µs 开销。[H2D](#instance-copy-engine-h2d-bandwidth-gbps) · [D2H](#v-264a652e32f2) · [页锁定小载荷](#v-0d527de2a669)',
 MB+'tensor-and-sm-models.md':'双 SM 的一项协作 GEMM 记录 1.18× 加速，另列 L2 read 比 0.78。相同标签下的平方形流量折算系数为 1.33，原字段标为推导。改 tile 或地址映射时要核实际分享的 A/B 数据。[实机加速](#ath-8fe982e269ed) · [L2 读量比](#ath-7d6f355a82a5) · [形状与流量换算](#v-242cafcfd00e)',
 MB+'clock-and-scaling.md':'GPU2 的 steady_thermal 探针在纯 MMA、10 s 窗下的一次记录为 1.904 GHz、596 W、45 °C，同一行的 SMI SM 时钟为 2,032 MHz。固定 SM 数、热身和采样窗后再比较两种时钟。[该次读数](#v-b4112218f90e) · [活跃 SM 与持续工作](#effective-clock)',
}
def process(writedir):
    old=baseline();section={p:s.splitlines() for p,s in old.items()}
    section.update(split_card(old))
    for p in section:old_location[p]=p if p in old else B300
    correct_papers(section)
    removed,supplement=build_aliases(old,section)
    final={p:optimize(p,ls,removed,supplement) for p,ls in section.items()}
    final[B300]=add_card_links(B300,final[B300])
    # The historical eight-way derivation is another denominator in section
    # three. Keep its old anchor in the card and all nine top-level headings.
    marker='<a id="historic-limits-hardware-specs-b300"></a>'
    front,mark,historical=final[B300].partition(marker);assert mark
    pos=front.index('<a id="memory"></a>')
    final[B300]=front[:pos].rstrip()+'\n\n'+marker+'\n'+historical.strip().replace('## B300 dense','### B300 dense',1)+'\n\n'+front[pos:]
    for p,s in list(final.items()):
        new=refix(s,old_location[p],p)
        if p not in old:
            h,desc,_=groups[pp.basename(p)[:-3]]
            pprefix='# B300 · '+h+'\n\n'
            new=pprefix+desc+' [B300 九项规格]('+href(p,B300)+') · [Wiki 入口](../../../README.md)\n\n'+new[len(pprefix):].split('\n\n',1)[1]
        if p in leaf_guides:
            guide=LINK.sub(lambda m:'['+m[1]+']('+href(p,follow(sourcejoin(B300,m[2][1:])))+')' if m[2].startswith('#') else m[0],leaf_guides[p])
            h,sep,tail=new.partition('\n\n');desc,sep,body=tail.partition('\n\n')
            new=h+'\n\n'+desc+'\n\n'+guide+'\n\n'+body
        if p==MB+'instructions.md':
            anchor='<a id="units-ffma"></a>'
            extra='独立 FFMA 的线程数、活动 warp 和回边指令数可在同一工况核对。若关注一条 SASS 的后继何时能读结果，CycleScope 的三列分别给发射、结果可用和完成的模型周期。[FFMA 的独立累加器](probe-compute-units-ext-ffma.md#v-cdf789ae8df5) · [谓词与模型字段](model-instruction-service.md#v-3e3b18927ae5) · [LDTM / STTM 的 x2 守卫](model-instruction-service.md#v-60ac3002ae9f)'
            new=new.replace(anchor,extra+'\n\n'+anchor,1)
        if p==MB+'memory.md':
            marker='<a id="ldgsts-tma"></a>'
            extra='测异步指令占用哪种资源时，要在同一 grid 比较目标操作和中性对照。四连发 TCGEN05 拷贝的同段 SMEM 探针给出发射窗、探针峰值和完成窗。[148 CTA 的测量行](probe-async-occupancy.md#v-35f02e23d1f9) · [同次完成窗](probe-async-occupancy.md#v-bc8497042833)'
            assert marker in new
            new=new.replace(marker,extra+'\n\n'+marker,1)
        if p in openers:
            title,sep,tail=new.partition('\n\n');intro,sep2,rest=tail.partition('\n\n')
            if p.startswith('hardware/'):intro=openers[p]+' [Wiki 入口](../../README.md)'
            else:intro+='\n\n'+openers[p]
            new=title+sep+intro+sep2+rest
        final[p]=new
    ids={}
    for p,s in final.items():
        ii=AID.findall(s);assert len(ii)==len(set(ii)),(p,'duplicate')
        ids[p]=set(ii)
    outmap=[]
    for p,s in old.items():
        for i,l in enumerate(s.splitlines(),1):
            for a in AID.findall(l):
                source=sourcejoin(p,a);target=follow(source);tp,_,ta=target.partition('#')
                assert tp in ids and ta in ids[tp],(p,a,target)
                outmap.append([source,target,i,digest(l.encode())])
    for p,t in sorted(final.items()):
        d=writedir/p;d.parent.mkdir(exist_ok=True,parents=True);d.write_text(t)
    write('r17_a_anchor_map.tsv.gz','r16 r17 r16_line line_sha256',sorted(outmap))
    write('r17_a_edit_counts.tsv','change count',sorted(stats.items()))
    return final
if __name__=='__main__':
    import sys
    process(Path(sys.argv[1]))
