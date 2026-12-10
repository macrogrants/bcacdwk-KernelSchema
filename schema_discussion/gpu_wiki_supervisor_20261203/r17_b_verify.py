"""Render every page, verify published anchors and reverse each migrated R16 source relation."""
from r17_b_compact import *
from r17_b_language import MERGES
from html.parser import HTMLParser
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import urlsplit,unquote
from r17_b_navigation import visit
import mistune
class Parser(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])
def render(p):
    raw=(W/p).read_text();ob=Parser();ob.feed(mistune.create_markdown(escape=False,plugins=['table'])(raw));ob.close()
    return p,hashlib.sha256(raw.encode()).hexdigest(),len(raw.encode()),len(raw.splitlines()),ob.ids,ob.links
def owned(p):return p=='README.md' or p.startswith(('programming/','profile/'))
def verify():
    amap={r['R16_primary']:r for r in tab(D/'r17_b_anchor_map.tsv.gz')}
    paths=sorted(f.relative_to(W).as_posix() for f in W.rglob('*.md'));rendered={};graph=defaultdict(set);problems=[];pub=[];external=set();extcount=0
    with ProcessPoolExecutor(max_workers=4) as ex:
        for p,sha,bb,ll,ident,href in ex.map(render,paths):
            if len(ident)!=len(set(ident)) and owned(p):problems.append((p,'duplicate','|'.join(k for k,v in Counter(ident).items() if v>1)))
            rendered[p]=set(ident),href
            if owned(p):pub.append((p,sha,bb,ll,len(ident),len(href),sum(bool(urlsplit(u).netloc) for u in href)))
    for p,(ids,href) in rendered.items():
        for u in href:
            x=urlsplit(u)
            if x.netloc or x.scheme:
                if owned(p):external.add(u);extcount+=1
                continue
            dest=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(x.path))) if x.path else p
            if dest not in rendered or x.fragment and unquote(x.fragment) not in rendered[dest][0]:
                if owned(p) or owned(dest):problems.append((p,'link',u))
            else:graph[p].add(dest)
    reached=visit(graph)
    for p in set(paths)-reached:
        if owned(p):problems.append((p,'unreachable',''))
    for r in amap.values():
        d=r['R17_primary']
        if not d:continue
        p,_,a=d.partition('#')
        if p not in rendered or a and a not in rendered[p][0]:problems.append((r['R16_primary'],'map',d))
    for rr in tab(D/'r13_b_anchors.tsv'):
        p,a=rr['page'],rr['anchor']
        if owned(p) and a not in rendered.get(p,(set(),))[0]:problems.append((p,'R13',a))
    write('published.tsv','path sha256 bytes lines rendered_ids links external',pub)
    write('render_issues.tsv','page issue destination',sorted(set(problems)))
    write('render.tsv','whole_tree_pages root_reachable B_pages B_reachable B_bytes B_ids B_links B_external_occurrences B_external_unique issues',[(len(paths),len(reached),len(pub),sum(owned(p) for p in reached),sum(row[2] for row in pub),sum(row[4] for row in pub),sum(row[5] for row in pub),extcount,len(external),len(set(problems)))])
    print('render',len(pub),'pages',len(set(problems)),'problems',Counter(r[1] for r in problems),flush=True)
    indexed={r['url']:r for r in tab(D/'r16_b2_origin_checks.tsv.gz')}
    write('published_origins.tsv.gz','url proof object range source_lines',((u,indexed[u]['verification'],indexed[u]['object_id'],indexed[u]['validated_range'],indexed[u]['source_lines']) if u in indexed else (u,'新引用','','','') for u in sorted(external)))
    if problems:return
