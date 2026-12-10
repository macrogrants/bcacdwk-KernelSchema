"""Recover PDL call placement in complete device functions, not a device-support guess from its spelling."""
import ast,sqlite3,html
from r16_a2_core import *
from r16_a2_db import DB
from r16_a2_footprints import Visitor
from r16_a2_python_guards import gate_context
PG='programming/cute-dsl/copy-and-completion.md'
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;review={int(x['member']):x for x in rows('r16_scope_max1_dsl_calls.tsv')}
    info=[];physical=[];desc=[]
    for z in c.execute("select * from sources where lang='py' and raw like '%griddepcontrol_%'"):
        cases=list(c.execute("select * from h where repo=? and path=? and phrase like '%griddepcontrol_%'",(z['repo'],z['path'])))
        if not cases:continue
        ss=z['raw'].splitlines();tr=ast.parse(z['raw']);v=Visitor();v.visit(tr);by=defaultdict(list);hosts=[]
        for node in ast.walk(tr):
            if not isinstance(node,ast.Call):continue
            ca=ast.unparse(node.func)
            if ca.endswith('.launch'):
                values=[(kw.arg,ast.unparse(kw.value)) for kw in node.keywords]
                if any('pdl' in str(nm).lower() or 'pdl' in val.lower() for nm,val in values):hosts.append((node.lineno,node.end_lineno,values,'.'.join(a.name for a in v.scopes[node])))
        for r in cases:
            lo=r['lo'];pt=[n for n in v.calls[lo] if ast.unparse(n.func) in ('cute.arch.griddepcontrol_wait','cute.arch.griddepcontrol_launch_dependents')]
            if len(pt)!=1:continue
            node=pt[0];owner=next((f for f in reversed(v.scopes[node]) if isinstance(f,ast.FunctionDef)),None)
            if not owner:continue
            oid='.'.join(q.name for q in v.scopes[node]);by[owner].append((r,node,oid))
        for owner,pdl in by.items():
            sig=ast.unparse(owner.args);first=owner.lineno;last=owner.end_lineno;sha=digest('\n'.join(ss[first-1:last]));events=[]
            for n in ast.walk(owner):
                if isinstance(n,ast.Call):
                    sym=ast.unparse(n.func)
                    if re.search(r'(?:\.copy|\.store|\.load|\.gemm|\.get|cp_async_\w+|mbarrier_\w+|\.producer_commit|\.consumer_wait|\.consumer_release|atomic_add|atomic_store|\.wait_group)$',sym):
                        exp=ast.unparse(n);events.append((n.lineno,sym,exp,gate_context(n,v)))
                elif isinstance(n,(ast.Assign,ast.AugAssign)):
                    dstlist=n.targets if isinstance(n,ast.Assign) else [n.target]
                    if any(isinstance(t,ast.Subscript) for t in dstlist):
                        exp=ast.unparse(n);events.append((n.lineno,'写入分片',exp,gate_context(n,v)))
            events.sort(key=lambda t:t[0]);entries=[];owner_name=pdl[0][2]
            relevant=[h for h in hosts if owner_name.split('.')[0] in h[3].split('.') or len(hosts)==1]
            for r,node,oid in pdl:
                n=node.lineno;pred=gate_context(node,v);act=ast.unparse(node.func);before=[e for e in events if e[0]<n];after=[e for e in events if e[0]>n]
                # Dynamic branches are preserved at each access, not erased into a guaranteed temporal order across warps.
                firstafter=after[0] if after else None;lastbefore=before[-1] if before else None
                def fmt(q):
                    if not q:return '该函数此侧未另见显式 copy/store 等访问'
                    expr=q[2] if len(q[2])<152 else q[1]+'（完整操作数见 L'+str(q[0])+'）'
                    return html.escape(expr).replace('|','&#124;')+'（L'+str(q[0])+'）'
                lab='pdl-window-'+digest(z['repo']+'@'+z['revision']+':'+z['path']+':'+z['blob']+oid+str(n))[:12];ad=PG+'#'+lab;action='等待上游' if act.endswith('_wait') else '允许后续 grid 提前发起'
                line='| <a id="'+lab+'"></a>'+action+' | '+html.escape(' ∧ '.join(pred) or '无局部 enable if').replace('|','&#124;')+' | '+fmt(lastbefore)+' | '+fmt(firstafter)+' | [L'+str(n)+']('+ref(z['repo'],z['revision'],z['path'],n)+') |'
                entries.append(line);physical.append((r['i'],READ,ad,'已核实际设备函数、wait/trigger 所在分支及前后访问。物理位置不提升为 GPU 并发保证。',z['repo'],z['revision'],z['path'],z['blob'],n,n,sha))
                info.append((r['i'],ad,oid,first,last,sha,act,json.dumps(pred,ensure_ascii=False),json.dumps(lastbefore,ensure_ascii=False),json.dumps(firstafter,ensure_ascii=False),json.dumps(relevant,ensure_ascii=False)))
            if entries:
                body='**'+html.escape(oid)+'**　原函数 '+str(first)+'–'+str(last)+' 行。'
                if relevant:
                    rhost=relevant[0];opts=[str(n)+'='+val for n,val in rhost[2] if n and ('pdl' in n.lower() or 'pdl' in val.lower())];body+='同类可定位的宿主 launch 参数为 '+html.escape('；'.join(opts)).replace('|','&#124;')+'。 [宿主调用]('+ref(z['repo'],z['revision'],z['path'],rhost[0],rhost[1])+')'
                body+='\n\n| 设备动作 | 生效条件 | 文本位置之前最近的访问 | 文本位置之后最近的访问 | 该调用 |\n|---|---|---|---|---|\n'+'\n'.join(entries);desc.append((z['path'],body))
    marked={m[0] for m in physical};check={i for i,r in review.items() if r['repo'].split('/')[-1] not in ('cutlass','cccl')};assert check<=marked,(len(check-marked),list(check-marked)[:3])
    grouped=defaultdict(list)
    for p,txt in desc:grouped[p].append(txt)
    body='设备端 wait 保护真正依赖上游的读取；launch_dependents 表示允许下游 grid 提前开始，并不等于当前函数后续的每次写都已经完成。下表以同一函数的源码次序列前后访问，遇到 producer/consumer 或 elect-one 分支，它们不等于跨 warp 的实际执行先后。另核宿主 use_pdl、设备/目标与两次 launch 的流。\n\n'
    for name,bs in sorted(grouped.items()):body+='<details>\n<summary>'+html.escape(name)+'</summary>\n\n'+'\n\n'.join(bs)+'\n\n</details>\n\n'
    (D/'r16_a2_pdl_supplement.md').write_text(body);save('r16_a2_pdl_members.tsv.gz','member status primary reason repo revision path blob lo hi source_sha256',physical);save('r16_a2_pdl_order.tsv.gz','member primary owner first last owner_sha action guard previous_action next_action host_launch',info)
    print('PDL positions',len(physical),'max1 finite set',len(check),'device functions',len(desc))
if __name__=='__main__':run()
