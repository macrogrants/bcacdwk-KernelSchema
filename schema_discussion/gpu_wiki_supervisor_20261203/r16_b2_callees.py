"""Native declaration signatures, overload arities, and observable return/forwarding bodies from the pinned libraries."""
from r16_b2_core import *
from r16_b2_sites import clean,cpp,data,flat
from r16_b_duplicates import tree
from r16_b2_progress import settled
from tree_sitter import Query,QueryCursor
INDEX=BDB.with_name(BDB.stem+'-callee.sqlite')
def cindex():
    c=sqlite3.connect(INDEX);c.row_factory=sqlite3.Row;return c
def leaf(s):
    s=re.split(r'\s*←|；| = |\s*→',s)[0].strip()
    if '<' in s:s=s.split('<')[0]
    z=s.rsplit('::',1)[-1].rsplit('.',1)[-1]
    return z if re.fullmatch(r'[A-Za-z_]\w*',z) else ''
def run():
    orig=sql();lib=cindex();lib.execute('pragma journal_mode=OFF');lib.execute('pragma synchronous=OFF');lib.execute('drop table if exists defs')
    lib.execute('create table defs(repo,path,blob,name,owner,start INTEGER,end INTEGER,body_end INTEGER,formal,req INTEGER,maximum INTEGER,bodykind,source_effect,qualifier)')
    wanted={leaf(r[0]) for r in orig.execute("select phrase from corpus where kind in ('C++ 调用的实参','模板选取/显式参数','CUDA operation','测试/运行检验片段','函数返回式')")};wanted.update(leaf(r['exact_subject']) for r in records('r16_b2_R11_input.tsv.gz') if r['owner']=='B');wanted.discard('')
    wc=set(v.encode() for v in wanted);rr=roots();files=[]
    for repo in {v[0] for v in orig.execute('select distinct repo from corpus')}:
        t=tree(repo);sourcefiles={v[0] for v in orig.execute('select distinct path from corpus where repo=?',(repo,))}
        for p,bl in t.items():
            if not p.endswith(('.h','.hpp','.cuh','.inl','.ipp','.cu','.cpp','.cc','.c','.hh')):continue
            if p in sourcefiles or p.startswith(('include/','tools/library/include/','tools/util/include/','thrust/thrust/','cub/cub/','libcudacxx/include/','cudax/include/','nvbench_helper/nvbench_helper/','c2h/include/','test/unit/')):files.append((bl,repo,p))
    files.sort();prev='';matches=[];count=0;seen=0
    q=Query(cpp.language,'(function_declarator) @f');cursor=QueryCursor(q)
    for bl,repo,p in files:
        if bl!=prev:
            ss=lines(repo,bl);buf='\n'.join(ss).encode();src=clean(buf)
            cleanbytes=re.sub(rb'\b(?:CUTLASS_(?:HOST_DEVICE|DEVICE|HOST|FORCEINLINE|GLOBAL)|CUTE_(?:HOST_DEVICE|DEVICE|HOST|FORCEINLINE)|_CCCL_(?:HOST_DEVICE|DEVICE|HOST|HIDE_FROM_ABI|NODISCARD|FORCEINLINE|API)|__host__|__device__|__global__|__forceinline__|__noinline__)\b',lambda m:b' '*len(m[0]),src)
            tree0=cpp.parse(cleanbytes);both=[];caps=cursor.captures(tree0.root_node).get('f',[])
            for node in caps:
                a=node.child_by_field_name('declarator');params=node.child_by_field_name('parameters')
                if not a or not params:continue
                rawname=data(a.text);nm=leaf(rawname)
                if nm not in wanted:continue
                formal=[];required=0;maximum=0
                for y in params.named_children:
                    if y.type in ('comment','preproc_if','preproc_ifdef'):continue
                    if y.type not in ('parameter_declaration','optional_parameter_declaration','variadic_parameter_declaration','variadic_parameter'):continue
                    f=flat(data(src[y.start_byte:y.end_byte]));fd=y.child_by_field_name('declarator');df=y.child_by_field_name('default_value')
                    fn=flat(data(fd.text)) if fd else '';defv=flat(data(df.text)) if df else ''
                    formal.append((f,fn,defv));required+=not bool(defv) and '...' not in f;maximum=2048 if '...' in f else maximum+1
                par=node.parent;owner=[];fn=None;external=False
                while par:
                    if par.type=='function_definition' and not fn:fn=par
                    if par.type in ('namespace_definition','struct_specifier','class_specifier','union_specifier'):
                        nam=par.child_by_field_name('name')
                        if nam:owner.append(flat(data(nam.text))[:260])
                    par=par.parent
                start=node.start_point.row+1;end=node.end_point.row+1
                body=fn.child_by_field_name('body') if fn else None
                # A nested function pointer declarator inside a different function is not that function's definition.
                if fn and (node.start_byte>=fn.child_by_field_name('body').start_byte if fn.child_by_field_name('body') else False):body=None
                stop=body.end_point.row+1 if body else 0;ret=[]
                if body:
                    s=data(src[body.start_byte:body.end_byte]);ret=[flat(m[1])[:350] for m in re.finditer(r'\breturn\s+([^;]{1,900});',s)][:8]
                marker='';head='\n'.join(ss[:min(start,85)])
                for k in ('THRUST_NAMESPACE_BEGIN','CUB_NAMESPACE_BEGIN','_LIBCUDACXX_BEGIN_NAMESPACE_CUDA_STD','_CCCL_BEGIN_NAMESPACE_CUDA_STD','_CCCL_BEGIN_NAMESPACE_CUDA_PTX','_CCCL_BEGIN_NAMESPACE_CUDA','_CCCL_BEGIN_NAMESPACE_CUDAX'):
                    if k in head:marker=k;break
                both.append((bl,nm,'::'.join(reversed(owner)),start,end,stop,json.dumps(formal,separators=(',',':')),required,maximum,'definition' if body else 'declaration',json.dumps(ret,separators=(',',':')),marker))
            prev=bl;seen+=1
            if seen%3000==0:print('native bodies',seen,flush=True)
        matches.extend((repo,p,*x) for x in both)
        if len(matches)>8000:
            lib.executemany('insert into defs values('+','.join('?'*14)+')',matches);count+=len(matches);matches=[];lib.commit()
    lib.executemany('insert into defs values('+','.join('?'*14)+')',matches);count+=len(matches);lib.execute('create index lookup on defs(repo,name,req,maximum)');lib.commit();print('complete distinct native blobs',seen,'callable occurrences',count)
if __name__=='__main__':run()
