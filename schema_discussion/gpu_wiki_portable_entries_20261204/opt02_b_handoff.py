"""Produce directory navigation prototypes, comparable timing cells and independent coordinate checks."""
from collections import Counter,defaultdict
import csv,gzip,hashlib,html,io,json,posixpath,re,subprocess
from pathlib import Path
from opt02_b_build import D,ROOT,REV,table


def read(name):
    return list(csv.DictReader((D/name).open(),delimiter='\t'))

def clean(t):
    return html.unescape(re.sub(r'<[^>]+>', '',t)).strip()

def cells():
    name="programming/cuda-cpp/operator-timing-comparisons.md"
    body=subprocess.check_output(['git','show',f'{REV}:gpu_wiki/{name}'],cwd=ROOT,text=True)
    rows=[]; tags=[]; operator=None; headers=None
    for line in body.splitlines():
        if line.startswith('## '):
            operator=line[3:].strip(); headers=None
        if line.startswith('| 实现（ms）'):
            headers=[clean(x) for x in line.strip(' |').split('|')][1:]
        elif line.startswith('| ') and headers and '<a id="leet-' in line:
            values=line.strip(' |').split('|')
            assert len(values)==1+len(headers),line
            for shape,v in zip(headers,values[1:]):
                match=re.search(r'<a id="(leet-[^"]+)">',v)
                text=clean(v)
                if not match:
                    assert text=='—',text
                else:
                    numeric=re.fullmatch(r'(\d+(?:\.\d+)?)(?: (✓|失败)|；keep=(\d+))?',text)
                    assert numeric,(operator,text)
                    tags.append(match[1])
                if operator in ('dot-product','reduce','rms-norm','layer-norm','softmax'):
                    n=50027
                elif operator in ('hgemv','sgemv','ws-hgemm','mat-transpose','nms','rope','embedding'):
                    n=50028
                else:n=50026
                rows.append([f'E{n}',operator,clean(values[0]),shape,numeric[1] if match else '', 'reported' if match else 'unreported', numeric[2] or '' if match else '', numeric[3] or '' if match else '',match[1] if match else ''])
    assert len(set(tags))==len(tags)==len(re.findall(r'<a id="leet-',body))
    table(D/'opt02_b_leet_cells.tsv.gz',['entry','operator','variant','shape','mean_ms','status','original_check','keep','old_cell'],rows,True)
    return dict(Counter(x[5] for x in rows)),dict(Counter(x[0] for x in rows))

def nav(entries,assets):
    members={x['path']:x for x in entries}
    examples={x['path']:x for x in assets}
    dirs=set()
    for f in list(members)+list(examples):
        pp=Path(f).parent
        while str(pp)!='.':
            dirs.add(str(pp));pp=pp.parent
    rows=[(p,'entry') for p in members]+[(p,'example' if p.startswith('examples/') else 'data') for p in examples]
    rows+=[(p+'/README.md','readme') for p in dirs]+[('README.md','readme')]
    table(D/'opt02_b_tree.tsv',['path','kind'],sorted(rows))
    # Each section below is a physical README prototype. The root and examples/ are joined with A.
    profiles={
        '2025.4.0.0':'B300 SXM6 AC：BF16、LDGSTS/TMA、UMMA 同 action，报告与重放。',
        '2025.4.1.0':'L20D/SM103：范围名、五窗中位、缺失计数。',
        '2026.1.1.0':'B300：七套 500 个 case，active.max 与实际 ordinal。',
        '2025.1.1.0':'H100 PCIe：同一 launch、缺失字段、实际 stall 名。'}
    desc={
        'profile':'Nsight Compute 报告、采集和离线算例，按卡型和实际采集版本。','nsight-compute':'按报告中设备架构、采集器版本、range/action 选择。',
        'nvidia-sm103':'B300 SXM6 AC、L20D 或 CycleScope 数据，以采集身份选版本。','nvidia-sm90':'H100 PCIe CC9.0，采集器版本见下级。',
        'programming':'CUDA C++ 、CuTe C++、CuTe DSL、PTX 与 SASS。','cuda-cpp':'CUDA C++：张量 ABI、路由舍入、启动、通信与正确性。',
        'cute-cpp':'CuTe C++：布局、warp MMA 操作数、mainloop、epilogue。','cute-dsl':'CuTe DSL：Python JIT、视图、同步、算子参考。',
        'ptx':'PTX：完整 target、操作数、屏障协议与汇编接受矩阵。','sass':'SASS：同 cubin 函数偏移、报告绝对 PC 与指令模型。',
        'examples':'标准库人工算例和可选工具链静态例。','operators':'FMHA 和 MoE 的小输入、自验输出和舍入顺序。','profiling':'单 action 指标、五窗求和和 PC 关联。','layout':'人工 scale 映射、物理容量与地址。','disassembly':'从完整 PTX 用标准 CUDA 工具生成 cubin/反汇编，按函数查相对 PC。'}
    desc.update(profiles)
    pages=[]
    for parent in ['.']+sorted(dirs):
        heading='README.md' if parent=='.' else parent+'/README.md'
        pages.extend(['## '+heading,'','| 编号或范围 | 主题 | 读者问题、关键词及适用条件 | 入口 |','|---|---|---|---|'])
        for sub in sorted(p for p in dirs if str(Path(p).parent)==parent):
            nm=Path(sub).name
            ids=[r['id'] for r in entries if r['path'].startswith(sub+'/')]
            links=[eid for r in assets if r['path'].startswith(sub+'/') for eid in r['entry_ids'].split()]
            allids=sorted(set(ids+links))
            span=allids[0] if len(allids)==1 else allids[0]+'…'+allids[-1]
            pages.append(f'| {span} | {nm} | {desc[nm]} | [{nm}]({nm}/README.md) |')
        for f,r in sorted(members.items()):
            pp=Path(f)
            if str(pp.parent)==parent:
                pages.append(f"| {r['id']} | {r['title']} | {r['question']} {r['keywords']}。{r['conditions']} | [正文]({pp.name}) |")
        for f,r in sorted(examples.items()):
            pp=Path(f)
            if str(pp.parent)==parent:
                pages.append(f"| {r['entry_ids']} | {pp.name} | {r['question']} {r['keywords']}。{r['conditions']} | [文件]({pp.name}) |")
        pages.append('')
    (D/'opt02_b_tree.md').write_text('# B 端逐层索引样张\n\n每段的相对链接以所标 README 的物理目录为基准。根和 examples 的 A 侧行由主管合并。实发时示例表再加可执行命令、输入及实测输出。\n\n'+'\n'.join(pages))

