from r16_a2_core import *
from r16_a2_db import DB
from r16_b2_guard import condition,question,category,simplify_owner
import sqlite3,html
def ce(s):return '<code>'+html.escape(s).replace('|','&#124;')+'</code>'
def main():
    c=sqlite3.connect('file:'+str(DB)+'?mode=ro&immutable=1',uri=True);c.row_factory=sqlite3.Row
    sql="""select h.*,s.a,s.b,s.statement,s.before,s.control,s.lexical_guard,s.test,u.a ua,u.b ub,u.bodyhash,u.kind as unit_kind,src.raw
           from h join sites s using(i) join units u using(uid) join sources src on h.repo=src.repo and h.path=src.path and h.blob=src.blob 
           where h.kind='compile assertion' order by h.repo,h.path,h.lo"""
    groups=defaultdict(list);slices=defaultdict(dict);members=[];reject=[]
    for r in c.execute(sql):
        if r['test'] or r['path'].startswith(('test/','tests/')) or '/test/' in r['path']:continue
        ls=r['raw'].splitlines();span='\n'.join(ls[r['a']-1:r['b']]);e=condition(span)
        if not e:continue
        macro,ex,diag=e
        if len(ex)>1000 or not ex or 'dependent_false' in ex or 'dependent_false' in r['control']:continue
        why=question(ex);cat=category(ex)
        if not why or r['before'].strip() in ('','<translation-unit>') or len(r['control'])>650:continue
        if any(len(v)>500 for v in (r['before'],r['lexical_guard'])):continue
        if r['unit_kind'] not in ('class_specifier','struct_specifier','function_definition','lambda_expression'):continue
        where=simplify_owner(r['before']) or r['scope'] or Path(r['path']).name
        iscute=('cutlass/' in r['path'] or 'cute/' in r['path'] or 'cute::' in span or 'cutlass::' in span or any('cute/' in l or 'cutlass/' in l for l in ls[:100]))
        pg=('programming/cute-cpp/diagnosing-instantiation-errors.md' if iscute else 'programming/cuda-cpp/sm-specific-library-preconditions.md')
        # Check split contexts against each parent-locked family, never use a matching expression from another revision as a substitute.
        key=(pg,cat,r['repo'],r['blob'],r['bodyhash'],r['before'],r['lexical_guard'],r['control'],ex,diag)
        tag='client-guard-'+digest(repr(key))[:14];adr=pg+'#'+tag
        if tag not in slices[pg]:
            stage='；预处理 '+ce(r['lexical_guard']) if r['lexical_guard'] else ''
            branch='；路径 '+ce(r['control']) if r['control'] else ''
            row='| <a id="'+tag+'"></a>'+ce(where)+stage+branch+' | '+ce(ex)+' | '+why+(' '+ce(diag) if diag and len(diag)<230 else '')+' | ['+r['repo'].rsplit('/',1)[-1]+' / '+Path(r['path']).name+']('+ref(r['repo'],r['revision'],r['path'],r['a'],r['b'])+') |'
            slices[pg][tag]=(cat,row)
        members.append((r['i'],READ,adr,r['repo'],r['revision'],r['path'],r['blob'],r['a'],r['b'],digest(span),r['before'],r['control'],r['lexical_guard'],ex,diag,r['bodyhash'],why))
    for pg,lookup in slices.items():
        bucket=defaultdict(list)
        for tag,(cat,row) in lookup.items():bucket[cat].append(row)
        guide='先定位诊断栈的模板或函数与它的第一个失败条件，再改变一个实际参数复验。地址空间、位宽、对齐、tile 整除和 CTA/group 参与数是独立限制。比如若要求 K%32==0，则 K=64 仅通过这一项、K=65 触发该项；若另有 A 的地址至少 16 B 对齐，K=64 也不能代替地址检查。各表保留原分支与父修订；出现未实例化路径的源码不能推出本机已运行。'
        for cat,rs in sorted(bucket.items()):
            guide+='\n\n<details>\n<summary>'+cat+'（'+str(len(rs))+' 种原条件）</summary>\n\n| 被实例化的接口与守卫 | 必要谓词 | 判读 | 具体出处 |\n|---|---|---|---|\n'+'\n'.join(rs)+'\n\n</details>'
        wiki_section(pg,'client-templated-conditions','如何从实际失败的模板条件回到对应的配置？',guide)
    save('r16_a2_cpp_guard_members.tsv.gz','member status primary repo revision path blob lo hi span_sha256 owner branch preprocessor expression diagnostic owner_sha256 reason',members)
    print('actual assertion positions',len(members),'distinct rows',sum(map(len,slices.values())))
if __name__=='__main__':main()
