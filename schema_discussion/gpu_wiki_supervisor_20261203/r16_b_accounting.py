from r16_b_common import *
from r16_b_release import READ,ROLE,UNK,OUT,OPEN
def run():
    delta={r['member']:r for r in records('r16_b_members_delta.tsv.gz')};pending=defaultdict(list);reverse=defaultdict(list);select=defaultdict(list);selected={}
    for r in records('r15_b_release_selector_dependencies.tsv.gz'):
        select[r['R3_member']].append((r['R11_table'],r['physical']))
    grouped=defaultdict(list);revs=roots();coords={r['member']:r for r in records('r16_b_special_source_coordinates.tsv.gz')} if (D/'r16_b_special_source_coordinates.tsv.gz').exists() else {}
    def complete():
        for r in records('r15_b_release_members.tsv.gz'):
            i=r['member'];st=r['editorial_state'];p=r['real_primary'];why=r['reason'];wit='r15_b_release_members.tsv.gz';tab=r['underlying_table'];loc=r['code_line'];source=r['path'];repo=r['repo'];bl=r['blob'];d=delta.get(i)
            if d:st=d['status'];p=d['primary'];wit=d['concrete_source_ledger'];why=d['verified_semantics']
            rev=revs.get(repo,'');object_kind='blob'
            if i in coords:
                z=coords[i];repo,rev,source,bl,loc,object_kind=(z[k] for k in ('repo','commit','path','blob','line_interval_or_JSON_pointer','object_kind'))
            for t in select.get(i,()):grouped[t].append((st,p,int(i)))
            if st==UNK:
                pa=source
                for marker in ('include/cutlass/','include/cute/','test/unit/','examples/python/CuTeDSL/','libcudacxx/test/','libcudacxx/include/','thrust/testing/'):
                    if marker in pa:pa=marker+pa.split(marker,1)[1];break
                component='/'.join(pa.split('/')[:4]) if pa else tab
                if (not pa or not repo):
                    component=tab;repo=repo or '原专表按坐标恢复'
                key=repo,component,r['source_feature'];pending[key].append((i,source,bl,loc,r['physical'],r['exception_or_action']))
            if st==READ and p:
                for dest in p.split('|'):reverse[(dest.strip(),tab,wit)].append(int(r['physical']))
            yield (i,tab,r['physical'],repo,rev,source,bl,object_kind,loc,st,p,wit,why)
    dump('r16_b_h1.tsv.gz','member input_table physical repo source_revision path blob object_kind line status reader_primary witness decision',complete())
    from r13_b_catalog import unpack
    def compressed(nums):
        nums=sorted(set(nums));out=[]
        for n in nums:
            if out and out[-1][-1]+1==n:out[-1][1]=n
            else:out.append([n,n])
        return ','.join(str(a) if a==b else f'{a}-{b}' for a,b in out)
    dump('r16_b_source_tasks.tsv.gz','repo component original_question pending_positions member_intervals first_path first_blob first_line first_table_line question_to_check',((repo,comp,k,len(v),compressed(int(x[0]) for x in v),*v[0][1:]) for (repo,comp,k),v in sorted(pending.items())))
    dump('r16_b_reader_to_sources.tsv.gz','reader_primary original_table supporting_ledger physical_ranges',((k,t,w,compressed(v)) for (k,t,w),v in sorted(reverse.items())))
    allq=list(records('r15_b_release_selected_sources.tsv.gz'));stats=Counter();sw=[]
    for z in allq:
        t=(z['table'],z['physical']);orig=z['state'];st=orig;d=z['reader_primary'];reason=z['decision']
        if st=='pending' and t in grouped and all(x[0] in (ROLE,READ) and x[1] for x in grouped[t]):
            answers=grouped[t];d=' | '.join(dict.fromkeys(a[1] for a in answers));st='read' if all(a[0]==READ for a in answers) else 'catalog';reason='该选题所有物理行的完整位置、角色和操作均在 R15 精确依赖表匹配；承接 R16 独立原义证明'
        if orig!=st:sw.append((*t,z['selector'],orig,st,d,reason,compressed(a[2] for a in grouped[t])))
        stats[st]+=1
    dump('r16_b_programming_projection.tsv.gz','source_table physical selector old_state new_state primary basis exact_members',sw)
    pf={ (r['table'],r['physical']):r for r in records('r16_b_profile_review.tsv')};pfstats=Counter()
    for z in records('r15_b_release_profile_sources.tsv.gz'):
        e=pf.get((z['table'],z['physical']),{});pfstats[e.get('state',z['state'])]+=1
    dump('r16_b_selector_balances.tsv','axis total read source_role scoped A_primary pending',[['R11 编程选题',sum(stats.values()),stats['read'],stats['catalog'],stats['out'],stats['A'],stats['pending']],['R11 Profile选题',sum(pfstats.values()),pfstats['read'],pfstats['catalog'],pfstats['out'],pfstats['A'],pfstats['pending']]])
    print('pending components',len(pending),'reader primary routes',len(reverse),'R11',len(sw),stats,pfstats)
if __name__=='__main__':run()