def main():
    srcs=read('opt01_a_inventory.tsv')
    inv=[x for x in srcs if x['path'].startswith(('profile/','programming/'))]
    entries,assets=read('opt02_b_entries.tsv'),read('opt02_b_assets.tsv')
    nav(entries,assets)
    status,counts=cells()
    reader=csv.DictReader(gzip.open(D/'opt02_b_mapping.tsv.gz','rt'),delimiter='\t')
    ledger={(r['old_path'],r['old_fragment']):r for r in reader}
    expected=set()
    for r in inv:
        t=subprocess.check_output(['git','show',f"{REV}:gpu_wiki/{r['path']}"],cwd=ROOT,text=True)
        expected.add((r['path'],''))
        expected.update((r['path'],frag) for frag in re.findall(r'<a\s+(?:id|name)="([^"]+)"',t))
    assert expected == set(ledger)
    destinations={x['path'] for x in entries}
    assert all(r['new_path'] in destinations if r['action']!='remove' else (not r['new_path'] and not r['new_fragment'] and r['reason']) for r in ledger.values())
    assert all(re.fullmatch(r'E[4-9][0-9]{4}-[a-z0-9]+(?:-[a-z0-9]+)*\.md',Path(p).name) for p in destinations)
    sections=read('opt02_b_sections.tsv')
    assert {(r['new_path'], r['new_fragment']) for r in ledger.values() if r['action']=='section'} == {(r['path'],r['fragment']) for r in sections}
    for r in ledger.values():
        if r['old_fragment'] and '/2026.1.1.0/' in r['old_path']:
            assert r['new_fragment']==r['old_fragment']
    cross=[]
    other=csv.DictReader(gzip.open(D/'opt02_a_mapping.tsv.gz','rt'),delimiter='\t')
    combined=dict(ledger)
    for row in other:
        pair=(row['old_path'],row['old_fragment'])
        assert pair not in combined
        combined[pair]=row
    assert len(combined)==340+70506
    edges=ROOT/'schema_discussion/gpu_wiki_supervisor_20261203/self_containment_audit_20261204/a_all_local_routes.tsv'
    for link in csv.DictReader(edges.open(),delimiter='\t'):
        dest=link['resolved_wiki_relative'];frag=link['fragment'];src=link['source_page']
        if (dest,frag) in combined and ((combined[dest,frag]['action']=='remove' and (dest,frag) in ledger) or src.startswith(('profile/','programming/'))!=dest.startswith(('profile/','programming/'))):
            r=combined[dest,frag]
            cross.append([src,link['source_lines'],link['rendered_count'],dest,frag,r['action'],r['new_path'],r['new_fragment']])
    table(D/'opt02_b_crosslinks.tsv',['source','source_lines','rendered_occurrences','old_target','old_fragment','action','new_path','new_fragment'],cross)
    report={'entries':len(entries),'old_pages':len(inv),'old_fragments':len(expected)-len(inv),'actions':dict(Counter(r['action'] for r in ledger.values())),'distinct_new_sections':len(sections),'cycle_cases':sum('/2026.1.1.0/' in k and bool(f) for k,f in expected),'leet_cells':status,'leet_by_entry':counts,'assets':len(assets),'boundary_and_removed_link_pairs':len(cross),'boundary_and_removed_link_occurrences':sum(int(r[2]) for r in cross),'removed_target_link_occurrences':sum(int(r[2]) for r in cross if r[5]=='remove'), 'a_to_b_rendered':sum(int(r[2]) for r in cross if not r[0].startswith(('profile/','programming/')) and r[3].startswith(('profile/','programming/'))), 'b_to_a_rendered':sum(int(r[2]) for r in cross if r[0].startswith(('profile/','programming/')) and not r[3].startswith(('profile/','programming/')))}
    (D/'opt02_b_checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(report)
if __name__=='__main__':
    main()
