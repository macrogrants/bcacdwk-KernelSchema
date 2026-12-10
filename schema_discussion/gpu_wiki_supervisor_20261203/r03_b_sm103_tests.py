"""Read the fixed CUDA test declaration and its actual builders separately from its label."""
import csv, pathlib, re, subprocess
repo=pathlib.Path.home()/'atrex-kernel-agent/reference-projects/cutlass'
rev='e8ecfad75b44d1ad56264f5001d877e9e47fe080'
git=lambda *a:subprocess.check_output(['git','-C',str(repo),*a],text=True)
rows=[]
for line in git('ls-tree','-r',rev,'test/unit/gemm/device/').splitlines():
    meta,path=line.split('\t');blob=meta.split()[-1]
    if not pathlib.PurePosixPath(path).name.startswith('sm103_') or not path.endswith('.cu'):continue
    s=git('cat-file','blob',blob); ln=lambda pos:1+s.count('\n',0,pos)
    for test in re.finditer(r'^TEST\(([^,]+),\s*([^)]*)\)\s*\{(.*?)^\}',s,re.M|re.S):
        suite,name,b=test.groups()
        coll=re.search(r'using CollectiveMainloop\s*=.*?CollectiveBuilder<(.*?)>::CollectiveOp;',b,re.S)
        shapes=re.findall(r'cute::Shape<\s*cute::_([0-9]+),\s*cute::_([0-9]+),\s*(?:cute::_([0-9]+)|Int<([0-9]+)>)\s*>',coll[1]) if coll else []
        schedule=re.findall(r'cutlass::gemm::(Kernel\w+)',coll[1]) if coll else []
        sf=re.findall(r'cute::tuple<\s*(?:cutlass::)?([\w]+),\s*(?:cutlass::)?([\w]+)>',coll[1]) if coll else []
        runs=re.findall(r'(Test[A-Za-z]+)\s*<.*?>\s*\(([^)]*)\)',b,re.S)
        checks=re.findall(r'\b(EXPECT_[\w]+)\(([^)]*)\)',b)
        if not coll: raise ValueError((path,suite,name))
        pretty= lambda sh:'x'.join([sh[0],sh[1],sh[2] or sh[3]])
        rows.append([path,blob,ln(test.start()),ln(test.end()),suite,name,','.join(pretty(x) for x in shapes),','.join(schedule),','.join('/'.join(x) for x in sf),','.join(k+'('+v+')' for k,v in runs),','.join(k+'('+v+')' for k,v in checks),'CUTLASS_ARCH_MMA_SM103_SUPPORTED；已读源码；本次无测试执行记录'])
with pathlib.Path(__file__).with_name('r03_b_sm103_tests.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('path|blob|start|end|suite|declared_case_label|actual_mainloop_tile_and_cluster|mainloop_schedule|operand_and_scale|test_runner|assertion|evidence'.split('|'))
    w.writerows(rows)
print(len(rows),len({r[0] for r in rows}),sum(not r[6] for r in rows),sum(not r[7] for r in rows))
