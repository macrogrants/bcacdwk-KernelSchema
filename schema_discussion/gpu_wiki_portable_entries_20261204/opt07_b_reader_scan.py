"""Inventory URLs, private-source instructions and imports in all publication files."""
import ast
from collections import Counter
import csv
import json
from pathlib import Path
import re
import sys

wiki=Path(sys.argv[1])
out=Path(__file__).parent
patterns={
    'URL':r'https?://[^\s)\]<>]+',
    'private name':r'\b(?:AKA|ATH|Athanor|Atrex)\b|AKA[_-]experiment|atrex[-_]kernel',
    'clone or credentials':r'git\s+(?:clone|fetch|submodule)|git@|github\.com|gitlab|/home/|/Users/|~/|\$HOME|内网|登录|私有仓|兄弟仓',
    'unresolved original wording':r'see source for mixed-class exception or sharing|具体方向和变体见原 syntax|整数原表另核 TOPS|算法级比较回原输入|分别回原 wrapper 与构造|INT8 行按整数运算解读，见原行',
    'SDK or local source location':r'\bncu_report\b|ldgsts\.cu:\d+|include/cuda_occupancy.h|/opt/nvidia/[^\s\x27\x22]+|\$NCU_HOME',
    'permission or capture':r'权限|\.ncu-rep|\bAgate\b',
}
rx={k:re.compile(p,re.I) for k,p in patterns.items()}
suffix=Counter(); hits=Counter(); import_names={}; items=[]
for f in sorted(p for p in wiki.rglob('*') if p.is_file()):
    suffix[f.suffix]+=1
    text=f.read_text()
    if f.suffix=='.py':
        imports=set()
        for node in ast.walk(ast.parse(text)):
            if isinstance(node,ast.Import): imports.update(n.name.split('.')[0] for n in node.names)
            if isinstance(node,ast.ImportFrom): imports.add((node.module or '').split('.')[0])
        import_names[f.name]=sorted(imports)
    for i,line in enumerate(text.splitlines(),1):
        for name,pat in rx.items():
            for m in pat.finditer(line):
                hits[name]+=1
                items.append((name,str(f.relative_to(wiki)),i,m[0]))
with (out/'opt07_b_reader_hits.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['kind','path','line','match']); w.writerows(items)
extra={k:sorted(set(names)-sys.stdlib_module_names) for k,names in import_names.items()}
assert {k:v for k,v in extra.items() if v}=={'ncu_action.py':['ncu_report']}
assert not hits['clone or credentials'] and not hits['unresolved original wording']
print(json.dumps({'files_by_extension':suffix,'hits':hits,'imports':import_names},ensure_ascii=False,indent=2))
