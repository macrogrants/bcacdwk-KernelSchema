"""Read a frozen copy and original source files; writes independent reader measurements beside this script."""
from pathlib import Path
import ast,collections,csv,hashlib,json,math,re,statistics,subprocess,sys,tempfile
from html.parser import HTMLParser
import mistune

D=Path(__file__).resolve().parent
W=Path(sys.argv[1]).resolve()
K=D.parents[1]
U=K.parent/'atrex-kernel-agent/reference-projects'
stats={}
def rows(p):
    return list(csv.DictReader(p.open(),delimiter='\t'))
def write(n,obj):
    (D/n).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def read_bytes(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def source_table(pattern):
    return rows(next(W.rglob(pattern)))
class Links(HTMLParser):
    def __init__(self):
        super().__init__();self.links=[];self.anchors=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a' and 'href'in a:self.links.append(a['href'])
        if 'id'in a:self.anchors.append(a['id'])
def corpus():
    exp=(D/'opt09_final_sha256.tsv').read_bytes()
    for name,w in [('copy',W),('published',K/'gpu_wiki'),('candidate',K.parent/'gpu_wiki_portable_work_20261204/gpu_wiki')]:
        m='path\tbytes\tsha256\n'+''.join(f'{x.relative_to(w)}\t{x.stat().st_size}\t{read_bytes(x)}\n' for x in sorted(w.rglob('*')) if x.is_file())
        assert m.encode()==exp,name
        stats[name+'_files']=m.count('\n')-1;stats[name+'_hash']=hashlib.sha256(m.encode()).hexdigest()
    html=mistune.create_markdown(escape=False,plugins=['table'])
    docs={}
    for p in W.rglob('*.md'):
        links=Links();links.feed(html(p.read_text()));docs[p]=links
    dirs=[W]+[x for x in W.rglob('*') if x.is_dir()]
    for d in dirs:
        read=d/'README.md';assert read.is_file()
        local={(read.parent/u.split('#',1)[0]).resolve() for u in docs[read].links if u and '://' not in u}
        all_children={x/'README.md' if x.is_dir() else x for x in d.iterdir() if x!=read}
        assert all_children <= local,(d,all_children-local)
    local=0;urls=collections.Counter(); anchors=sum(len(x.anchors) for x in docs.values())
    for p,v in docs.items():
        for url in v.links:
            if url.startswith('https://'):urls[url]+=1;continue
            rp,_,frag=url.partition('#');t=(p.parent/rp).resolve() if rp else p
            assert t.is_file() and t.is_relative_to(W),(p,url)
            if frag: assert frag in docs[t].anchors,(p,url)
            local+=1
    assert all(x.name[:6] in x.open().readline() for x in W.rglob('E*.md'))
    stats['navigation']={'dirs':len(dirs),'markdown':len(docs),'articles':len(list(W.rglob('E*.md'))),'local_hrefs':local,'anchors':anchors,'data_tsv':len(list(W.rglob('*.tsv'))),'external':urls}
def capture():
    ops=K/'kernel_wiki/aka-cuda-operators-20261030/operators'
    repo={x.parent.parent.parent.name:x for x in ops.rglob('performance/ncu/result.json')}
    seen=set(); cap=launch=0;pc=0; one=multi=0
    for item in source_table('E40002*.tsv'):
        op,c=item['operator'],item['case'];key=op,c;assert key not in seen;seen.add(key);jp=repo[op];j=json.loads(jp.read_text());x=j['shapes'][c]; shape=json.loads((jp.parent.parent.parent/'problem/shape_cases.json').read_text())[c]
        assert json.loads(item['input_kwargs'])=={k:v for k,v in shape['input_kwargs'].items() if k!='provenance'}
        lines=(jp.parent/(c+'.csv')).read_text().splitlines();start=next(i for i,l in enumerate(lines) if l.startswith('"ID"'));r=list(csv.reader(lines[start:]));cols=r[0]; duration=cols.index('gpu__time_duration.sum');assert r[1][duration]=='ns';win=next(i for i,f in enumerate(cols) if 'Push/Pop_Range' in f); idx=cols.index('ID'); raw=collections.defaultdict(list)
        for a in r[2:]:
            if len(a)==len(cols): raw[int(re.search(r'aka_capture_(\d+)',a[win])[1])].append((int(a[idx]),int(a[duration].replace(',',''))))
        vals=[]
        for i in range(5):
            v=[n for k,n in sorted(raw[i])]; assert v==list(map(int,item[f'capture_{i}_launch_ns'].split(','))) and x['kernel_counts'][i]==len(v)
            old=[int(round(k['duration_us']*1000)) for k in x['kernels'][i]];assert old==v
            ns=sum(v);assert abs(x['samples_us'][i]*1000-ns)<1e-6;cap+=1;launch+=len(v);vals.append(ns);one+=len(v)==1;multi+=len(v)>1
        assert vals==list(map(int,item['capture_sums_ns'].split(',')));assert statistics.median(vals)==round(float(item['median_us'])*1000)==round(x['kernel_sum_us']*1000)
        pc+=sum('pcsamp' in col or col in ('dram__bytes_read.sum','dram__bytes_write.sum','sm__throughput.avg.pct_of_peak_sustained_elapsed') for col in cols)
    assert(len(seen),cap,launch,one,multi,pc)==(200,1000,1900,505,495,0)
    stats['capture']=[len(seen),cap,launch,one,multi,pc]
def trace():
    troot=U/'flashinfer/tests/trace';orig={}
    for folder in ('fi_trace_out','fi_trace_out_cudagraph'):
        for p in (troot/folder).glob('*.json'):
            doc=json.loads(p.read_text());n=doc['name'].lower().replace('_','-')+('-cudagraph' if folder.endswith('_cudagraph') else '');orig[n]=doc
    scanned=[]; bad=[];named=0;apis=0
    for p in W.glob('programming/*/E*.md'):
        text=p.read_text()
        for m in re.finditer(r'<a id="fi-trace-([^"]+)"></a>',text):
            n=m[1]; scanned.append(n);j=orig[n];chunk=text[m.end():].split('<a id=',1)[0]; table=chunk.split('| 角色 | 字段 | 本例 shape、dtype 与含义 |')[-1].lstrip().split('\n\n',1)[0];io={'输入':set(),'输出':set()}
            for line in table.splitlines():
                b=[a.strip() for a in line.strip('|').split('|')]
                if len(b)==3 and b[0] in io: io[b[0]].update(v.strip() for v in b[1].split('、'))
            named+=bool(re.search('^## ',chunk,re.M))
            api=next(x[7:] for x in j['tags'] if x.startswith('fi_api:'))
            apis+=api in chunk
            if io['输入']!=set(j['inputs']) or io['输出']!=set(j['outputs']):bad.append(n)
    assert len(set(scanned))==len(scanned)==92 and not bad and named==92
    stats['flashinfer']={'ids':len(scanned),'headings':named,'same_snapshot_input_output_sets':len(scanned)-len(bad),'tag_api_literal':apis}
def types():
    tr=source_table('E60009-type-selections.tsv'); asserts=[]
    for x in tr:
        ss=x['store_atom'];ll=x['paired_load_atom'];a=x['store_src_from_load_dst'];b=x['store_dst_from_load_src'];rr=x['load_ref_member'];assert ss.replace('TMEM_STORE_','TMEM_LOAD_')==ll
        for lhs,rhs in [(f'Copy_Traits<{ss}>::SrcLayout',a),(f'Copy_Traits<{ss}>::DstLayout',b),(f'Copy_Traits<{ss}>::RefLayout',f'Copy_Traits<{ll}>::{rr}'),(f'Copy_Traits<{ss}>::SrcLayout',f'Copy_Traits<{ll}>::DstLayout'),(f'Copy_Traits<{ss}>::DstLayout',f'Copy_Traits<{ll}>::SrcLayout')]:
            asserts.append(f'static_assert(std::is_same_v<{lhs}, {rhs}>);')
    with tempfile.TemporaryDirectory() as save:
        f=Path(save)/'audit.cu';f.write_text('#include <cute/atom/copy_traits_sm100.hpp>\n#include <type_traits>\nusing namespace cute;\n'+'\n'.join(asserts));q=subprocess.run(['nvcc','-std=c++17','-arch=sm_80','-I'+str(U/'cutlass/include'),'-c',str(f),'-o',save+'/audit.o'],capture_output=True,text=True);assert q.returncode==0,q.stderr[:2500]
    tablefiles=sorted(W.glob('programming/cute-cpp/*type-selections.tsv'));tested=0
    for p in tablefiles:
        for r in rows(p):
            for k,x in r.items():
                if k.startswith('source_'):
                    path,ln=x.rsplit(':',1);txt=(U/'cutlass'/path).read_text().splitlines();assert txt[int(ln)-1].strip(),(p,ln);tested+=1
    stats['cutlass']={'tables':len(tablefiles),'rows':sum(len(rows(x)) for x in tablefiles),'source_locators':tested,'compiled_atoms':len(tr),'static_asserts':len(asserts)}
def branches():
    r=source_table('E50031*.tsv');loc=0;cmb=[];grouped=collections.Counter()
    for x in r:
        src=x['source_at_declared_revision'];src=src.replace('FlashInfer 0cb2bc9b ','');repo='flashinfer' if src.startswith('csrc/nvfp4_attention') else 'flash-attention';path,line=src.rsplit(':',1);txt=(U/repo/path).read_text().splitlines();pos=int(line)-1
        assert x['entry'] in ''.join(txt[pos:pos+3]),(src,x['entry'],txt[pos]);loc+=1;grouped[x['kind']]+=1
        if x['caller']=='hopper::run_mha_fwd_combine':cmb.append(x)
    for fp,bf,dim in ((f,b,d) for f in (0,1) for b in(0,1) for d in(63,64,65,96)):
        pars={'is_fp32':fp,'is_bf16':bf,'dv':dim};matched=[]
        for x in cmb:
            s=x['selection'].replace('params.','').replace('&&',' and ').replace('!',' not ');good=eval(s,{'__builtins__':{}},pars)
            if good:matched.append(x['template_operands_in_order'])
        assert matched==[('float' if fp else 'cutlass::bfloat16_t' if bf else 'cutlass::half_t')+', float, '+('64' if dim<=64 else '128')]
    stats['attention']={'rows':len(r),'line_definitions':loc,'distinct_kinds':grouped,'combine_control_inputs':16}
if __name__=='__main__':
    corpus();capture();trace();types();branches();write('opt09_reader_b_checks.json',stats);print(json.dumps(stats,ensure_ascii=False))
