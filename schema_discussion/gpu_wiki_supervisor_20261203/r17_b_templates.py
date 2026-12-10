"""Factor C++ instantiations by their actual argument positions; all observed argument tuples are preserved."""
from collections import defaultdict
import html,re
def parse(expr):
    from r17_b_compact import shorten
    pos=expr.find('<')
    if pos<1 or not re.fullmatch(r'[\w:]+',expr[:pos]):return
    depth=1;paren=0;start=pos+1;args=[]
    for i,ch in enumerate(expr[pos+1:],pos+1):
        if ch=='(':paren+=1
        elif ch==')':paren-=1
        if paren:continue
        if ch=='<':depth+=1
        elif ch=='>':
            depth-=1
            if depth==0:
                args.append(expr[start:i].strip())
                tail=expr[i+1:].strip('。.')
                if len(args)<3:return
                return expr[:pos],tuple(args),tail
        elif ch==',' and depth==1:args.append(expr[start:i].strip());start=i+1
    return
def emit(page,category,items,bound):
    from r17_b_compact import code,select_refs,h
    if category!='types':return [],items
    candidates=defaultdict(list);remainder=[]
    for z,r in items:
        p=parse(z[3])
        if not p:remainder.append((z,r));continue
        template,args,tail=p
        candidates[(z[2],template,len(args))].append((z,r,args,tail))
    output=[]
    for (who,template,n),group in sorted(candidates.items()):
        tuples={args for _,_,args,_ in group}
        common={i:group[0][2][i] for i in range(n) if len({v[i] for v in tuples})==1}
        span=sum(len(x) for x in common.values())*(len(tuples)-1)
        if len(tuples)<2 or len(common)==n or not common or span<95:
            remainder.extend((z,r) for z,r,_,_ in group);continue
        variable=[i for i in range(n) if i not in common]
        output+=['',f'#### {who} 取 {template.split("::")[-1]} 时哪些模板实参会变','',
                 '共同实参按从 1 起的模板位置列出。'+'，'.join(str(i+1)+'='+code(v) for i,v in common.items())+'。','',
                 '| '+ ' | '.join(['第 '+str(i+1)+' 槽' for i in variable]+['局部绑定及适用实例'])+' |','|'+'---|'*(len(variable)+1)]
        cells=defaultdict(list)
        for z,r,args,tail in group:
            k=tuple(args[i] for i in variable)+(tail.strip('；， '),z[4])
            cells[k].append((z,r))
        for k,values in sorted(cells.items()):
            aid='variant-'+h(page+'#'+who+template+repr(common)+str(n)+repr(k))[:12]
            val=list(k[:-2])+['；'.join(filter(None,k[-2:]))]
            output.append('| <a id="'+aid+'"></a>'+' | '.join(code(x) for x in val)+' |')
            for z,r in values:bound[r.page+'#'+r.anchor]=('正文',page+'#'+aid,'同一模板和字段按不变槽与变化槽分解；完整原元组可重建',z[3]+' @ '+z[4])
        output+=['','固定定义。'+select_refs([r for _,r,_,_ in group]),'']
    return output,remainder
