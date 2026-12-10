"""Independent source-only proofs. A cast, call, effectful declaration or mixed fence fails these rules."""
import re
from collections import Counter, defaultdict
from r16_scope_arbiter import AKA, POOL, blob, digest, rows, span, write

cases={r['case']:r for r in rows('r16_scope_max1_conv_cases.tsv.gz')}
projected=list(rows('r16_scope_max1_members.tsv.gz'))
approved=[]
known=defaultdict(set)
actual_fp={}
for r in projected:
    kind=r['proposed_role']
    if not (kind.startswith('② 无消费者') or r['fact'] in ('ctad','fp-class') or kind.startswith('② 原句检查 uint32_t')):
        continue
    mid,rev,p,oid=r['member'],r['commit'],r['path'],r['blob']
    text=blob(POOL/r['repo'],oid).decode()
    ls=text.splitlines()
    n=int(r['start'])
    assert n==int(r['end'])
    subject=ls[n-1].strip()
    if r['fact']=='conv-types':
        case=cases[r['case_or_scope']]
        a,b=int(case['start']),int(case['end'])
        assert r['blob']==case['blob'] and a<=n<=b
        scope=span(ls,a,b)
        stripped=re.sub(r'//[^\n]*|/\*.*?\*/',' ',scope,flags=re.S)
        assert re.fullmatch(r'using\s+ElementOut\s*=\s*(?:float|int32_t)\s*;',subject)
        assert len(re.findall(r'\bElementOut\b',stripped))==1
        assert 'TestAllConv<' in stripped
        control=r['case_or_scope']
        selection='本测试体唯一 ElementOut 词元；纯局部 float 或 int32_t 别名；已保留整测试体及 TestAllConv 消费者'
    elif r['fact']=='ctad':
        pattern=r'\s*static_assert\(SFINAEs_away<Container,\s*[^();]+>\);\s*'
        assert re.fullmatch(pattern,subject)
        assert 'decltype(SFINAEs_away_impl<Instantiated, CtrArgs...>(0))::value' in text
        assert 'false_type SFINAEs_away_impl(int)' in text and 'true_type SFINAEs_away_impl(...)' in text
        known['ctad-member'].add(n)
        known['ctad-actual'].update(i for i,v in enumerate(ls,1) if re.fullmatch(pattern,v))
        control=p+':24-37'
        selection='该断言唯一表达式布尔值是模板构造的失败探测；判读保留实参组合'
    elif r['fact']=='fp-class':
        m=re.fullmatch(r'static_assert\((!?)cuda::std::__is_(\w+)_v<(.+)>\);',subject)
        assert m
        fn=next(x.group(1) for i in range(n-2,-1,-1) if (x:=re.search(r'void test_(\w+)\(\)',ls[i])))
        key=(fn,m[3],m[2])
        assert key not in actual_fp
        actual_fp[key]=int(m[1]=='')
        control=fn+'|'+m[3]+'|'+m[2]+'='+str(actual_fp[key])
        selection='固定测试函数、cv 输入和内部谓词真值；有独立依据的 kernel 分派另计'
    else:
        assert subject=='static_assert(cuda::std::is_nothrow_constructible_v<cuda::std::uint32_t>);'
        selection='实际 trait 实参仅为 uint32_t'
        control='lane_mask.pass.cpp:33'
    approved.append((mid,r['repo'],rev,p,oid,n,digest(subject),r['fact'],control,selection))
assert len(approved)==457 and len({z[0] for z in approved})==457
assert known['ctad-member']==known['ctad-actual'] and len(known['ctad-member'])==52
published={(r['function'],r['cv'],p):int(v) for r in rows('r16_scope_max1_fp_matrix.tsv') for p,v in r.items() if p not in ('function','cv')}
assert actual_fp==published and len(actual_fp)==96
ids_to_check={z[0] for z in approved}
pending={r['member']:r for r in rows('r16_b_h1.tsv.gz') if r['status'].startswith('③') and r['member'] in ids_to_check}
for mid,repo,rev,p,oid,n,*_ in approved:
    proj=pending[mid]
    assert (repo,rev,p,oid,n)==(proj['repo'],proj['source_revision'],proj['path'],proj['blob'],int(proj['line']))
write('h1_source_roles.tsv','member parent rev path blob line stripped_source_sha256 fact exact_consumer_or_truth reasoning',approved)

ids={r['r13_line']:r for r in rows('r16_b_old_dispositions.tsv.gz')}
figure=[]
for r in rows('r16_scope_max2_old_structural.tsv'):
    q=ids[r['r13_id']]
    assert q['status'].startswith('③') and q['path']==r['path']
    assert r['owning_r13_ids']=='21018' and ids['21018']['path']==q['path']
    ls=blob(AKA,r['blob']).decode().splitlines()
    a,b=int(q['start']),int(q['end'])
    piece=span(ls,a,b)
    assert digest(piece).startswith(q['digest']) and 'MMA stall' in ls[376]
    assert q['r13_line'] in {'21008',*(str(i) for i in range(21010,21018))}
    figure.append((q['r13_line'],q['path'],r['blob'],a,b,digest(piece),r['reason'],'21018',377))
assert len(figure)==9
write('old_source_roles.tsv','original_r13 path blob first last span_sha256 source_role parent_r13 parent_line',figure)

roles=[]
for r in rows('r16_scope_max2_old_unindexed_lines.tsv.gz'):
    role=r['source_role']
    if role not in ('分隔符','标准围栏或语言标记'):
        continue
    ls=blob(AKA,r['old_blob']).decode().splitlines()
    n=int(r['original_line'])
    line=ls[n-1]
    assert digest(line)==r['raw_line_sha256']
    if role=='分隔符':
        assert set(line.strip())<=set('-|: ')
    else:
        assert re.fullmatch(r'\s*(?:`{3,}|~{3,})\s*[-+a-zA-Z0-9]*\s*',line)
    assert r['previous_r13'] or r['next_r13']
    assert all(ids[mid]['path']==r['path'] for mid in (r['previous_r13'],r['next_r13']) if mid)
    roles.append((r['path'],r['old_blob'],n,digest(line),role,r['previous_r13'],r['next_r13']))
assert len(roles)==6070
write('old_format_roles.tsv.gz','path blob line raw_sha256 source_role previous_r13 next_r13',roles)
print(Counter(z[7] for z in approved),len(figure),Counter(z[4] for z in roles))