def ledgers():
    amap={r['R16_primary']:r for r in tab(D/'r17_b_anchor_map.tsv.gz')}
    axes=[
    ('H1','r16_b2_H1_combined.tsv.gz','member','reader_primary','status',['repo','source_revision','path','blob','line','input_table','physical']),
    ('历史区间','r16_b2_old_combined.tsv.gz','r13_line','primary','status',['path','start','end','digest']),
    ('历史字段','r16_b2_field_combined.tsv.gz','history_id original_field','destination','status',['record_blob','field_sha256']),
    ('R11 编程','r16_b2_full_programming.tsv.gz','table physical','primary','status',['table','physical','selector']),
    ('R11 Profile','r16_b2_full_profile.tsv.gz','table physical','primary','status',['table','physical','selector']),
    ('原实体','r16_a2_entity_final.tsv.gz','repo path first last','primary','status',['repo','revision','path','blob','first','last','source_sha256']),
    ('旧题头','r16_a2_heading_dispositions.tsv.gz','path line','primary','status',['path','blob','line','sha256']),
    ('围栏尾文','r16_a2_mixed_101.tsv','index','primary','status',['blob','path','line','source_sha256']),
    ('H3 原事实','r15_b_release_h3.tsv','physical source key','primary',None,['source','key','physical']),
    ('H3 新原件','r15_b_release_h3_delta.tsv','source file','primary',None,['source','commit','file','blob','sha256','compared_cells']),
    ('ATH 具名来源投影','r15_b_release_ath.tsv','uid','primary','grade',['uid','citation','stable_UID_alias','disposition']),
    ('Profile 661 单独签表','r16_a2_profile_signed.tsv.gz','table physical','primary','status',['original_key','path','blob','intervals']),
    ('11 个改输入校例','r16_b2_author_counterexamples.tsv','case','formal_primary','evidence_grade',['changed_input','verified_answer','proof_focussed_table']),
    ('候选','r16_scope_arbiter_accepted_candidates.tsv','candidate','primary','decision',['review','content_check','markdown_section_sha256'])]
    sumrows=[];reverse=defaultdict(lambda:defaultdict(list));unknown=[]
    def emit():
        for name,f,key,col,status,proof in axes:
            allcount=0;bcount=0;c=Counter();participants=Counter()
            for seq,r in enumerate(tab(D/f),start=2):
                allcount+=1;edges=[x.strip() for x in r[col].split('|') if owned(x.strip())];bcount+=bool(edges)
                for old in dict.fromkeys(edges):
                    if old not in amap and '#' in old:unknown.append((name,seq,old))
                    info=amap.get(old,{'R17_primary':MERGES.get(old,old),'role':'正文','decision':'既有页入口'})
                    new,role=info['R17_primary'],info['role']
                    c[role]+=1;participants[new]+=bool(new)
                    original=' / '.join(r[k] for k in key.split())
                    yield (name,f,seq,original,(r[status] if status else '原正文轴'),old,role,new,info['decision'],' | '.join(r[k] for k in proof))
                    if new:reverse[new][name].append(seq)
            sumrows.append((name,f,allcount,bcount,sum(c.values()),c['正文'],c['导航'],c['来源'],len([k for k in participants if k])))
    write('source_to_answer.tsv.gz','axis R16_table R16_physical source_key R16_status R16_primary R17_role R17_primary disposition frozen_source',emit())
    def ranges(vals):
        vals=sorted(set(vals));res=[];start=last=vals[0]
        for v in vals[1:]:
            if v==last+1:last=v;continue
            res.append(str(start) if start==last else f'{start}-{last}');start=last=v
        res.append(str(start) if start==last else f'{start}-{last}');return ','.join(res)
    write('answer_to_source.tsv.gz','R17_primary axis R16_physical_ranges distinct_members',((p,ax,ranges(v),len(set(v))) for p,gr in sorted(reverse.items()) for ax,v in sorted(gr.items())))
    write('axes.tsv','axis frozen_table frozen_rows B_member_rows B_edges reader_edges navigation_edges source_edges distinct_target',sumrows)
    write('ledger_issues.tsv','axis row old_answer',unknown)
    print('ledger',len(sumrows),'axes',len(reverse),'destinations','unmapped',len(unknown),flush=True)
if __name__=='__main__':
    import sys
    if sys.argv[1]=='render':verify()
    elif sys.argv[1]=='ledger':ledgers()
