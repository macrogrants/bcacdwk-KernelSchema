"""Join append-only, keyed R16 second-pass dossiers with frozen original axes; keep all other obligations independent."""
from r16_b2_core import *
from r16_b2_progress import settled
from r13_b_catalog import unpack
def combine():
    for r in records('r16_b2_frozen_baseline.tsv'):
        assert hashlib.sha256((D/r['file']).read_bytes()).hexdigest()==r['sha256'],r['file']
    bb=settled();signed={};source_origin={}
    for r in records('r16_scope_arbiter_h1_source_roles.tsv'):
        signed[int(r['member'])]=(ROLE,'',r['reasoning'],'r16_scope_arbiter_h1_source_roles.tsv')
    if (D/'r16_a2_h1_signed.tsv.gz').exists():
        for r in records('r16_a2_h1_signed.tsv.gz'):
            assert r['repo'].split('/')[-1] not in ('cutlass','cccl'),r['member']
            i=int(r['member']);signed[i]=(r['status'],r['primary'],r['reason'],r['witness'])
    for i,vals in bb.items():
        if i not in signed or vals[0]==READ:signed[i]=vals
    budgets=defaultdict(Counter);owners=defaultdict(Counter);allh={};deltas=[]
    def native():
        for r in records('r16_b_h1.tsv.gz'):
            i=int(r['member']);orig=r['status'];owner='B' if r['repo'].split('/')[-1] in ('cutlass','cccl') else 'A';st=orig
            if i in signed and orig in (UNK,OPEN):
                st,p,reason,w=signed[i];deltas.append((i,owner,orig,st,p,w,reason));r.update(status=st,reader_primary=p,witness=w,decision=reason)
            budgets['H1'][st]+=1
            if orig==UNK:owners[owner][st]+=1
            allh[i]=(st,r['reader_primary'])
            yield r.values()
    headers='member input_table physical repo source_revision path blob object_kind line status reader_primary witness decision'
    dump('r16_b2_H1_combined.tsv.gz',headers,native());assert len(allh)==805644
    dump('r16_b2_H1_overlay.tsv.gz','member owner baseline_status status primary proof reason',deltas)
    old={};fld={}
    if (D/'r16_a2_old_signed.tsv.gz').exists():old={r['r13_line']:r for r in records('r16_a2_old_signed.tsv.gz')}
    for r in records('r16_scope_arbiter_old_source_roles.tsv'):
        i=r.get('r13_line') or r.get('old_section');i=i or next(iter(r.values()))
        old.setdefault(i,{'status':ROLE,'primary':'','reason':r.get('reasoning','经独立源图件复核的组成行')})
    if (D/'r16_a2_field_dispositions.tsv').exists():fld={(r['history_id'],r['field']):r for r in records('r16_a2_field_dispositions.tsv')}
    o=[]
    for r in records('r16_b_old_dispositions.tsv.gz'):
        v=old.get(r['r13_line'])
        if v:r.update(status=v['status'],primary=v['primary'],reason=v['reason'])
        budgets['旧区间'][r['status']]+=1;o.append(r.values())
    dump('r16_b2_old_combined.tsv.gz','r13_line path start end digest status primary reason',o);assert len(o)==23198
    frows=[]
    for r in records('r16_b_payload_dispositions.tsv.gz'):
        v=fld.get((r['history_id'],r['original_field']))
        if v:
            assert r['field_sha256']==v['field_sha256'];r.update(status=v['status'],destination=v['original_markdown']+' '+v['source_intervals'],reason=v['reason'])
        budgets['JSON字段'][r['status']]+=1;frows.append(r.values())
    dump('r16_b2_field_combined.tsv.gz','history_id original_field record_blob field_sha256 status destination reason',frows);assert len(frows)==1658
    dump('r16_b2_balance.tsv','axis total readable role scoped known_writable unresolved',[(k,sum(v.values()),v[READ],v[ROLE],v[OUT],v[OPEN],v[UNK]) for k,v in budgets.items()])
    dump('r16_b2_owner_balance.tsv','owner frozen_unresolved readable role scoped known_writable unresolved',[(k,sum(v.values()),v[READ],v[ROLE],v[OUT],v[OPEN],v[UNK]) for k,v in owners.items()])
    dependency={};src_r11=D/'r16_b2_R11_direct.tsv.gz'
    if src_r11.exists():dependency={(r['table'],r['physical']):r for r in records(src_r11.name)}
    if (D/'r16_a2_R11_direct.tsv.gz').exists():dependency.update({(r['table'],r['physical']):r for r in records('r16_a2_R11_direct.tsv.gz')})
    outcomes=[];pro=Counter()
    for r in records('r16_b2_R11_input.tsv.gz'):
        st='pending';p='';why='完整 R11 原义尚待直接原件或全部同义成员入账';members=list(unpack(r['matched_R3_members'])) if r['matched_R3_members'] else []
        if (key:=(r['table'],r['physical'])) in dependency:
            v=dependency[key];st=v['status'];p=v['primary'];why=v['reason']
        elif members:
            base=[allh[k] for k in members];classes={s for s,p in base}
            if not classes&{UNK,OPEN}:
                st='read' if classes=={READ} else 'out' if classes=={OUT} else 'catalog';p=' | '.join(dict.fromkeys(d for s,d in base if d));why='R15 已证明每个原位置的完整谓词/操作精确等价；全部关联的物理成员现已有各自的处置，沿用素材/观察各自证据级。'
        outcomes.append((r['table'],r['physical'],r['owner'],r['selector'],st,p,r['exact_subject'],r['matched_R3_members'],why));pro[st]+=1
    dump('r16_b2_R11_status.tsv.gz','table physical owner selector status primary original_question matched_members reason',outcomes);assert len(outcomes)==82165
    prof0={ (r['table'],r['physical']):r['state'] for r in records('r16_b_profile_review.tsv') if r['state']!='pending'};prof1={}
    if (D/'r16_a2_profile_signed.tsv.gz').exists():prof1={(r['table'],r['physical']):r['status'] for r in records('r16_a2_profile_signed.tsv.gz')}
    norm={READ:'read',ROLE:'catalog',OUT:'out',UNK:'pending','A':'read'}
    prof=Counter()
    for r in records('r15_b_release_profile_sources.tsv.gz'):
        key=(r['table'],r['physical']);oldst=prof0.get(key,r['state']);state=prof1.get(key,oldst);st=norm.get(state,state)
        assert st in ('read','catalog','out','pending'),(key,state)
        if state=='A':assert r['reader_primary'] and r['table']=='r11_b_h2.tsv.gz'
        prof[st]+=1
    assert sum(prof.values())==4111
    dump('r16_b2_projection_balance.tsv','axis base_denominator resolved_baseline now_open new_dispositions',[( 'R11 Programming',167306,167306-82165,pro['pending'],repr(dict(pro))),('R11 Profile',4111,4111-661,prof['pending']+prof[UNK],repr(dict(prof)))])
    print('H1',budgets['H1'],'B',owners['B'],'old',budgets['旧区间'],'fields',budgets['JSON字段'],'R11',pro,'Profile',prof)
if __name__=='__main__':combine()
