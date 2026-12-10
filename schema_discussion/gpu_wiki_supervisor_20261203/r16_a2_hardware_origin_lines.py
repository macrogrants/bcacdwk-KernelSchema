"""Reconcile nonblank original hardware text with the actual signed card/measurement fields."""
from r16_a2_core import *
from urllib.parse import unquote
def main():
    docs={r['path']:r for r in rows('r16_scope_arbiter_old_446.tsv') if r['source_purpose'].startswith('20')}
    fieldidx=defaultdict(lambda:defaultdict(list));sections=defaultdict(list);files={}
    for p in [*W.glob('hardware/**/*.md'),*W.glob('microbench/**/*.md')]:
        rel=p.relative_to(W).as_posix();raw=p.read_text();files[rel]=raw;anch=''
        for li,l in enumerate(raw.splitlines(),1):
            ids=re.findall(r'<a id="([^"]+)"',l)
            if ids:anch=ids[-1]
            for src,first,last in re.findall(r'github.com/alibaba/atrex-kernel-agent/blob/'+OLD+r'/([^? )#]+?\.md)(?:\?plain=1)?#L(\d+)(?:-L(\d+))?',l):
                src=unquote(src)
                if src not in docs or not anch:continue
                a,b=int(first),int(last or first);fields=(rel+'#'+anch,l,li)
                for n in range(a,b+1):fieldidx[src][n].append(fields)
                sections[src].append((a,b,*fields))
    out=[];pending=[];counts=Counter()
    def numeric(s):return set(re.findall(r'(?<![A-Za-z_])\d+(?:\.\d+)?(?![A-Za-z_])',s.replace(',','')))
    for p,r in docs.items():
        bl,ls=original('@old',OLD,p);sec='';cur=0;regs=[];activef=False
        for i,l in enumerate(ls,1):
            if not l.strip():continue
            if re.match(r'^#{1,6} ',l):cur=i;sec=l.strip('# ')
            fence=l.strip().startswith(('```','~~~'))
            if fence:activef=not activef
            hit=fieldidx[p].get(i,[]);lead=l.strip();status='';why=''
            if hit:
                if any(l1.startswith('|') for _,l1,_ in hit) and lead.startswith('|'):
                    status='既有具名原列/章节';why='对齐原表头和原物理行；明确的数字与段的摘要分别计。'
                else:status='既有固定行段';why='正式页已在具名段逐条引用该范围，保留原作者/固定版本；是否另含数值以下方差集查。'
            elif fence or re.fullmatch(r'[-|:+= ]+',lead) or re.match(r'^#{1,6}\s',lead):
                status='结构或标题';why='保留本节的题目、表头或围栏，后续字段单判。'
            elif re.search(r'^(?:[-*]\s*)?(?:[\w *:.-]{0,35})?\[.+?\]\((?:https?://|[^)]*\.md)',lead) and not re.search(r'\d+(?:\.\d+)?\s*(?:TFLOP|KB|MB|GB/s|cycles|ns|GHz)',lead,re.I):
                status='参考或来源导航';why='指向固定原章的相关来源/主题。'
            else:status='剩余原文';why='需逐量与章内读者结论对证。'
            q=numeric(re.sub(r'\]\(.*?\)','',lead));actual_nums=set().union(*(numeric(t[1]) for t in hit)) if hit else set()
            if not hit or q-actual_nums:
                if status not in ('结构或标题','参考或来源导航'):
                    pending.append((p,bl,i,digest(l),sec,cur,lead,' | '.join(dict.fromkeys(a for a,_,_ in hit)),','.join(sorted(q-actual_nums))))
            out.append((p,bl,i,digest(l),cur,sec,status,' | '.join(dict.fromkeys(a for a,_,_ in hit)),why));counts[status]+=1
    assert len(out)==2290
    save('r16_a2_hardware_positions.tsv.gz','path blob physical_line sha256 section_line section status formal_target reason',out)
    save('r16_a2_hardware_lines_for_semantic_join.tsv.gz','path blob physical_line sha256 section section_line original earlier_primary numeric_difference',pending)
    print(counts,'original positions requiring independent comparison',len(pending))
if __name__=='__main__':main()
