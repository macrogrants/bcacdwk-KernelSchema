"""Group a field's identical expression once and retain the observed contexts that distinguish outcomes."""
import re
from collections import defaultdict
def contexts(s):
    p,sep,t=s.partition(' [')
    tags=tuple(x.strip() for x in t.rstrip(']').split(', ') if x.strip())
    return p,tags
def summarize(zs):
    from r17_b_compact import select_refs
    group=defaultdict(set)
    for z,r in zs:
        stem,tags=contexts(z[4]);group[stem].update(tags)
    parts=[]
    for k,v in sorted(group.items()):
        if not k:continue
        parts.append(k+('（'+', '.join(sorted(v))+'）' if v else ''))
    return '；'.join(parts)
def emit(page,items,bound):
    from r17_b_compact import code,select_refs,h
    pairs=defaultdict(lambda:defaultdict(list))
    rest=[]
    for z,r in items:
        if r.family in {'choice','client-choice'}:
            pairs[z[2]][z[3]].append((z,r))
        else:rest.append((z,r))
    packed=[]
    for field,expressions in pairs.items():
        for rhs,zs in expressions.items():
            if len(zs)==1:rest.extend(zs);continue
            scope=summarize(zs)
            # Source-role distinction: identical selectors under the same validated source identity
            # are not separate architectural choices. Keep all different selectors at least once.
            packed.append((field,rhs,scope,zs))
    if not packed:return [],rest
    out=['','| 字段 | 固定实例的值或计算式 | 适用的实现或特化 |','|---|---|---|']
    for field,rhs,scope,zs in sorted(packed,key=lambda a:(a[0],a[1],a[2])):
        aid='binding-'+h(page+field+rhs+scope)[:12]
        out.append('| <a id="'+aid+'"></a>'+code(field)+' | '+code(rhs)+' | '+code(scope)+' |')
        for z,r in zs:bound[r.page+'#'+r.anchor]=('正文',page+'#'+aid,'实际字段与完整表达式相同；同值各特化并到同一行',rhs+' @ '+z[4])
    out+=['','[固定实例]('+next(u for _,_,_,zz in packed for _,r in zz for _,u in r.origins)+')','']
    return out,rest
