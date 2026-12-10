"""Rejoin native parent locks and prior fixed semantics, read representative bodies, and test term survival against portable E text."""
import collections as co
import csv
import gzip
import hashlib
import re
import subprocess
from pathlib import Path

D = Path(__file__).resolve().parent
W = D.parent.parent / 'gpu_wiki'
OLD = D.parent / 'gpu_wiki_supervisor_20261203'
PORT = D.parent / 'gpu_wiki_portable_entries_20261204'
def rows(f):
    with (gzip.open(f, 'rt') if f.suffix == '.gz' else f.open()) as stream:
        yield from csv.DictReader(stream, delimiter='\t')
def output(f, fields, data):
    with (D / ('gap06_a_' + f + '.tsv')).open('w') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(fields)
        writer.writerows(data)
def git(repo, *args):
    return subprocess.check_output(['git','--no-optional-locks','-C',str(repo),*args])
def top(path):
    return path.split('/')[0] if '/' in path else '.'
def summary(c):
    return ' | '.join(f'{v} × {k}' for k,v in c.most_common())
def snippet(s):
    return ' '.join(s.split())[:205]
mounts = {r['mount']:r for r in rows(D/'gap01_a_mounts.tsv')}
base = list(rows(D/'gap03_a_shards.tsv'))
invent = {}
locations = {}
for m,v in mounts.items():
    pin=v['pin']
    repo=Path(v['read_from']).expanduser()
    if v['parent']:
        parent=mounts[v['parent']]
        rel=m if v['parent']=='.' else m[len(v['parent'])+1:]
        assert git(Path(parent['read_from']).expanduser(),'rev-parse',parent['pin']+':'+rel).decode().strip()==pin
    if pin not in invent:
        store=co.defaultdict(list)
        for raw in git(repo,'ls-tree','-rzl',pin).split(b'\0'):
            if not raw:continue
            info,p=raw.split(b'\t',1); mode,kind,oid,sz=info.split()
            if kind==b'blob':
                p=p.decode();store[top(p)].append((p,oid.decode(),int(sz)))
        invent[pin]=store
        locations[pin]=repo
oldscreen={}
for x in rows(OLD/'r03_a_files.tsv.gz'):
    if x['kind']=='blob':oldscreen.setdefault(x['oid'],x['disposition'])
oldpositions=co.defaultdict(co.Counter)
for x in rows(OLD/'r16_b2_H1_combined.tsv.gz'):
    oldpositions[x['blob']][x['status']]+=1
translations={}
for f in ['opt06_a_mapping.tsv.gz','opt06_b_mapping.tsv.gz','opt06_a_mapping_delta.tsv']:
    for x in rows(PORT/f):
        if x['new_path'] and x['new_fragment']:
            translations[x['old_path']+'#'+x['old_fragment']]=(x['new_path'],x['new_fragment'],x.get('decision',x.get('action','')))
wtexts={str(p.relative_to(W)):p.read_text() for p in W.rglob('E*.md')}
sections={}
attachments={}
for p,txt in wtexts.items():
    bounds=list(re.finditer(r'<a id="([^"]+)"></a>',txt))
    for i,a in enumerate(bounds):
        sections[(p,a[1])]=txt[a.end():bounds[i+1].start() if i+1<len(bounds) else None]
    attachments[p]=[]
    for name in re.findall(r'\]\(([^)#]*\.tsv)\)',txt):
        f=(W/p).parent/name
        if f.is_file():attachments[p].append(f.read_text())
oldland=co.defaultdict(list)
oldlandcount=co.Counter()
for x in rows(OLD/'r17_b_source_to_answer.tsv.gz'):
    if x['axis']!='H1':continue
    coords=x['frozen_source'].split(' | ')
    dest=translations.get(x['R17_primary'])
    if not dest or len(coords)<6 or (dest[0],dest[1]) not in sections:continue
    oid=coords[3];n=coords[4]
    if re.fullmatch(r'\d+',n):
        oldlandcount[oid]+=1
        if len(oldland[oid])<20:
            oldland[oid].append((int(n),dest, x['source_key']))
