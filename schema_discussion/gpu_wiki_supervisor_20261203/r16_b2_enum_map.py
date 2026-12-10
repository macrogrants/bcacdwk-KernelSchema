from r16_b2_core import *
from r16_b2_progress import settled
from r16_b2_generator_replay import BASE
from r16_b2_collective import outpage
from r16_b2_guard import htmlcode
from r09_b_common import rows as selectrows
import ast
pg='programming/cuda-cpp/sm103-schedule-tags.md'
def run():
    c=sql();done=settled();subtree={};runs={}
    for s in records('r16_b2_generator_runs.tsv'):
        if s['run']!='all':continue
        for rp,p,bl in json.loads(s['parent_records']):subtree[rp]=s['source_tree']
    locs=defaultdict(list);mappings=defaultdict(lambda:defaultdict(list));controls=[]
    child="""import json,enum,sys;from cutlass_library import library as l
out=[]
for name,val in vars(l).items():
 if isinstance(val,dict):
  for key,v in val.items():
   if isinstance(key,enum.Enum) and ('103' in str(key.name) or '103' in str(v)):
    out.append([name,type(key).__name__+'.'+key.name,str(key.value),v if isinstance(v,(str,int)) else str(v)])
print(json.dumps(out))"""
    for tr in set(subtree.values()):
        root=BASE/tr;env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(root/'python')};data0=subprocess.check_output([__import__('sys').executable,'-B','-c',child],cwd=root,env=env,text=True)
        entries=json.loads(data0);runs[tr]={(n,k):(v,ordinal) for n,k,ordinal,v in entries};controls.extend((tr,n,k,ordinal,v) for n,k,ordinal,v in entries)
    direct={r['R3_target_row']:i for i,r in selectrows('r11_a_targets.tsv.gz')};r11_pending={(z['table'],z['physical']) for z in records('r16_b2_R11_input.tsv.gz')};out=[];r11=[]
    for r in c.execute("select * from corpus where path='python/cutlass_library/library.py' and kind='' order by repo,blob"):
        if r['i'] in done:continue
        repo=r['repo'];rv=r['revision'];bl=r['blob'];ls=lines(repo,bl);n=int(r['lo']);st=ls[n-1];t=ast.parse('\n'.join(ls));f=None
        for node in t.body:
            if not isinstance(node,ast.Assign) or not isinstance(node.value,ast.Dict) or not node.lineno<=n<=node.end_lineno:continue
            for k,v in zip(node.value.keys,node.value.values):
                if k and k.lineno<=n<=v.end_lineno:
                    what=ast.unparse(node.targets[0]);name=ast.unparse(k);v0=ast.literal_eval(v) if isinstance(v,ast.Constant) else ast.unparse(v);f=what,name,v0;break
            if f:break
        if not f:continue
        what,name,v=f;value=runs[subtree[repo]].get((what,name))
        if value is None or v!=value[0]:continue
        key=name,what,v;locs[key].append((r,n,value[1]));mappings[name][what].append((v,r['repo'],r['revision'],r['path'],n))
    rows0=['| Python 枚举键 | 映射字段与实际返回 | 定版源例 |','|---|---|---|']
    for name,fields in sorted(mappings.items()):
        tag='tag-'+hash_text(name)[:10];dest=pg+'#'+tag;data=[];refs=[]
        for field,vals in sorted(fields.items()):
            every=sorted({str(v[0]) for v in vals});data.append(htmlcode(field)+' → '+', '.join(map(htmlcode,every)));v,rp,rv,p,n=vals[0];refs.append('[L'+str(n)+']('+url(rp,rv,p,n,n)+')')
            for val in every:
                for r,ln,index in locs[name,field,val]:
                    out.append((r['i'],ROLE,dest,r['repo'],r['revision'],r['path'],r['blob'],ln,subtree[r['repo']],name,index,field,val,'原枚举键在该固定源树实际导入相应映射后取得该字符串/后缀；它是生成器选择资料，不给出设备运行结果。'))
                    key=('r11_a_targets.tsv.gz',str(direct.get(str(r['pos']),' ')))
                    if key in r11_pending:r11.append((*key,'catalog',dest,'R3 与 R11 使用同一映射键、固定源码及真实导入结果；只证明工具映射。'))
        rows0.append('| <a id="'+tag+'"></a>'+htmlcode(name)+' | '+'；'.join(data)+' | '+' · '.join(refs)+' |')
    outpage(pg,'SM103 的生成枚举、C++ schedule 和名称后缀怎样对上','Python 枚举的整数身份、KernelScheduleTag 生成的 C++ 类型、KernelScheduleSuffixes 附到 procedural name 的片段是不同量。将同一个原键分别查表，区分 1/2 SM、VS16/VS32、TMA prefetch 和指针数组。具名映射不是该设备已经执行过的证明。','[实际生成候选与过滤](cutlass-library-registration.md) · [GPU Wiki](../../README.md#by-problem)\n\n'+'\n'.join(rows0))
    patch('programming/cuda-cpp/target-selection.md',[('r16-sm103-name-maps','### 枚举名和实际 C++ schedule 是否相同\n\n用同一版 Python 模块的实际键分别读取 type tag 与 procedural-name 后缀，避免从字符串中的 32 推断 SM 数。 [固定键与运行导入结果](sm103-schedule-tags.md)')])
    dump('r16_b2_enum_import.tsv','source_tree mapping native_enum ordinal actual_value',controls)
    dump('r16_b2_enum_members.tsv.gz','member status primary repo revision path blob line package_tree enum actual_ordinal mapping actual_value reason',out);dump('r16_b2_R11_enum.tsv.gz','table physical status primary reason',r11);print(len(out),len(r11),len(mappings),len(controls))
if __name__=='__main__':run()
