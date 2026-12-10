"""Restore the implementation identity for conditional type selections when a concrete declaration is named."""
import csv, html, re, collections, io
from pathlib import Path
W=Path.home()/'KernelSchema/gpu_wiki'
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
D=Path(__file__).parent
def values(cell):return [html.unescape(x).strip() for x in re.findall(r'<code>(.*?)</code>',cell)]
def names(cell):
    return [x.split('（')[0] for x in cell.split('；') if re.fullmatch(r'[\w:.~-]+(?:（[^（）]*）)?',x) and re.search(r'[A-Za-z]',x)]
index=collections.defaultdict(set)
for p in (W/'programming').rglob('*.md'):
    for line in p.read_text().splitlines():
        if not line.startswith('|') or '；否则选 ' not in line:continue
        cells=line.strip('| ').split(' | ')
        vs=values(cells[0])
        if not vs or len(cells)<2:continue
        op=vs[0].split('；在 ',1)[0]
        for term in values(cells[1]):
            m=re.match(r'若 (.*?) 选 (.*?)；否则选 ([^，；]+)',term)
            if not m:continue
            local=re.search(r' @ ([\w:.~-]+)(?=\s*\[|\s*$)',term)
            impl=[local[1]] if local else [n for c in cells[2:] for s in values(c) for n in names(s)]
            key=(op,m[1],m[2]+' / '+m[3])
            index[key].update(impl)
checked=[]
for p in sorted((P/'programming').rglob('*-predicates.tsv')):
    with p.open() as f:
        t=csv.DictReader(f,delimiter='\t');fields=list(t.fieldnames);rows=list(t)
    changed=False
    for i,r in enumerate(rows,2):
        if r['rule']!='真 / 假的类型':continue
        k=(r['operation'].rsplit(' · ',1)[-1],r['condition'],r['outcome'])
        impl=sorted(index.get(k,()))
        # A plain "@ implementation" belongs to the selector, never to a C++ typename.
        tail=re.search(r' @ ([\w:.~-]+)$',r['outcome'])
        if tail:
            impl=sorted(set(impl)|{tail[1]})
            r['outcome']=r['outcome'][:tail.start()]
        if not impl: continue
        r['implementation']=' / '.join(impl)
        changed=True
        checked.append([str(p.relative_to(P)),str(i),*k,' / '.join(impl)])
    if changed:
        with p.open('w') as f:
            w=csv.DictWriter(f,fields+['implementation'],delimiter='\t',lineterminator='\n')
            w.writeheader();w.writerows(rows)
        page=next(p.parent.glob(p.name[:6]+'-*.md'));s=page.read_text()
        phrase='谓词中的变量沿用所列接口或特化的参数名。'
        assert s.count(phrase)==1
        page.write_text(s.replace(phrase,'implementation 有值时给出声明该选择的实现。空格表示此表只给出了接口或字段和局部条件。'))
with (D/'opt05_b_type_context.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['table','line','field','condition','previous_result','implementation']);w.writerows(checked)
print(len(checked),'named conditional selections in',len({r[0] for r in checked}),'tables')
