"""Map every cited old source location to the final answer or its specific source-only role."""
from r17_b_compact import *
import sys
def run():
    base=archives();am={r['R16_primary']:r for r in tab(D/'r17_b_anchor_map.tsv.gz')}
    known={r['url']:r['proof'] for r in tab(D/'r17_b_source_recheck.tsv.gz')}
    reverse=defaultdict(set);unlinked=[];counts=Counter()
    def forward():
        for p,ls in sorted(base.items()):
            parent=p;fence=''
            for i,line in enumerate(ls,1):
                if line.startswith(('```','~~~')):
                    if fence and line.startswith(fence):fence=''
                    elif not fence:fence=line[:3]
                    continue
                if fence:continue
                ids=idre.findall(line)
                if ids and not line.lstrip().startswith('|'):parent=p+'#'+ids[0]
                urls=urlparts(line)
                if not urls:continue
                keys=[p+'#'+a for a in ids] if ids else [parent]
                for old in keys:
                    answer=am.get(old,{'role':'导航','R17_primary':p,'decision':'原页出处'})
                    for _,u in urls:
                        if u not in known:unlinked.append((p,i,u));continue
                        target=answer['R17_primary'];status=answer['role']
                        if target:reverse[(target,u)].add((p,i))
                        counts[status]+=1
                        yield (u,p,i,old,status,target,'本行各栏共享的来源上下文' if len(ids)>1 else '原段或原行出处',known[u])
    write('cited_source_edges.tsv.gz','source_url old_page old_line old_question role final_question attribution checked_source_class',forward())
    write('question_to_citations.tsv.gz','final_question url original_page_and_lines',((key,u,' | '.join(p+'@'+str(i) for p,i in sorted(v))) for (key,u),v in sorted(reverse.items())))
    write('text_only_urls.tsv.gz','old_page old_line non_rendered_spelling',sorted(set(unlinked)))
    write('citation_balance.tsv','role original_context_edges',sorted(counts.items()));print('original cited contexts',sum(counts.values()),'reverse pairs',len(reverse),'plain-text URL spellings',len(unlinked))
if __name__=='__main__':run()
