"""Fold only algebraically equal bindings and explicitly verified forwarding aliases.
The reader text shows the inverse scope of a result, rather than one row per source declaration.
"""
from r16_a2_core import *
from r16_a2_native_bindings import FIELDS,connect
from r16_a2_db import DB
from r16_b2_compact_bindings import trienode,all_field_values
from r16_b2_type_answers import transition,fieldpages,titles,intro
from r16_b2_templates import definitions
from r16_b2_bindings import canonical_expr,clean
import html,ast,shutil
def esc(x):return html.escape(str(x)).replace('|','&#124;')
def run():
    for fn,to in [('r16_a2_client_binding_members.tsv.gz','r16_a2_client_linear.tsv.gz'),('r16_a2_client_binding_evidence.tsv.gz','r16_a2_client_linear_evidence.tsv.gz')]:
        if not (D/to).exists():shutil.copyfile(D/fn,D/to)
    meta={int(r['member']):r for r in rows('r16_a2_client_linear.tsv.gz')};proof={int(r['member']):r for r in rows('r16_a2_client_linear_evidence.tsv.gz')}
    fdb=connect(FIELDS);fs={r['i']:dict(r) for r in fdb.execute('select * from fields')};d=connect(DB)
    filemap={(repo,p,b):(raw,rev) for repo,p,b,raw,rev in d.execute('select repo,path,blob,raw,revision from sources')}
    src_defs={};res=defaultdict(list);domains=defaultdict(set);roles={};witness=[]
    def get(r):
        addr=(r['repo'],r['path'],r['blob'])
        if addr not in src_defs:
            raw=filemap[addr][0];sy=defaultdict(list)
            for nm,a,b,params in definitions(raw.encode()):sy[nm].append((a,b,{v[0] for v in params}))
            inv=defaultdict(set);stripped=clean(raw.encode()).decode()
            for m in re.finditer(r'\busing\s+(\w+)\s*=\s*([^;]{1,14000});',stripped,re.S):inv[m[1]].add(canonical_expr(m[2]))
            for m in re.finditer(r'(?m)(?:constexpr|static\s+(?:int|size_t|uint\w+|bool)\s+const|static\s+const)\s+(?:[\w:<>]+\s+)?(\w+)\s*=\s*([^;]{1,1300});',stripped):inv[m[1]].add(canonical_expr(m[2]))
            src_defs[addr]=sy,inv
        return src_defs[addr]
    for i,z in proof.items():
        r=fs[i];src,inv=get(r);field,val=r['name'],r['value'];branch=z['source_branch'];ow=z['native_scope'];owner=r['owner'].split(' / ')[-1].split('<')[0].split('(')[0].split('::')[-1].strip()
        # Require a true template parameter on this class's own declaration, not another overload in the same file.
        direct=re.fullmatch(r'(?:typename )?(\w+)(?:::(\w+))?',val);ps=[(a,b,par) for a,b,par in src.get(owner,[]) if a<=r['ua']<=b+4 or r['ua']<=b<=r['ua']+4]
        alias=bool(direct and len(ps)==1 and direct[1] in ps[0][2] and r['consumer_count'] and r['unitkind'] in ('class_specifier','struct_specifier'))
        if alias:
            roles[i]=('programming/cute-cpp/selecting-a-collective.md#r16-association-or-choice',direct[1],str(ps[0][:2]));continue
        pg=meta[i]['primary'].split('#')[0];form=z['conditional_form'];dep=z['local_input_definitions'];guard=z['active_preprocessor']
        key=pg,field,val,form,dep;res[key].append((i,r,ow,guard,branch))
        domains[(r['repo'],r['path'],r['blob'],field)].add((val,dep,guard,branch))
    gr=defaultdict(lambda:defaultdict(list));bindings={};revroutes=[];new=[]
    for key,same in sorted(res.items()):
        pg,field,val,form,dep=key;anc='client-choice-'+digest(repr(key))[:14];adr=pg+'#'+anc;dom=defaultdict(set);sources=defaultdict(set)
        for i,r,ow,g,br in same:
            loc=(r['repo'],r['path'],r['blob']);_,inv=get(r);whole=inv.get(field,set())=={val} and len(domains[(*loc,field)])==1
            # Record the actual parent revision even when identical filename/symbol appears at another parent slot.
            src=r['repo'].split('reference-projects/')[-1]+'@'+str(r['rev'])[:8];qual=r['path']
            if not whole:qual+=':'+str(r['n'])+' '+ow
            if g:qual+=' ['+g+']'
            if br:qual+=' {'+br+'}'
            dom[src].add(qual);sources[src].add(ref(r['repo'],r['rev'],r['path'],r['n'],r['e']))
            bindings[i]=adr;witness.append((i,adr,field,val,dep,g,br,'完整固定文件同字段全部同值' if whole else '具名原作用域与行',*loc,r['n'],r['e']))
        txt=transition(field,val,form)
        if dep!='()' and dep:
            vals=ast.literal_eval(dep);txt+=' 当地输入为 '+', '.join(esc(k)+'='+esc(v) for k,v in vals)+'。' if vals else ''
        ctx='；'.join(esc(k)+' '+esc(trienode(vals)) for k,vals in sorted(dom.items()))
        examples=' · '.join('['+esc(k)+']('+min(vals)+')' for k,vals in sorted(sources.items())[:2])
        gr[pg][field].append('| <a id="'+anc+'"></a>'+txt+' | '+ctx+' | '+examples+' |')
    for i,z in meta.items():
        orig=z['primary'];y=z.copy()
        if i in roles:
            ad,par,loc=roles[i];y.update(status=ROLE,primary=ad,actual_proposition_or_parent=par,reason='原类本身的模板形参 '+par+' 在 '+loc+' 具名，当前关联在同域只有转发作用；实际操作使用点另核。')
        elif i in bindings:y['primary']=bindings[i]
        elif z['actual_proposition_or_parent'].isdigit():
            j=int(z['actual_proposition_or_parent']);y['primary']=bindings.get(j) or roles.get(j,('',))[0];assert y['primary'],(i,j)
        elif orig:raise ValueError((i,orig))
        if orig!=y['primary']:revroutes.append((i,orig,y['primary'],y['status']))
        new.append(tuple(y.values()))
    for pg,blocks in gr.items():
        text='先选输入/输出槽、布局或配置字段，再看哪一个源公式适用于本次函数或原生类型。每个文件只有在完整原文件内该字段所有声明同值、且局部输入/分支相同的情况下才以文件名代表这个范围；其余明确列原函数或行。〔甲／乙〕仅表示固定材料中真正出现的备选名称，没有展开未验证的笛卡尔积。不同修订的运算、实测与指令可用性应独立核证。'
        for field,rs in sorted(blocks.items()):text+='\n\n<details>\n<summary>'+esc(field)+' · '+str(len(rs))+' 种来源结果</summary>\n\n| 实际类型、数值或选择式 | 能用于哪些来源范围 | 原定义 |\n|---|---|---|\n'+'\n'.join(rs)+'\n\n</details>'
        wiki_section(pg,'client-typed-conditions','哪些实际输入会改变本字段的结果？',text+'\n\n[Wiki 入口](../../README.md)')
    hdr='member status primary actual_proposition_or_parent repo revision path blob first last scope kind reason'
    save('r16_a2_client_binding_members.tsv.gz',hdr,new);save('r16_a2_client_binding_domains.tsv.gz','member primary field expres local_definitions preprocessor branch proof parent path blob lo hi',witness);save('r16_a2_client_binding_redirects.tsv.gz','member original_primary final_primary status',revroutes)
    print(len(new),'positions',len(res),'reader formulas',len(roles),'template forwardings',sum((W/pg).stat().st_size for pg in gr),'formal bytes')
if __name__=='__main__':run()
