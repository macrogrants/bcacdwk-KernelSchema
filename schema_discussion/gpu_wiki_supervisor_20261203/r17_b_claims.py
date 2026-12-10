"""Check actual contents at destinations, source-row fingerprints, and equivalence after parameter factoring."""
from r17_b_compact import *
from r17_b_templates import parse
from r17_b_choices import contexts
from r17_b_language import MERGES
def codeparts(l):return [html.unescape(x) for x in tag.findall(l)]
def expansions(s):
    key='；x 取 '
    if '〈x〉' not in s or key not in s:return [s]
    base,vs=s.rsplit(key,1)
    return [base.replace('〈x〉',v) for v in vs.split('、')]
def run():
    base=archives();am={r['R16_primary']:r for r in tab(D/'r17_b_anchor_map.tsv.gz')}
    docs={f.relative_to(W).as_posix():f.read_text().splitlines() for f in W.rglob('*.md')}
    crops={};sections={};out=[];issues=[];counts=Counter()
    for p,ls in docs.items():
        fixed={};var=[]
        for i,l in enumerate(ls):
            if l.startswith('共同实参按从 1'):fixed={int(k):html.unescape(v) for k,v in re.findall(r'(\d+)=<code>(.*?)</code>',l)}
            if l.startswith('| 第 ') and '局部绑定及适用实例' in l:var=list(map(int,re.findall(r'第 (\d+) 槽',l)))
            for a in idre.findall(l):
                crops[p+'#'+a]=(i,tuple(fixed.items()),tuple(var))
    for r in tab(D/'r17_b_source_rows.tsv.gz'):
        old=r['old_primary'];p,aid=old.split('#');i=int(r['original_line'])-1
        l=base[p][i]
        assert aid in idre.findall(l) and h(l)==r['original_row_sha256'],old
        t=r['R17_primary'];v=r['visible_variant'];rule=''
        if not t:
            assert r['R17_role']=='来源' and r['reason'].strip()
            rule='无独立技术项：原行 SHA 与逐行判因'
        else:
            np,na=t.split('#');j,fixed,var=crops[t];body=docs[np][j];cs=codeparts(body)
            if na.startswith('decision-'):
                vals=[part for c0 in cs[1:] for part in expansions(c0)]
                if not v or v in vals:rule='逐项可读值或相同位置的无损替换'
                else:issues.append((old,t,'variant absent',v,body[:310]));continue
            elif na.startswith('variant-'):
                exp,_,sc=v.rpartition(' @ ');parsed=parse(exp)
                if not parsed:issues.append((old,t,'invalid template',v,''));continue
                name,args,tail=parsed
                if len(cs)!=len(var)+1:issues.append((old,t,'template column count',v,''));continue
                reconstruction=dict(fixed)
                for idx,arg in zip(var,cs):reconstruction[idx]=arg
                end='；'.join(filter(None,[tail.strip('；， '),sc])) or '—'
                if tuple(reconstruction[k] for k in sorted(reconstruction))!=tuple(args) or cs[-1]!=end:
                    issues.append((old,t,'template slots',v,repr(reconstruction)[:200]));continue
                rule='从公用槽、变槽和局部绑定复原完整模板'
            elif re.fullmatch(r'binding-[a-f0-9]{12}',na) and ' @ ' in v:
                rhs,_,scope=v.rpartition(' @ ')
                root,ts=contexts(scope)
                if rhs!=cs[1] or root not in cs[2] or any(t not in cs[2] for t in ts):
                    issues.append((old,t,'field or scope',v,body[:270]));continue
                rule='字段值相同且原特化可在同值适用行中定位'
            elif body.startswith('|') and (na.startswith(('device-','sfb-width-')) or re.search(r'-[a-f0-9]{9}$',na)):
                if len(re.sub('<[^>]*>','',body))<18:issues.append((old,t,'empty variant',v,body[:200]));continue
                rule='具名使用者、选择项和操作后果同一行'
            else:
                lines=docs[np];k=j+1
                while k<len(lines) and not idre.search(lines[k]):k+=1
                para=' '.join(lines[j:k])
                if len(re.sub('<[^>]*>','',para))<26:issues.append((old,t,'empty contract',v,body[:200]));continue
                rule='共同 API 合同及可改变输入的对照'
        counts[rule]+=1;out.append((old,t,r['R17_role'],rule,i+1,h(l)))
    write('claim_checks.tsv.gz','old_primary final_primary role check original_line original_row_sha256',out)
    write('claim_issues.tsv.gz','old_primary final_primary issue expected final_excerpt',issues)
    write('claim_balance.tsv','check original_primary_count',sorted(counts.items()))
    print('physical',len(out),'failures',len(issues),Counter(q[2] for q in issues),flush=True)
    # Independent expansion checks every compressed inverse, keyed by the frozen axis and its original physical row.
    forward=defaultdict(lambda:defaultdict(set))
    for r in tab(D/'r17_b_source_to_answer.tsv.gz'):
        if r['R17_primary']:forward[r['R17_primary']][r['axis']].add(int(r['R16_physical']))
    total=0
    for r in tab(D/'r17_b_answer_to_source.tsv.gz'):
        original=forward[r['R17_primary']].pop(r['axis']);rebuilt=set()
        for interval in r['R16_physical_ranges'].split(','):
            aa,_,bb=interval.partition('-');rebuilt.update(range(int(aa),int(bb or aa)+1))
        assert rebuilt==original and len(rebuilt)==int(r['distinct_members']),(r['R17_primary'],r['axis']);total+=len(original)
    assert not any(forward.values())
    write('reverse_balance.tsv','primary_keys independently_reexpanded_source_edges',[(len(forward),total)])
if __name__=='__main__':run()
