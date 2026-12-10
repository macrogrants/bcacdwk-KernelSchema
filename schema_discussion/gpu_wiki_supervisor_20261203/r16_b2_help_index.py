from r16_b2_core import *
from r16_b2_sites import cpp,clean,flat
from r09_b_common import rows as oldrows
from r13_b_catalog import unpack
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import sys
DBH=BDB.with_name(BDB.stem+'-cross-clients.sqlite')
def dbh():
    c=sqlite3.connect(DBH);c.row_factory=sqlite3.Row;return c
def fnleaf(s):
    s=s.split(' ← ')[0].split('；')[0].split(' → ')[0].lstrip(':').strip()
    head=re.sub(r'<(?:[^<>]|<[^<>]*>)*>','',s);w=re.findall(r'[a-zA-Z_]\w*',head);return w[-1] if w else ''
def getrows():
    nh=list(records('r16_a2_native_B_help.tsv.gz'));rq=list(records('r16_a2_R11_B_help.tsv.gz'));needed=defaultdict(set)
    for r in nh:needed[r['table']].add(int(r['physical']))
    for r in rq:needed[r['table']].add(int(r['physical']))
    old={}
    for tb,ids in needed.items():
        for i,r in oldrows(tb):
            if i in ids:old[tb,i]=r
    return nh,rq,old
@lru_cache(None)
def tree(repo):
    root=POOL/repo;rev=roots()[repo];blob=subprocess.check_output(['git','-C',root,'ls-tree','-rz',rev]);return {q.split(b'\t',1)[1].decode():q.split(b'\t',1)[0].decode().split()[2] for q in blob.split(b'\0') if q}
def walk_node(n):
    todo=[n]
    while todo:
        a=todo.pop();yield a
        if a is not n and a.type in ("lambda_expression","function_definition","class_specifier","struct_specifier"):continue
        todo.extend(reversed(a.named_children))
def txt(buf,n):return flat(buf[n.start_byte:n.end_byte].decode('utf8',errors='replace')) if n else ''
def name_of_dec(decl,buf,names):
    if not decl:return ''
    d=decl
    for _ in range(10):
        sub=d.child_by_field_name('declarator') or d.child_by_field_name('name')
        if not sub:break
        d=sub
    dd=txt(buf,d);w=fnleaf(dd);return w if w in names else ''
