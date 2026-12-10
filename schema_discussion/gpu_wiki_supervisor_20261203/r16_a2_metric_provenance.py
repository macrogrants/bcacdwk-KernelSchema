"""Independently resolve every original source metric mention against fixed report-API helpers and vendor metadata."""
import ast,subprocess,html
from r16_a2_core import *
from r16_a2_footprints import Visitor
from r16_a2_python_guards import flat,code,gate_context
PG='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-resource-and-rollup-checks.md'
NCU='/opt/nvidia/nsight-compute/2025.4.1/ncu'
def run():
    name='r16_a2_source_metric_members.tsv.gz';ids={r['member'] for f in ('r16_a2_h1_open.tsv.gz',name) if (D/f).exists() for r in rows(f)}
    # Complete target list comes from original native index, allowing repeatable verification after the open list shrinks.
    from r16_a2_db import DB
    import sqlite3
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;rs=[r for r in c.execute("select * from h where kind='NCU metric key'") if str(r['i']) in ids]
    keys={r['phrase'].split(' ')[-1] for r in rs};base=sorted({k.split('.')[0] for k in keys});res=subprocess.run([NCU,'--query-metrics','--query-metrics-mode','suffix','--chip','gb110','--metrics',','.join(base)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True);assert res.returncode==0,(res.returncode,res.stderr)
    fields={};last='';lns=res.stdout.splitlines()
    line=next(l for l in lns if l.startswith('Metric Name'));ti=line.index('Metric Type');ui=line.index('Metric Unit');di=line.index('Metric Description')
    for l in lns:
        metric=l[:ti].strip()
        if metric in keys:
            fields[metric]=[l[ti:ui].strip(),l[ui:di].strip(),l[di:].strip()];last=metric
        elif not metric and last:fields[last][2]+=' '+l[di:].strip()
        else:last=''
    xs=defaultdict(list);result=[];proof=[];sources={}
    for r in rs:
        rp,p,rv,bl=r['repo'],r['path'],r['revision'],r['blob'];a=int(r['lo']);k=r['phrase'].split(' ')[-1];blob,ls=original(rp,rv,p);assert blob==bl and k in ls[a-1]
        op='';own='';st=READ;control='';tech=''
        if p.endswith('.py'):
            if (rp,p) not in sources:
                tr=ast.parse('\n'.join(ls));vi=Visitor();vi.visit(tr);sources[rp,p]=(tr,vi)
            tree,v=sources[rp,p];candidates=[]
            for n in ast.walk(tree):
                if isinstance(n,ast.Constant) and isinstance(n.value,str) and k in n.value and n.lineno<=a<=n.end_lineno:candidates.append(n)
            if candidates:
                n=min(candidates,key=lambda x:(x.end_lineno-x.lineno,len(x.value)));own='.'.join(q.name for q in v.scopes[n]) or '模块'
                q=v.until(n,lambda x:isinstance(x,(ast.Call,ast.Assign,ast.Return,ast.AnnAssign,ast.FunctionDef,ast.Expr,ast.Compare)))
                control=' ∧ '.join(gate_context(n,v))
                if isinstance(q,ast.Call):op=flat(q.func);tech='以此键向 '+op+' 请求值'
                elif isinstance(q,(ast.Assign,ast.AnnAssign)):
                    op=', '.join(flat(x) for x in (q.targets if isinstance(q,ast.Assign) else [q.target]));tech='登记到 '+op
                elif isinstance(q,ast.Return):tech='从 '+own+' 返回指标选择'
                elif isinstance(q,ast.Compare):tech='作为判别条件 '+flat(q)
                else:st=ROLE;tech='该函数的说明文字或输出标签'
            else:st=ROLE;own='源码注释';tech='原源行以注释/文本举例'
        else:
            name0=next((t.strip('# *') for t in reversed(ls[:a]) if t.lstrip().startswith('# ' ) or re.match(r'^#{2,6} ',t)),Path(p).stem);own=name0;tech='旧指南中的查询或解释示例，未附该 action 的实报'
        cat,unit,desc=fields.get(k,('—','—','该 GB110 目录查询未给出此完整拼写；用固定采集器、芯片目录和原报告单独确认。'))
        caution='实报要在同一 range/action 查看该后缀的存在性、实例数与单位。'
        if 'scoreboard' in k:caution+=' scoreboard 指依赖等待类别；不能由类别唯一反推出 DRAM 未命中或某一 shared bank。'
        if 'peak_sustained' in k:caution+=' 百分比保留 active/elapsed 与该 unit 的持续峰值分母。'
        if 'sector' in k:caution+=' 单位以原列为准；sector、request 和 instruction 各自计。'
        if 'not_selected' in k:caution+=' not_selected 表示可发射但未被调度。'
        sg=(k,own,tech,control);tg='metric-source-'+digest(repr(sg))[:14];ad=PG+'#'+tg
        xs[k].append((tg,own,tech,control,ref(rp,rv,p,a)))
        result.append((r['i'],st,ad,caution));proof.append((r['i'],rp,rv,p,bl,a,digest(ls[a-1]),k,own,tech,control,cat,unit,desc,ad))
    body='工具代码和旧指南可能在一个文件中同时包含目录、默认查询及诊断举例。下列单位来自 NCU 2025.4.1 对 GB110 的离线查询，不能据此填入另一 action 的值。生产版本和计数窗口仍沿对应原报告。'
    for k,vs in sorted(xs.items()):
        cat,unit,desc=fields.get(k,('未匹配','待查',''));body+='\n\n<details>\n<summary>'+k+'（'+html.escape(unit)+'）</summary>\n\n'+html.escape(cat+'，'+desc)+'\n\n| 调用者 | 此处怎样使用 | 分支 | 来源 |\n|---|---|---|---|'
        seen=set()
        for t,o,tech,ct,u in vs:
            if t in seen:continue
            seen.add(t);body+='\n| <a id="'+t+'"></a>'+code(o)+' | '+code(tech)+' | '+code(ct or '当前原段')+' | [源行]('+u+') |'
        body+='\n\n</details>'
    wiki_section(PG,'source-counter-version-and-use','源码里列出的 NCU 指标怎样和实际采集值对齐？',body)
    save(name,'member status primary reason',result);save('r16_a2_source_metric_proof.tsv.gz','member repo revision path blob line sha256 metric owner usage controls catalog_type catalog_unit catalog_description primary',proof);save('r16_a2_source_metric_query.tsv','reader chip requested_keys matched_keys stdout_sha256 stderr_sha256',[(subprocess.check_output([NCU,'--version'],text=True).splitlines()[-1],'gb110',len(keys),len(fields),digest(res.stdout),digest(res.stderr))]);print(len(rs),len(keys),len(fields))
if __name__=='__main__':run()
