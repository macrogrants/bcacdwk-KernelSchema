"""Independent R11 proof: all original occurrence lines for that exact subject must be explained by native claims."""
from r16_a2_core import *
from r16_a2_db import DB
from collections import defaultdict
import sqlite3,ast,html
def numbers(t):
    q=[]
    for part in re.split(r'[,; ]+',t):
        if not part:continue
        m=re.fullmatch(r'(?:L)?(\d+)(?:[-–](\d+))?',part)
        if not m:return []
        q+=list(range(int(m[1]),int(m[2] or m[1])+1))
    return q
def norm(s):return re.sub(r'[\s`]+','',s).replace('::','.').casefold()
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row
    pending=[dict(z,kind=z['original_kind'],subject=z['exact_subject']) for z in rows('r16_b2_R11_input.tsv.gz') if z['owner']=='A'];need=defaultdict(set)
    for z in pending:
        ad=z['repo'],z['blob'];need[ad].update(numbers(z['original_locations']))
    proofs=defaultdict(list);locs=defaultdict(set)
    def add(mkey,rp,bl,lo,hi,role,subject,full,adr,source,qual):
        if not adr or (rp,bl) not in need:return
        ns=need[rp,bl]
        for n in range(int(lo),int(hi)+1):
            if n in ns:proofs[rp,bl,n].append((mkey,role,subject,full,adr,source,qual))
    for r in rows('r16_a2_h1_signed.tsv.gz'):
        locs[int(r['member'])]=(r['repo'],r['blob'],int(r['first']),int(r['last']),r['primary'])
    for r in rows('r16_a2_dsl_graph_evidence.tsv.gz'):
        t=locs.get(int(r['member']))
        if t:rp,bl,lo,hi,ad=t;add(r['member'],rp,bl,lo,hi,'operation',r['operation'],r['actual_expression'],ad,'r16_a2_dsl_graph_evidence.tsv.gz',r['native_scope'])
    for r in rows('r16_a2_native_call_evidence.tsv.gz'):
        t=locs.get(int(r['member']))
        if t:rp,bl,lo,hi,ad=t;expr=r['expression'];op=re.match(r'([\w:.]+)',expr);add(r['member'],rp,bl,lo,hi,'operation',op[1] if op else '',expr,ad,'r16_a2_native_call_evidence.tsv.gz',r['native_scope'])
    for r in rows('r16_a2_cpp_guard_members.tsv.gz'):
        add(r['member'],r['repo'],r['blob'],r['lo'],r['hi'],'gate',r['expression'],r['expression'],r['primary'],'r16_a2_cpp_guard_members.tsv.gz',r['owner'])
    for r in rows('r16_a2_py_contract_evidence.tsv.gz'):
        t=locs.get(int(r['member']))
        if t:rp,bl,lo,hi,ad=t;add(r['member'],rp,bl,lo,hi,'gate',r['condition'],r['condition'],ad,'r16_a2_py_contract_evidence.tsv.gz',r['qualified_owner'])
    for r in rows('r16_a2_client_binding_domains.tsv.gz'):
        add(r['member'],r['parent'],r['blob'],r['lo'],r['hi'],'binding',r['field'],r['field']+'='+r['expres'],r['primary'],'r16_a2_client_binding_domains.tsv.gz',r['domain_proof'] if 'domain_proof' in r else r['proof'])
    for r in rows('r16_a2_py_values_evidence.tsv.gz'):
        t=locs.get(int(r['member']))
        if t:rp,bl,lo,hi,ad=t;add(r['member'],rp,bl,lo,hi,'binding',r['target'],r['actual_value'],ad,'r16_a2_py_values_evidence.tsv.gz',r['qualified_owner'])
    for f in ('r16_a2_fixture_consumers.tsv.gz','r16_a2_reference_tests.tsv.gz'):
        for z in rows(f):
            rp,bl,lo,hi=z['repo'],z['blob'],int(z.get('first',z.get('lo'))),int(z.get('last',z.get('hi')))
            if (rp,bl) not in need:continue
            _,ss=original(rp,z['revision'],z['path']);own=z['function']
            for n in sorted(need[rp,bl]):
                if lo<=n<=hi and re.search(r'\bpytest\.mark\.parametrize\s*\(',ss[n-1]):
                    # The scope-wide original interval may also carry another decorator; check axis and concrete value, not just its spelling.
                    line='\n'.join(ss[n-1:min(n+8,len(ss))]);m=re.search(r'pytest\.mark\.parametrize\s*\(\s*["\']([^"\']+)["\']',line)
                    if not m:continue
                    axes=z.get('axes',z.get('axes_and_consumers',''))
                    if m[1] not in axes:continue
                    add('test@'+str(lo),rp,bl,n,n,'operation','pytest.mark.parametrize','pytest.mark.parametrize('+m[1]+')',z['primary'],f,own)
    direct=[];remain=[]
    seen={(r['table'],r['physical']) for r in rows('r16_a2_R11_json.tsv.gz')}
    for z in pending:
        pk=(z['table'],z['physical'])
        if pk in seen:continue
        ns=numbers(z['original_locations'])
        if not ns:continue
        kind=z['kind'];sub=norm(z['subject']);orig=original(z['repo'],z['revision'],z['path']);assert orig[0]==z['blob']
        family='gate' if kind in ('运行前提','编译门禁','条件编译') else 'binding' if kind in ('绑定','类型关联','返回对象合同') else 'operation' if kind in ('API','具名 API','实参合同') else ''
        if not family:continue
        hits=[]
        for n in ns:
            q=proofs[z['repo'],z['blob'],n];line=norm(orig[1][n-1]) if 0<n<=len(orig[1]) else '';candidates=[]
            for mid,ty,nm,full,ad,which,who in q:
                name=norm(nm);expression=norm(full)
                if family!=ty:continue
                if family=='operation':
                    suffix=name.rsplit('.',1)[-1];test=sub==name or sub==suffix and (sub+'(' in line or sub+'<' in line)
                elif family=='gate':test=sub==name or sub==expression
                else:test=sub==name or sub==expression or sub==name+'='+expression
                if test:candidates.append((n,str(mid),ad,which,who))
            if not candidates:break
            hits+=candidates
        else:
            ads=' | '.join(dict.fromkeys(x[2] for x in hits));why='逐原坐标同 blob、同一被调用接口/完整谓词或绑定均有对应主行；原题 '+z['subject']+'，没有把同一文件的相邻行当同义。'
            direct.append((*pk,'read',ads,why,z['repo'],z['revision'],z['path'],z['blob'],z['original_locations'],json.dumps(hits,ensure_ascii=False)))
    save('r16_a2_R11_direct_native.tsv.gz','table physical status primary reason repo revision path blob original_locations direct_occurrences',direct)
    rec=[(z['table'],z['physical'],z['status'],z['primary'],z['reason']) for z in rows('r16_a2_R11_json.tsv.gz')]
    rec.extend(x[:5] for x in direct)
    assert len(rec)==len(set((k,v) for k,v,*_ in rec));save('r16_a2_R11_direct.tsv.gz','table physical status primary reason',rec)
    print(len(direct),'additional same-meaning native R11 questions',len(rec),'total independent')
if __name__=='__main__':run()