def units(task):
    repo,files,names,focus=task;from r03_b_source import Objects
    ob=Objects(POOL/repo);ret=[];seen={};rx=re.compile(rb'\b(?:'+b'|'.join(re.escape(x.encode()) for x in sorted(names,key=lambda k:(-len(k),k)))+rb')\b') if names else re.compile(rb'0never')
    for p,bl in files:
        if bl in seen:
            for u in seen[bl]:ret.append((repo,p,bl,*u))
            continue
        raw=ob.read(bl).encode();words=rx.findall(raw)
        if not words:continue
        names0={x.decode() for x in words};source=clean(raw);cleaned=re.sub(rb'\b(?:__host__|__device__|__global__|__forceinline__|CUTLASS_HOST_DEVICE|CUTLASS_DEVICE|CUTE_HOST_DEVICE|CUTE_DEVICE|NCCL_DEVICE_INLINE|NCCL_IR_EXTERN_C|NCCL_API|NCCL_PARAM_UNUSED)\b',lambda m:b' '*len(m[0]),source)
        rt=cpp.parse(cleaned).root_node;us=[];stk=[rt]
        while stk:
            n=stk.pop();tp=n.type;nm='';sig='';body=None;ty='';a=n.start_point[0]+1;b=n.end_point[0]+1
            if tp=='function_definition':
                dec=n.child_by_field_name('declarator');nm=name_of_dec(dec,source,names0);sig=txt(source,dec);body=n.child_by_field_name('body');ty='function body'
            elif tp in ('preproc_function_def','preproc_def'):
                nm=txt(source,n.child_by_field_name('name'));sig=txt(source,n.child_by_field_name('parameters'));body=n.child_by_field_name('value');ty='macro'
            elif tp in ('alias_declaration','type_definition'):
                nm=txt(source,n.child_by_field_name('name') or n.child_by_field_name('declarator'));sig=txt(source,n.child_by_field_name('type'));ty='type alias'
            elif tp in ('class_specifier','struct_specifier','enum_specifier','union_specifier'):
                nm=txt(source,n.child_by_field_name('name'));body=n.child_by_field_name('body');sig=source[n.start_byte:min(n.end_byte,body.start_byte if body else n.end_byte,n.start_byte+420)].decode(errors='replace');ty=tp
            elif tp in ('declaration','field_declaration'):
                dec=n.child_by_field_name('declarator');nm=name_of_dec(dec,source,names0);sig=txt(source,n);ty='declaration'
            if nm in names0 and len(sig)<1500:
                effects=[];formals=[]
                if body and ty=='function body':
                    for el in walk_node(body):
                        if el.type=='return_statement':effects.append(('return',txt(source,el)))
                        elif el.type=='call_expression':effects.append(('call',txt(source,el.child_by_field_name('function')),txt(source,el.child_by_field_name('arguments'))))
                        elif el.type=='assignment_expression':effects.append(('assign',txt(source,el)))
                        elif el.type=='if_statement':effects.append(('if',txt(source,el.child_by_field_name('condition'))))
                    fname=n.child_by_field_name('declarator')
                    decls=[v for v in walk_node(fname) if v.type=='parameter_list']
                    if decls:formals=[txt(source,k) for k in decls[0].named_children]
                elif body and ty=='macro':effects=[('expansion',txt(source,body))]
                elif body and ty=='enum_specifier':effects=[('enum',txt(source,x)) for x in body.named_children if x.type=='enumerator']
                elif body and ty in ('class_specifier','struct_specifier','union_specifier'):effects=[('member',txt(source,x)[:450]) for x in body.named_children if x.type in ('field_declaration','alias_declaration')][:16]
                us.append((nm,a,b,ty,flat(sig),json.dumps(formals,ensure_ascii=False),json.dumps(effects,ensure_ascii=False)))
            if tp!='function_definition' or p in focus:stk.extend(reversed(n.named_children))
        seen[bl]=us
        for u in us:ret.append((repo,p,bl,*u))
    ob.close();return ret
def build():
    nh,rq,old=getrows();wanted=defaultdict(set);focus=defaultdict(set)
    for r in nh+rq:
        rp=r['repo'];focus[rp].add(r['path']);orig=old[r['table'],int(r['physical'])];s=r.get('subject') or orig.get('subject') or r.get('source_hint','');nm=fnleaf(s)
        if re.fullmatch(r'[A-Za-z_]\w*',nm or ''):wanted[rp].add(nm)
    tasks=[]
    for rp,n in wanted.items():
        # Collected fixed trees include each wrapper and implementation local to the parent revision.
        files=[(p,b) for p,b in tree(rp).items() if Path(p).suffix.lower() in ('.cu','.cuh','.cpp','.hpp','.cc','.h','.c','.inl','.cxx','.hh') and (p in focus[rp] or rp.endswith(('nccl','nixl')) or p.startswith(('3rd/cutlass/include/','src/','include/')))]
        for i in range(0,len(files),120):tasks.append((rp,files[i:i+120],n,focus[rp]))
    c=dbh();c.executescript('DROP TABLE IF EXISTS defs;CREATE TABLE defs(repo,path,blob,name,a INTEGER,b INTEGER,kind,signature,formals,effects)');ct=0
    with ProcessPoolExecutor(4) as pool:
        for items in pool.map(units,tasks):
            c.executemany('INSERT INTO defs VALUES(?,?,?,?,?,?,?,?,?,?)',items);ct+=len(items)
    c.execute('CREATE INDEX defs_symbol ON defs(repo,name)');c.execute('CREATE INDEX defs_file ON defs(repo,path,a,b)');c.commit();print('definitions',ct,'files',sum(len(x[1]) for x in tasks))
if __name__=='__main__':build()
