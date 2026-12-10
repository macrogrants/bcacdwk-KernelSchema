"""Read fixed code only to adjudicate source eligibility separately from implementation language."""
import ast
import csv
import re
import subprocess
import gzip
from collections import Counter
from pathlib import Path
from r12_b_reports import D,emit,read
lock={x['repo']:x['rev'] for x in read('r11_a_repositories.tsv')}
root=Path.home()/'gpu_wiki_collect_20261203/h1/aka'/lock['.']
rs=read('r11_a_r10_resolution.tsv')
non_names={'actlize','hggc-samples','triton','triton-for-sail','tilelang','tvm','tvm-ffi','FlyDSL','aiter','composable_kernel','sailify','DeepGEMM-for-sail','FlashMLA-for-sail','flash-attention-for-sail','OpenCL-Headers','flash-linear-attention'}
def git(repo,*args):
    return subprocess.run(['git','-C',root/repo,*args],capture_output=True)
def language(path,src):
    if path.endswith('.py'):
        try: t=ast.parse(src)
        except SyntaxError:return 'Python'
        mods=set()
        for n in ast.walk(t):
            if isinstance(n,ast.Import):mods.update(a.name for a in n.names)
            elif isinstance(n,ast.ImportFrom) and n.module:
                mods.add(n.module);mods.update(n.module+'.'+a.name for a in n.names)
        if any(m=='cutlass.cute' or m.startswith(('cutlass.cute.','cutlass.cutlass_dsl')) for m in mods):return 'Python；实导入 CuTe DSL'
        if any(m.startswith('triton') for m in mods):return 'Python；Triton'
        if any(m.startswith('tilelang') for m in mods):return 'Python；TileLang'
        return 'Python'
    if path.endswith(('.hpp','.h','.cc','.cuh','.cpp','.cu')): return 'C/C++；CUDA 代码生成器' if '/cuda/codegen/' in '/'+path else 'C/C++；依该实现和编译前端'
    if path.lower().endswith(('.md','.rst','.txt')):return '文档'
    return Path(path).suffix or '其他'
def main():
    out=[]; cache={};order=sorted((s for s in lock if s!='.'),key=len,reverse=True)
    for n,x in enumerate(rs,2):
        if not x['disposition'].startswith('排除'):continue
        rev,rest=x['source'].split(':',1); full,num=rest.rsplit(':',1);rp=next((p for p in order if full.startswith(p+'/')),'.');path=full.removeprefix(rp+'/') if rp!='.' else full
        assert lock[rp]==rev
        if (rp,path) not in cache:
            blob=git(rp,'rev-parse',rev+':'+path).stdout.decode().strip();s=git(rp,'cat-file','blob',blob).stdout.decode(errors='replace');cache[rp,path]=(blob,s,language(path,s))
        blob,src,lang=cache[rp,path];line=src.splitlines()[int(num)-1].strip()
        kind='注释' if line.startswith(('# ','//','/*','*')) else '有效原行；操作或声明依上下文'
        if lang.startswith('Python；实导入 CuTe DSL') and 'WARP_SIZE' in line and kind!='注释':kind='常量赋值'
        out.append([n,x['id'],rp,rev,path,num,blob,lang,kind,'非目标来源或该路径已在方案排除', '编程材料排除；如有独立硬件／测法事实仍按原卡、许可证另评',x['primary']])
    emit('r12_b_exclusions.tsv','r11_resolution_line id source_owner rev path line blob implementation actual_line_role source_eligibility disposition existing_primary',out)
    # All non-target fixed repos, merged revisions share their Git objects, each repo position retains its origin.
    mixed=[]; rev_results={}; eligible=[(rp,v) for rp,v in lock.items() if rp.split('/')[-1] in non_names or rp.split('/')[-1].startswith('actlize_')]
    for rp,rev in eligible:
        if rev not in rev_results:
            cmd=git(rp,'grep','-Il','-E',r'(^|[[:space:]])(from|import)[[:space:]]+cutlass([.]|[[:space:]])',rev,'--','*.py')
            assert cmd.returncode in (0,1)
            entries=[]
            for hit in cmd.stdout.decode().splitlines():
                path=hit.split(':',1)[1];b=git(rp,'show',rev+':'+path).stdout
                if language(path,b.decode(errors='replace'))!='Python；实导入 CuTe DSL': continue
                entries.append((path,git(rp,'rev-parse',rev+':'+path).stdout.decode().strip()))
            rev_results[rev]=entries
        for pp,blob in rev_results[rev]:
            mixed.append([rp,rev,pp,blob,'Python；AST 实导入 CuTe DSL','非目标来源；编程正文排除','可追溯的证据属性。独立 CUDA/CUTLASS 来源须另立出处。'])
    emit('r12_b_mixed.tsv','source_owner rev path blob observed_implementation programming_eligibility scope',mixed)
    print('exclusions',len(out),'10-field subgroup',Counter((r[7],r[8]) for r in out if r[1] in {'CONST-'+str(i) for i in range(367,377)}),'repos/revisions/mixed',len(eligible),len(rev_results),len(mixed))
if __name__=='__main__':main()
