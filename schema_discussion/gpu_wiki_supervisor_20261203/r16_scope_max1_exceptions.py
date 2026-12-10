"""Resolve four whole-case parser exceptions and separate public conversion facts from API traits."""
import re
import subprocess
from unittest.mock import patch
import r16_scope_max1_select as sel

cases=list(sel.rows('r16_scope_max1_conv_cases.tsv.gz'))
members=list(sel.rows('r16_scope_max1_members.tsv.gz'))
case_members={}
for m in members:
    case_members.setdefault(m['case_or_scope'],[]).append(m)
out=[];aliases=[]
for c in cases:
    if c['closed']=='1':
        continue
    assert c['unparsed_body']=='duplicate declaration ProblemShape'
    repo,blob,path=c['repo'],c['blob'],c['path']
    lines=sel.source(repo,blob).splitlines(keepends=True)
    lo,hi=int(c['start']),int(c['end'])
    decl=[i for i in range(lo-1,hi) if re.match(r'\s*using ProblemShape\s*=',lines[i])]
    assert len(decl)==2 and decl[0]+1==decl[1]
    assert sel.full_tokens(lines[decl[0]])==sel.full_tokens(lines[decl[1]])
    # Preserve all source coordinates. Drop only this textually identical, adjacent redeclaration.
    lines[decl[1]]='\n'
    body=''.join(lines)
    with patch.object(sel,'source',return_value=body):
        restored=next(t for t in sel.test_cases(repo,path,blob) if t['lo']==lo)
    assert restored['full'] and restored['driver'] and len(restored['ma'])==14
    aliases.append((repo,sel.locks[repo],path,blob,lo,hi,decl[0]+1,decl[1]+1,restored['ma'][2],';'.join(restored['driver']),','.join(restored['dead'])))
    for m in case_members[c['case']]:
        if int(m['start']) in {i+1 for i in decl} and m['source_kind']=='编译期类型绑定':
            out.append((m['member'],repo,path,blob,m['start'],'第二个无附加语义；两个位置都是同一有效 ProblemShape 构造的来源','conv-shape'))
        else:
            out.append((m['member'],repo,path,blob,m['start'],'测试体与消费参数已恢复；其余类型、驱动和调用仍按本成员实际作用归属','conv-types'))
for m in members:
    if m['path']==sel.LANE and int(m['start']) in (34,45,57,58):
        out.append((m['member'],m['repo'],m['path'],m['blob'],m['start'],'公开类型门限有读者意义；先补 lane_mask 的双向显式转换及 value() 的 32 位类型，再列此 trait 为见证','lane-active'))
assert len(aliases)==4 and len(out)==56
samples='template<class A> struct P {}; void f(){using X=P<int>;using X=P<int>;X v{};}'
probe=subprocess.run(['c++','-std=c++17','-x','c++','-fsyntax-only','-'],input=samples,text=True,capture_output=True)
assert probe.returncode==0
sel.dump('closed_exceptions.tsv','repo commit path blob test_start test_end first_alias repeated_alias recovered_ConvOp actual_consumers unused_aliases',aliases)
sel.dump('member_refinements.tsv','member repo path blob source_line refined_role fact',out)
print('4 previously exceptional cases, 52 source members; 4 API predicates carry public typing semantics; C++17 permits the same local type alias redeclaration')