tokens=re.compile(r'[A-Za-z_][A-Za-z_0-9]{5,}|\b\d+(?:\.\d+){1,2}\b')
stop={'static','public','static_cast','return','template','import','defined','assert','github','result','output','Tensor','torch','constexpr','typename','assertion','inline','float','cutlass','CUTLASS','device','include','namespace','dtype','source','layout','Layout','tensor','stride','number','double','kernel','Tensor','values','buffer','False','True','runtime','size_t','true','input','python','tests','example','using','const','extern','block','vector','stream','target','static_assert','CUTE_HOST_DEVICE','CUTLASS_DEVICE','std','params','Params','arguments','Arguments','Element','global','status','nullptr','operator','ElementA','ElementB','ElementC','ElementD','__device__','_Tensor','error','_assert','supports','register','supports','gpu','threadIdx','current','thread','source','TiledMma'}
technical=re.compile(r'\b(?:assert|return|requires|requires_grad|cuda\w+|cu[A-Z]\w+|check\w*|if)\b|\b\d+(?:\.\d+)?\s*(?:TFLOP|GB/s|MHz|GiB|ms|us|bytes?)\b',re.I)
skip=re.compile(r'^\s*(?://|/\*|\*|#\s*(?:!|include|define|pragma)|copyright|licensed|redistribut|[{};<>]|and/or|Apache-|http)',re.I)
def choose_ranks(obj):
    p,oid,sz=obj;n=p.rsplit('/',1)[-1].lower();ext=Path(n).suffix
    score=(55 if oldland.get(oid) else 0)+(40 if re.search(r'(benchmark|performance|results?|readme|whitepaper|tuning|profiler|bandwidth|latency|sm103|sm_103)',n) else 0)
    score+=15 if ext in ('.md','.rst','.cu','.h','.hpp','.cuh','.cpp','.py','.csv','.tsv','.json') else 0
    score-=40 if re.search(r'(license|copying|changelog|contributing|.lock|\.min\.)',n) else 0
    score-=30 if ext in ('.png','.jpg','.pdf','.gif','.svg','.ico','.so') else 0
    return -score,len(p),p
def theme(m,t,p):
    if t.startswith('.') and t!='.' or t in ('ci','cmake','docker','maint','config','licenses','.dev','makefiles','pkg','groovy','static'):
        return '构建、CI、打包或站点资产是否含独立 GPU 观测或接口条件？'
    if re.search(r'(fmt|spdlog|libbacktrace|dlpack|tvm-ffi)(/|$)',m):
        return '此依赖提供宿主格式/绑定协议，还是有可证的设备 ABI 或实测？'
    if re.search(r'(aiter|composable_kernel|FlyDSL|actlize|for-sail|sailify)',m):
        return '异平台实现有具名设备、工况和原始量，还是仅有移植/生成/运算定义？'
    if re.search(r'(img|media|assets|slides|references|artifacts|sources|data)',t):
        return '图或数据有设备、数轴与基线，还是示意、嵌入或采集元数据？'
    if re.search(r'(test|example|include|csrc|kernels|cpp|python|cuda|tool|bench|src)',t):
        return '实现或测试实际限制哪个输入、输出或计时窗？原 E 是否保留了其可辨操作数？'
    return '文档、原生配置或章内例子能否增加具名设备、测窗、五栈程序条件？'
def family(path):
    ext=Path(path).suffix.lower()
    if ext in ('.png','.jpg','.jpeg','.gif','.svg','.pdf','.ipynb','.ncu-rep','.zip','.tgz','.tar'):return '图/文档容器'
    if ext in ('.cu','.cuh','.h','.hpp','.cpp','.c','.cc','.py','.hip','.s','.ll','.mlir','.ptx'):return '实现/测试'
    if ext in ('.md','.rst','.txt','.log','.json','.csv','.tsv','.html','.dox','.xml'):return '正文/表/记录'
    return '配置/构建/其他'
