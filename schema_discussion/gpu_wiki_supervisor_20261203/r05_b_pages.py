"""Attach original section interpretations and exact row-level navigation to five mixed-role sources."""
from r05_b_cells import *
from r05_b_input import page
from collections import defaultdict
import shlex
def mode(key,n):
    if key.endswith('gap_spec.md'):return '测试设计/前期基线；实测另查 cell'
    if key.endswith('cross_ref.md'):return '来源与口径映射'
    if key.endswith('reconcile_report.md'):return '作者回源复测/比较裁定' if n<113 or n==226 or n==323 else '数据迁移、模型或回归'
    if key.endswith('gap_spec_v2.md'):
        if n<186 or 327<=n<408:return '规格及拟取观察量'
        if n in (314,592,748,904):return '运行门禁；只留定位'
        if n in (303,582,738,924):return '阻塞、可观测边界或未完成配置'
        return '有量化结果的复盘'
    return '联合测量的实测汇总' if n>=72 else '测法、轴和计划'
def main():
    note={};k=None
    for ln in (D/'r05_b_page_notes.txt').read_text().splitlines():
        if ln.startswith('['):k=ln[1:-1];note[k]={};continue
        n,s=ln.split('|',1);note[k][int(n)]=s
    raw=read('r04_b_page_coverage.tsv')+read('r04_b_sweep_page.tsv');ret=[];sections=[];foot=[]
    for k,notes in note.items():
        d,body=page(k);ls=body.splitlines();heads=[i for i,l in enumerate(ls,1) if re.match('^#{1,6} ',l)]
        assert set(heads)==set(notes),(k,set(heads)^set(notes))
        source=d['citation'].split('@')[-1].rsplit(':',1)[0]
        for j,n in enumerate(heads):
            sections.append([k,n,heads[j+1]-1 if j+1<len(heads) else len(ls),source+':'+str(n),mode(k,n),notes[n]])
        for v in [x for x in raw if x['page_id']==k]:
            i=int(v['claim_line']);n=int(v['section_line']);txt=ls[i-1];sec=mode(k,n)
            families=sorted(set(re.findall(r'\b([a-z0-9_]+)\.jsonl\b',txt)))
            refs=sorted(set(re.findall(r'\bM\d{3}\b',txt)))
            if k.endswith('cross_ref.md') and i in range(24,47):
                # Lines not listing filename in other columns still retain the exact source locator.
                pass
            role=v['role']
            if role in ('table-divider','divider','code-delimiter'):decision='排版'
            elif role=='code-line':decision='实现或运行上下文；回引原行'
            elif '门禁' in sec:decision='运行环境日志，仅定位'
            elif role=='section':decision='章主行'
            elif '设计' in sec or '拟取' in sec:decision='测法/预期，对照后续结果'
            elif '迁移' in sec:decision='模型/实施/历史验证，同一观察回引'
            else:decision='归入章事实；逐行定位'
            if k.endswith('reconcile_report.md') and (m:=re.match(r'\*\*C(\d+)\.',txt)):
                refs.append('C'+m[1])
            cellids=list(dict.fromkeys(re.findall(r'\bc:([a-z_]+/[a-f0-9]{8})',txt)))
            ret.append([k,i,source+':'+str(i),n,role,decision,','.join(families),','.join(refs),','.join(cellids),'r05_b_page_sections.tsv#'+k+'@'+str(n)])
    emit('page_sections',['id','claim_start','claim_end','source_coordinate','evidence_class','engineering_fact'],sections)
    emit('page_routes',['id','claim_line','source_coordinate','parent_section','line_type','disposition','named_families','crossref_markers','cell_coordinates','primary_section'],ret)
    rows=[]
    for recipe in ('attention','elementwise','gemm','reduction'):
        d=ask('recipe',recipe);checked=ask('recipe',recipe,'--check')
        plan=d['plan']
        for i,step in enumerate(plan,1):
            assert isinstance(step,str)
            # Documented plan provides either one command or a list.
            commands=[r['public_command'] for r in read('r04_b_recipes.tsv') if r['recipe']==recipe and r['step']==str(i)]
            kinds=','.join(sorted({shlex.split(c)[0] for c in commands}))
            purpose='；'.join(s for c in commands for t,s in [('smem','核共享内存容量或端口'),('tma','核异步搬运约束'),('mma','核矩阵形状与操作数供给'),('latency','核延迟测法'),('ridge','求对应层级计算/带宽分界'),('bandwidth','核带宽单位和层级'),('mbar','核 barrier 完成语义'),('warp','核 warp 划分或规约'),('scale','核窄精度 scale 及布局')] if t in c.lower())
            if not purpose:purpose='回查 '+kinds+' 对应的 '+', '.join(shlex.split(c)[1] for c in commands if len(shlex.split(c))>1)
            rows.append([recipe,i,js(commands),purpose,'plan[] string',js(checked['check']),'recipe '+recipe+'/plan/'+str(i-1),'导航，具体观测引精确原子'])
    emit('recipes',['task','step','documented_commands','engineering_use','present_step_keys','check_status','locator','role'],rows)
if __name__=='__main__':main()
