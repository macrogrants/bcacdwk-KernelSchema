"""Create a bounded, source-verified companion index of definitions and macros actually present in A's frozen source files."""
from r16_a2_core import *
from r16_a2_db import DB
from r16_b2_sites import cpp,clean,flat
import sqlite3
SDB=DB.with_name(DB.stem+'-cpp-symbols.sqlite')
def run():
    ro=sqlite3.connect('file:'+str(DB)+'?mode=ro&immutable=1',uri=True);out=sqlite3.connect(SDB);out.execute('pragma journal_mode=OFF');out.execute('pragma synchronous=OFF')
    out.executescript('drop table if exists symbols;create table symbols(repo,path,blob,category,symbol,full_name,a integer,b integer,digest,signature,alias_or_returns);')
    count=0
    for rp,p,b,raw in ro.execute("select repo,path,blob,raw from sources where lang in ('c','cc','cu','cuh','cxx','h','hh','hpp','inl','hxx','cpp','inc','tpp')"):
        rawb=raw.encode();mask=clean(rawb);mask=re.sub(rb'\b(?:CUTLASS_(?:HOST_DEVICE|DEVICE|HOST|FORCEINLINE|GLOBAL)|CUTE_(?:HOST_DEVICE|DEVICE|HOST|FORCEINLINE)|_CCCL_(?:HOST_DEVICE|DEVICE|HOST|HIDE_FROM_ABI|NODISCARD|FORCEINLINE|API)|__host__|__device__|__global__|__forceinline__|__noinline__)\b',lambda m:b' '*len(m[0]),mask)
        tree=cpp.parse(mask);stack=[(tree.root_node,[])];locals_=[]
        while stack:
            node,ctx=stack.pop();typ=node.type;bctx=ctx
            if typ in ('namespace_definition','struct_specifier','class_specifier'):
                name=node.child_by_field_name('name')
                if name:bctx=ctx+[flat(rawb[name.start_byte:name.end_byte].decode(errors='replace'))]
            if typ in ('function_definition','preproc_function_def','preproc_def'):
                if typ=='function_definition':
                    decl=node.child_by_field_name('declarator');body=node.child_by_field_name('body')
                    if not decl or not body:continue
                    q=decl
                    while q and q.type not in ('identifier','field_identifier','qualified_identifier','operator_name','destructor_name','template_function','template_method'):
                        q=q.child_by_field_name('declarator')
                    if not q:continue
                    local=rawb[q.start_byte:q.end_byte].decode(errors='replace').strip();sym=local.rsplit('::',1)[-1].split('<')[0];sg=flat(rawb[node.start_byte:body.start_byte].decode(errors='replace'))
                    if len(sg)>4000:continue
                    returns=[]
                    for m in re.finditer(r'\breturn\s+([^;]{1,360});',rawb[body.start_byte:body.end_byte].decode(errors='replace')):returns.append(flat(m[1]))
                    text=json.dumps(returns[:30]);cls='function'
                else:
                    name=node.child_by_field_name('name');val=node.child_by_field_name('value')
                    if not name:continue
                    sym=rawb[name.start_byte:name.end_byte].decode();local=sym
                    sg=flat(rawb[node.start_byte:(val.start_byte if val else node.end_byte)].decode(errors='replace'))
                    text=flat(rawb[val.start_byte:val.end_byte].decode(errors='replace')).replace('\\ ','') if val else '';cls='macro'
                if not re.fullmatch(r'(?:[A-Za-z_][\w]*|operator\S*)',sym):continue
                lo=node.start_point[0]+1;hi=node.end_point[0]+1;data=rawb[node.start_byte:node.end_byte]
                locals_.append((rp,p,b,cls,sym,'::'.join(ctx+[local]),lo,hi,digest(data),sg,text))
                if cls=='function':continue
            stack.extend((sub,bctx) for sub in node.named_children)
        count+=len(locals_);out.executemany('insert into symbols values('+','.join('?'*11)+')',locals_)
    out.execute('create index sym on symbols(repo,symbol)');out.execute('create index f on symbols(repo,path,a,b)');out.commit();print('bounded definitions',count)
if __name__=='__main__':run()
