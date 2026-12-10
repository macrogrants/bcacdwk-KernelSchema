"""Index first-party bytes at every fixed mount for this round's predicates, preserving scope."""
import csv, re, subprocess, collections, pathlib, json
D=pathlib.Path(__file__).parent
B=pathlib.Path.home()/'atrex-kernel-agent'
def table(p):
    with (D/p).open() as f: return list(csv.DictReader(f,delimiter='\t'))
def save(p, keys, rows):
    with (D/p).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(keys);w.writerows(rows)
def ls(repo,rev,subset=None):
    return [tuple(x.split(b'\t',1)) for x in subprocess.check_output(['git','--no-optional-locks','-C',str(repo),'ls-tree','-rlz',rev]+(['--',subset] if subset else [])).split(b'\0') if x]
def batch(repo,ids):
    proc=subprocess.Popen(['git','--no-optional-locks','-C',str(repo),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    for oid in ids:
        proc.stdin.write(oid.encode()+b'\n');proc.stdin.flush()
        n=int(proc.stdout.readline().split()[-1]); b=proc.stdout.read(n);assert proc.stdout.read(1)==b'\n'; yield oid,b
    proc.stdin.close(); assert proc.wait()==0
axes={k:re.compile(r,re.I) for k,r in {
 'SM103':rb'sm[_ -]?103a?|b300|gb300|gb110',
 'NCU':rb'ncu-rep|metric_by_name|pcsamp|--replay-mode|smsp__|nsight compute|sourcecounters|sustained_elapsed|gpu__time_duration',
 'ABI':rb'byte_offset|kDLBool|DLPackVersion|__grid_constant__|cuTensorMapEncode|cuMulticast|register.*tensor.*map|cudaLaunchAttribute|cuTensorMapReplaceAddress',
 'layout_shape':rb'print_layout|print_tensor|print_latex|cosize\(|filter_zeros|is_full_slice|make_tiled_copy_[ABCD]|contiguous_range|slice\(None',
 'test_oracle':rb'blockScale|sftransactionbytes|can_implement\(|cudaErrorNotSupported|cudaErrorInvalidConfiguration|warp_entangl|cub::DoubleBuffer|DeviceSelect::Unique|cudaOccupancyMaxActiveClusters|cudaMulticast|multimem\.|mbarrier.arrive.expect_tx',
 'numerator':rb'wavefronts_mem_shared|bytes_per_sector|bytes_moved|num_items.*sizeof|effective bandwidth|bank.?conflict|perf[_ ]regex'
}.items()}
text_suffix=set('c cc cpp cu cuh h hh hpp inl ipp ptx sass py sh bash md rst txt csv tsv json yaml yml ipynb hip hiph def ll inc mlir'.split())
cache={}; per={};pins={}; maxlen=1024*1024
def scan(repo,rev,sub=None):
    key=(rev,sub)
    if key in per:return per[key]
    sts=collections.defaultdict(lambda:dict(n=0, eligible=0,excluded=0,large=0,match=collections.Counter(),samples={}))
    todo=collections.defaultdict(list)
    for meta,bp in ls(repo,rev,sub):
        mode,typ,oid,bb=meta.split()
        if typ!=b'blob': continue
        p=bp.decode();top=p.split('/')[0] if '/' in p else '.'; st=sts[top];st['n']+=1
        ext=p.rsplit('.',1)[-1].lower()
        if ext not in text_suffix and pathlib.PurePosixPath(p).name.lower() not in ['readme','makefile','license']:st['excluded']+=1;continue
        if int(bb)>maxlen:st['large']+=1;continue
        st['eligible']+=1;todo[oid.decode()].append((p,st))
    def count(oid,tags):
        for p,st in todo[oid]:
            for t in tags:
                st['match'][t]+=1
                st['samples'].setdefault(t,p)
    fresh=[]
    for oid in todo:
        if oid in cache:count(oid,cache[oid])
        else:fresh.append(oid)
    for oid,body in batch(repo,fresh):
        tags=tuple(t for t,r in axes.items() if r.search(body));cache[oid]=tags;count(oid,tags)
    per[key]=sts;return sts
rows=[]
for r in table('gap01_a_mounts.tsv'):
    path=pathlib.Path(r['read_from']).expanduser();rev=r['pin'];tree=scan(path,rev)
    for top,st in sorted(tree.items()):
        cc=st['match']; uniq='/'.join(t for t in axes if cc[t]) or 'none'
        action='现题涉及的候选证据；见逐题核查' if top in ['include','examples','test','tests','gpu-wiki','src','csrc','quack','python','tma-desc'] and cc else '保留为源码索引，单纯命中不升级' if cc else '未命中所列维度或没有合格文本'
        rows.append([r['mount'],rev,top,st['n'],st['eligible'],st['large'],st['excluded'],*[cc[t] for t in axes],action,' | '.join(f'{k}={v}' for k,v in st['samples'].items())])
print('native',len(rows),sum(x[3] for x in rows),'bytescanned',len(cache),flush=True)
save('gap02_b_shards.tsv',['mount','pin','native_top','blobs','text_blobs_scanned','oversize','other_ext',*axes,'disposition_B','first_match_examples'],rows)
hist='ebce3d754c46287d8008352c0a012b12f4f0651c'; tree=ls(B,hist,'gpu-wiki/docs')
rr=[]
for (meta,_), (oid,b) in zip(tree,batch(B,[m.split()[2].decode() for m,p in tree])):
    p=_[0:].decode();tags=','.join(t for t,r in axes.items() if r.search(b))
    rr.append([hist,p,oid,len(b),tags,'原章字节扫描，命中用于定向校读' if tags else '未命中本次技术维度'])
save('gap02_b_old446.tsv',['pin','path','oid','bytes','axes','status'],rr)
rev=table('gap01_a_mounts.tsv')[0]['pin']; rec=[(m,p) for m,p in ls(B,rev,'gpu-wiki/kernel_wiki/records') if p.endswith(b'.json') and p.split(b'/')[-1]!=b'indexes.json']
out=[]
for (meta,p),(oid,b) in zip(rec,batch(B,[m.split()[2].decode() for m,p in rec])):
    data=json.loads(b)
    if 'id' not in data:continue
    scope=data['retrieval']['scope'];tags=','.join(t for t,r in axes.items() if r.search(b))
    out.append([data['id'],p.decode(),oid,scope['vendor'],scope['arch'],scope['dsl'],tags,len(data['payload'].get('sections',[])),len(b)])
save('gap02_b_records851.tsv',['record_id','path','blob','vendor','arch','dsl','axes','sections','bytes'],out)
print('old',len(rr),'records',len(out))