samples={}
objects={}
def read_sample(pin,obj):
    p,oid,sz=obj
    if (oid,p) in samples:return samples[oid,p]
    if sz>24*1024*1024:
        return (p,oid,sz,'对象过大，仅核大小和既有本体分片','','','','','')
    b=git(locations[pin],'cat-file','blob',oid)
    assert len(b)==sz and hashlib.sha1(b'blob '+str(sz).encode()+b'\0'+b).hexdigest()==oid
    dest='';term='';key=''
    if b'\0' in b[:8192]:
        how='容器字节已核；尺寸不代替图读'
        n='';s='magic '+b[:12].hex()
    else:
        lines=b.decode('utf8','replace').splitlines()
        best=(-1,None)
        for n0,target,k in oldland.get(oid,[]):
            if not 1<=n0<=len(lines): continue
            ts=set(tokens.findall(lines[n0-1]))-stop
            for typ,txt in [('段',sections[target[:2]]),*[(str(i+1)+'号同页表',s) for i,s in enumerate(attachments[target[0]])]]:
                hits=sorted([a for a in ts if a in txt],key=len,reverse=True)
                score=sum(min(len(a),35) for a in hits[:3])
                if score>best[0]:best=score,(n0,target,k,typ,hits)
        if best[0]>=8:
            n,target,key,where,hits=best[1];s=snippet(lines[n-1]);term=' / '.join(hits[:3]);dest='#'.join(target[:2]);how='旧义项已重连；'+where+'中复现操作数'
        else:
            good=[(1+int(bool(technical.search(l)))*2+int(bool(re.search(r'[0-9].*?(GB/s|TFLOP|MHz|bytes|ms|cycles)|(?:static_assert|cuda[A-Z]|tl.dot|do_bench|cvt\.)',l)))*4,i,l) for i,l in enumerate(lines,1) if len(l.strip())>9 and not skip.match(l) and not re.search(r'Copyright|[A-Za-z0-9+/=]{100}',l)]
            if good:_,n,s=max(good,key=lambda v:v[0]);s=snippet(s)
            else:n=1 if lines else '';s=snippet(lines[0]) if lines else '(empty)'
            how='原件抽读；技术内容以本轮事实/旧排除说明为限'
            if best[1]:
                _,target,key,_,_=best[1];dest='#'.join(target[:2]);how+='；旧锚只作线索'
    res=(p,oid,sz,how,n,s,dest,term,key)
    samples[oid,p]=res
    return res
raw=[];ledger=[];memo={}
for x in base:
    m,pin,t=x['mount'],x['pin'],x['native_top'];obs=invent[pin][t]
    assert len(obs)==int(x['physical_blob_positions'])
    kinds=co.Counter(family(p) for p,_,_ in obs);bcounts=co.Counter()
    for p,o,_ in obs:bcounts[oldscreen.get(o,'此前卡测总表未覆盖此内容')]+=1
    nativekey=tuple((p,o) for p,o,_ in obs)
    reused=memo.get(nativekey)
    if reused: picked,stats,origin=reused
    else:
        ranked=sorted(obs,key=choose_ranks)
        selected=ranked[:2];seen={a[0] for a in selected}
        for fam in kinds:
            c=next((z for z in ranked if family(z[0])==fam),None)
            if c and c[0] not in seen:selected.append(c);seen.add(c[0])
        # Read a second independent body from the middle of long generated/test lists.
        if len(ranked)>5 and ranked[len(ranked)//2][0] not in seen:selected.append(ranked[len(ranked)//2])
        picked=[read_sample(pin,obj) for obj in selected]
        stats=co.Counter()
        for oid in {o for _,o,_ in obs}:stats.update(oldpositions.get(oid,{}))
        origin=m+'::'+t
        memo[nativekey]=(picked,stats,origin)
    for z in picked:raw.append((m,pin,t,theme(m,t,z[0]),*z))
    terms=[s for s in picked if s[7]]
    dkey='同片同路径同blob复用' if reused else '原件义项与现E操作数对照' if terms else '原生范围+本体筛查'
    ledger.append([m,pin,t,len(obs),x['scope_decision'],dkey,origin,summary(kinds),summary(bcounts),summary(stats),len(picked),len(terms),' | '.join(dict.fromkeys(z[6] for z in picked if z[6])),' | '.join(z[0] for z in picked),x['work_orders']])
output('native_samples',['mount','pin','top','reader_test','source','blob','bytes','operation','line','original_body_short','E_anchor','token_in_E_or_table','R16_semantic_member'],raw)
output('shards',['mount','pin','native_top','physical_positions','R03_state','R06_screen','content_canonical','native_formats','previous_card_screen_counts','previous_program_fact_states_unique_blob','body_samples','samples_with_rejoined_terms','current_reader_destinations','inspected_native_bodies','prior_tickets'],ledger)
print('shards',len(ledger),'body positions',len(raw),'distinct body OIDs',len({z[5] for z in raw}),'screen classes',co.Counter(z[5] for z in ledger),'pins',len(invent),'original native selections',len(memo),flush=True)
