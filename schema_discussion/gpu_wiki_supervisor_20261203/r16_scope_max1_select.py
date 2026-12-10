"""Independent R16 scope review. Read only fixed H1 objects and R3/R11/R15/R16 tables.
Write only r16_scope_max1_* discussion ledgers. No R16 status is changed.
"""
import ast
import bisect
import csv
import gzip
import hashlib
import re
import subprocess
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

from r03_b_source import Objects, POOL, valid_license

D = Path(__file__).resolve().parent
CCCL = 'reference-projects/flashinfer/3rdparty/cccl'
FLASH = 'reference-projects/flashinfer'
CONV = 'test/unit/conv/device_3x/'
TESTBED = CONV + 'testbed_conv.hpp'
PROBLEM = 'include/cutlass/conv/convnd_problem_shape.hpp'
BUILDER = 'include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl'
CCCL_TEST = 'libcudacxx/test/libcudacxx/'
LANE = CCCL_TEST + 'cuda/warp/lane_mask.pass.cpp'
CTAD = 'libcudacxx/test/support/deduction_guides_sfinae_checks.h'
FP = CCCL_TEST + 'libcxx/numerics/floating.point/traits/classification.pass.cpp'
LANE_H = 'libcudacxx/include/cuda/__warp/lane_mask.h'
GQA = 'flashinfer/cute_dsl/attention/gqa_decode.py'
LAYERNORM = 'flashinfer/norm/kernels/layernorm.py'
RMS = 'flashinfer/norm/kernels/rmsnorm.py'


def rows(name):
    p = D / name
    with (gzip.open(p, 'rt') if p.suffix == '.gz' else p.open()) as handle:
        yield from csv.DictReader(handle, delimiter='\t')


def dump(name, fields, data):
    p = D / ('r16_scope_max1_' + name)
    with (gzip.open(p, 'wt') if p.suffix == '.gz' else p.open('w')) as handle:
        w = csv.writer(handle, delimiter='\t', lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(data)


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


locks = {r['repo']: r['rev'] for r in rows('r15_b_release_locked_repos.tsv')}
pools = {}


@lru_cache(256)
def source(repo, blob):
    if repo not in pools:
        pools[repo] = Objects(POOL / repo)
    return pools[repo].read(blob)


@lru_cache(None)
def git_oid(repo, path):
    result = subprocess.run(['git', '-C', str(POOL / repo), 'rev-parse', '--verify', locks[repo] + ':' + path],
                            capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ''


def strip_comments(s):
    # Preserve physical coordinates and quoted tokens; this scanner is limited to these test sources.
    pat = r'//[^\n]*|/\*[\s\S]*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\''
    return re.sub(pat, lambda m: re.sub(r'[^\n]', ' ', m[0]) if m[0].startswith('/') else m[0], s)


def flat(s):
    return ' '.join(s.split())


def tight(s):
    return re.sub(r'\s*([(),<>{}:=/*])\s*', r'\1', flat(s))


def split_args(s):
    args = []
    start = depth = 0
    for i, ch in enumerate(s):
        if ch in '<({[':
            depth += 1
        elif ch in '>}])':
            depth -= 1
            if depth < 0:
                raise ValueError(s)
        elif ch == ',' and depth == 0:
            args.append(s[start:i])
            start = i + 1
    if depth:
        raise ValueError(s)
    return args + [s[start:]]


def full_tokens(s):
    return re.findall(r'(?u)\w+|::|>>|<<|&&|\|\||[^\s]', strip_comments(s))


@lru_cache(64)
def file_parts(repo, path):
    blob = git_oid(repo, path)
    if not blob:
        return '', '', ''
    s = source(repo, blob)
    return blob, digest(' '.join(full_tokens(s))), len(s.splitlines())


def test_cases(repo, path, blob):
    text = source(repo, blob)
    cleaned = strip_comments(text)
    breaks = [m.start() for m in re.finditer('\n', cleaned)]
    line = lambda p: bisect.bisect_left(breaks, p) + 1
    starts = list(re.finditer(r'(?m)^\s*TEST\s*\(\s*(\w+)\s*,\s*(\w+)\s*\)\s*\{', cleaned))
    matches = []
    for m in starts:
        braces = 1
        end = m.end()
        while end < len(cleaned) and braces:
            braces += (cleaned[end] == '{') - (cleaned[end] == '}')
            end += 1
        if braces:
            raise ValueError((repo, path, line(m.start())))
        body = cleaned[m.end():end - 1]
        startline = line(cleaned.index('TEST', m.start(), m.end()))
        guard = []
        for g in cleaned[:m.start()].splitlines():
            p = g.strip()
            if re.match(r'#\s*if(n?def)?\b', p):
                guard.append(flat(p))
            elif re.match(r'#\s*endif\b', p):
                guard.pop()
            elif re.match(r'#\s*(?:else|elif)\b', p):
                guard[-1] += ' / ' + flat(p)
        aliases = {}
        drivers = []
        unknown = []
        seen = []
        for statement in re.finditer(r'[^;]+;', body):
            s = statement[0].strip()
            a = re.fullmatch(r'using\s+(\w+)\s*=\s*(.+?)\s*;', s, re.S)
            if a:
                if a[1] in aliases:
                    unknown.append('duplicate declaration ' + a[1])
                    continue
                offset = m.end() + statement.start() + statement[0].index('using')
                aliases[a[1]] = (tight(a[2]), line(offset), line(m.end() + statement.end() - 1))
                seen.append(a[1])
            else:
                call = re.fullmatch(r'EXPECT_TRUE\s*\(\s*(test::conv::device::TestAllConv\s*<.+?>\s*\(.*?\))\s*\)\s*;', s, re.S)
                if call:
                    drivers.append(tight(call[1]))
                else:
                    unknown.append(flat(s)[:150])
        if body.rsplit(';', 1)[-1].strip():
            unknown.append('tail after last semicolon')
        # Verify the consumer and resolve only names of actual local aliases used by it.
        # Store the other syntactically valid statements even when this exact normal form fails.
        expanded = {}
        for name in seen:
            expr = aliases[name][0]
            expanded[name] = re.sub(r'\b\w+\b', lambda w: expanded.get(w[0], w[0]), expr)
        main = aliases.get('CollectiveMainloop', ('',))[0]
        ep = aliases.get('CollectiveEpilogue', ('',))[0]

        def args_of(s, prefix):
            mat = re.fullmatch(r'typename\s+' + re.escape(prefix) + r'<(.*)>::CollectiveOp', s)
            if not mat:
                return []
            try:
                return [re.sub(r'\b\w+\b', lambda w: expanded.get(w[0], w[0]), a) for a in split_args(mat[1])]
            except ValueError:
                return []

        ma = args_of(main, 'cutlass::conv::collective::CollectiveBuilder')
        ep = args_of(ep, 'cutlass::epilogue::collective::CollectiveBuilder')
        standard = (not unknown and drivers and len(ma) == 14 and len(ep) in (14, 15)
                    and aliases.get('Conv', ('',))[0] == 'cutlass::conv::device::ConvUniversalAdapter<ConvKernel>'
                    and 'cutlass::conv::kernel::ConvUniversal<' in aliases.get('ConvKernel', ('',))[0]
                    and all(re.match(r'test::conv::device::TestAllConv<Conv(?:,|>)', v) for v in drivers))
        # Reconstruct roots from the EXPECT calls, then follow references to earlier declarations.
        reachable = set()
        def visit(expr):
            for name in re.findall(r'\b\w+\b', expr):
                if name in aliases and name not in reachable:
                    reachable.add(name)
                    visit(aliases[name][0])
        for v in drivers:
            visit(v)
        dead = [n for n in aliases if n not in reachable]
        matches.append(dict(lo=startline, hi=line(end - 1), scope=m[1] + '.' + m[2], guards=' && '.join(guard),
                             aliases=aliases, reachable=reachable, dead=dead, driver=drivers, unknown=unknown,
                             ma=ma, ep=ep, full=bool(standard), exact=digest(' '.join(full_tokens(body)))))
    return matches


def register_conv(repo, path, blob, pending, by_id, cases_out, members):
    cases = test_cases(repo, path, blob)
    harness = file_parts(repo, TESTBED)
    shape = file_parts(repo, PROBLEM)
    for ix, case in enumerate(cases):
        ma, ep = case['ma'], case['ep']
        case_key = f"{repo}@{locks[repo][:12]}:{path}:{case['lo']}"
        f = case['full']
        types = '|'.join(ma[3:10]) if f else ''
        epi = '|'.join(ep[7:13]) if f else ''
        setting = '|'.join(ma[10:]) if f else ''
        fusion = ep[14] if f and len(ep) == 15 else ''
        gate = case['guards']
        cases_out.append((case_key, repo, locks[repo], path, blob, case['lo'],case['hi'],case['scope'],gate,
                           int(f), '|'.join(case['dead']) if f else '', ma[2] if f else '', types, epi,
                           setting, fusion, '; '.join(case['driver']), '|'.join(case['unknown']),case['exact'],
                           harness[0], harness[1], shape[0],shape[1]))
        for r in pending:
            if not case['lo'] <= int(r['n']) <= case['hi']:
                continue
            role, prop, name = '开放成员，未证明覆盖', '', ''
            ali = [(key, a) for key,a in case['aliases'].items()
                   if (a[1],a[2]) == (int(r['n']), int(r['e']))]
            if f and len(ali) == 1 and r['kind'] == '编译期类型绑定':
                name, a = ali[0]
                if name in case['dead'] and a[0] in ('float', 'double', 'int32_t', 'int8_t', 'cutlass::half_t'):
                    role, prop = '② 无消费者的局部标量别名', 'conv-types'
                elif name in ('ProblemShape','ConvKernel','Conv') and name in case['reachable']:
                    role, prop = '可归同一构造见证，须先落正文', 'conv-shape'
                elif name in case['reachable']:
                    role, prop = '可供配置证据，按消费槽与完整用例判断', 'conv-types'
            if not f:
                role = '非闭合语法或不同 builder，留③'
            members[int(r['member'])] = (role, prop, case_key, name or r['kind'])


def register_builder(repo, path, blob, pending, body, members, versions):
    # Limit the claim to the exact last specialization and named defining inputs;
    # earlier builders and tests have independent conditions.
    raw = source(repo, blob).splitlines()
    def at(term):
        return [k for k,s in enumerate(raw,1) if term in s]
    if at('GmemLayoutSFATag =') and at('ScaleGranularityK = size<1,0>'):
        mode = 'layout-pair'; first = at('// GMMA_TMA_WS_SS (BlockScaled Builders)') or at('class GmemLayoutPairA,')
        low = first[-1]; high = at('% ScaleGranularityN) == 0')[-1]
    elif at('ScaleGranularityM_ = KernelScheduleType::ScaleGranularityM'):
        mode = 'schedule-static'; low = at('cute::is_same_v<decltype(KernelScheduleType::ScaleGranularityM)')[0]
        high = at('% ScaleGranularityN) == 0')[-1]
    else:
        mode = '两种选择器均未命中'; low = high = 0
    keys = ('ScaleGranularityM', 'ScaleGranularityN', 'ScaleGranularityK', 'GmemLayoutSFATag', 'GmemLayoutSFBTag')
    lines = [k for k,s in enumerate(raw,1) if low and low<=k<=high and any(w in s for w in keys)]
    versions.append((repo, locks[repo], path, blob, mode,low,high,','.join(map(str,lines))))
    for r in pending:
        n = int(r['n'])
        if n in lines and r['kind'] in ('compile assertion','配置常量','编译期类型绑定'):
            members[int(r['member'])] = ('同文字须拆版，具名约束待正文','scale-'+mode, f'{repo}@{locks[repo][:12]}:{path}:{low}-{high}', r['kind'])


def register_cccl(path, blob, group, members, vectors):
    raw = source(CCCL, blob).splitlines()
    for r in group:
        n = int(r['n'])
        if not n:
            continue
        e = int(r['e'])
        s = flat(' '.join(raw[n-1:e]))
        role = prop = ''
        if path == CTAD and re.fullmatch(r'static_assert\(SFINAEs_away<Container, [^;]+>\);', s):
            role, prop = '② 测试辅助 CTAD 的失败探测', 'ctad'
        elif path == FP and re.fullmatch(r'static_assert\(!?cuda::std::__is_(?:std_fp|ext_nv_fp|ext_compiler_fp|ext_cccl_fp|ext_fp|fp)_v<(?:const |volatile )*T>\);', s):
            role, prop = '四类×四个cv×六个谓词的一个输入格', 'fp-class'
        elif path in (LANE, LANE_H):
            if path == LANE and n == 33:
                role, prop = '② 原句检查 uint32_t 默认构造，不能用于保证 lane_mask 构造', 'lane-api'
            elif path == LANE and r['kind'] == 'compile assertion' and ('decltype(' in s or 'noexcept(' in s or 'is_' in s):
                role, prop = '② 类型/异常规格，运行语义另查实际返回和断言', 'lane-api'
            else:
                role, prop = '需按操作/运行分支判，保留具体源位', 'lane-active'
        elif r['op'] in ('host_vector','device_vector'):
            vector=r['op']
            exact=re.fullmatch(r'thrust::'+vector+r' ← <(.+)>',r['phrase'])
            subset=re.fullmatch(r'thrust::'+vector+r'<([a-zA-Z_:][a-zA-Z_: 0-9]*)>\s+(\w+)\s*\(([^()]*)\);',s)
            if not exact or r['kind']!='模板选取/显式参数':
                role, prop='构造表达式的值与构造重载须独核','vector-exception'
            elif path=='cub/benchmarks/bench/find_if/base.cu':
                role,prop='具体基准的分配/填充/计时窗待写','vector-findif'
            elif subset and subset[1]==exact[1] and re.fullmatch(r'(?:T|U|int|unsigned int|float|double|std::uint8_t|size_t)',subset[1]) and re.fullmatch(r'(?:[a-zA-Z_]\w*|[1-9]\d*)',subset[3].strip()):
                role,prop='默认容器类型已辨，计数、拷贝、调用者仍待判','vector-default'
            else:
                role,prop='保留初始化/allocator/引用/泛型等实际输入','vector-exception'
            vectors.append((r['member'],path,blob,n,e,vector,r['phrase'],int(bool(subset)),subset[1] if subset else '',subset[2] if subset else '',subset[3] if subset else '',prop))
        elif r['op'] == 'retag':
            calls = list(re.finditer(r'thrust::retag<my_tag>\(\s*(\w+)\.(begin|end)\(\)\s*\)',s))
            op_inscope = r['phrase'].startswith(('thrust::retag ← <my_tag>', 'thrust::retag<my_tag> ← ('))
            # Commit-specific fixture and outcome; no assumption about operator semantics for other calls.
            if calls and op_inscope and path.startswith('thrust/testing/') and 'my_tag' in '\n'.join(raw):
                role, prop = '显式标签或实参的局部见证；外围重载/结果另列', 'thrust-retag'
        if role:
            members[int(r['member'])] = (role,prop,f'{CCCL}@{locks[CCCL][:12]}:{path}:{n}-{e}',r['kind'])


def register_dsl(repo,path,blob,group,members,dsl_out):
    raw = source(repo,blob)
    tree = ast.parse(raw)
    imports = any((isinstance(n,ast.Import) and any(a.name=='cutlass.cute' and a.asname=='cute' for a in n.names))
                  or (isinstance(n,ast.ImportFrom) and n.module=='cutlass' and any(a.name=='cute' and a.asname in (None,'cute') for a in n.names)) for n in ast.walk(tree))
    if not imports: return
    parent = {child:p for p in ast.walk(tree) for child in ast.iter_child_nodes(p)}
    calls=defaultdict(list)
    for n in ast.walk(tree):
        if isinstance(n,ast.Call):
            calls[(n.lineno,ast.unparse(n.func))].append(n)
    for r in group:
        op = r['phrase'].partition('；')[0]
        if op not in ('cute.arch.griddepcontrol_wait','cute.arch.griddepcontrol_launch_dependents'):continue
        matching=calls[int(r['n']),op]
        if len(matching)!=1 or matching[0].args or matching[0].keywords: continue
        node=matching[0];scope=[];guards=[]
        while node in parent:
            par=parent[node]
            if isinstance(par,(ast.FunctionDef,ast.ClassDef)): scope.append(par.name)
            if isinstance(par,ast.If):guards.append(('then ' if node in par.body else 'else ')+ast.unparse(par.test))
            if isinstance(par,(ast.For,ast.While)):guards.append('loop '+ast.unparse(par.iter if isinstance(par,ast.For) else par.test))
            node=par
        title='.'.join(reversed(scope)); ctx=' / '.join(reversed(guards))
        extra = {LAYERNORM:'dsl-norm',RMS:'dsl-norm',GQA:'dsl-attention'}.get(path,'dsl-occurrence')
        role='源例检查，须结合具体 launch、守卫与存取顺序' if extra!='dsl-occurrence' else '仅登记当前操作；caller 行为尚待逐案判'
        members[int(r['member'])]=(role,extra,f'{repo}@{locks[repo][:12]}:{path}:{r["n"]}',title)
        dsl_out.append((r['member'],repo,locks[repo],path,blob,r['n'],title,ctx,op,extra))


def run():
    # Start on the published physical denominator. Read the full R15 member feature and end.
    # The sqlite index from R16 is optional and never consulted.
    cand = {}
    for r in rows('r16_b_h1.tsv.gz'):
        if not r['status'].startswith('③') or not r['line'] or not r['blob']:
            continue
        p, repo = r['path'], r['repo']
        if (p.startswith(CONV) and p.endswith('.cu') or p.endswith(BUILDER)
            or repo == CCCL
            or repo==FLASH and p.endswith('.py')):
            cand[int(r['member'])] = r
    groups=defaultdict(list)
    repaired=[]
    for r in rows('r15_b_members.tsv.gz'):
        i=int(r['member'])
        if i not in cand:continue
        x=cand[i]
        assert (r['input'],r['physical']) == (x['input_table'],x['physical'])
        if (r['repo'],r['path'],r['blob'],r['line']) != (x['repo'],x['path'],x['blob'],x['line']):
            repaired.append((i,r['input'],r['physical'],r['repo'],r['path'],r['blob'],r['line'],x['repo'],x['path'],x['blob'],x['line']))
            continue
        if not r['line'].isdigit() or not r['end'].isdigit():continue
        if r['repo']==CCCL and r['path'] not in (LANE,LANE_H,CTAD,FP) and r['op'] not in ('retag','host_vector','device_vector'):continue
        if r['repo']==FLASH and not r['normalized'].startswith(('cute.arch.griddepcontrol_wait；','cute.arch.griddepcontrol_launch_dependents；')):continue
        groups[(r['repo'],r['path'],r['blob'])].append(dict(member=i,n=r['line'],e=r['end'],kind=r['kind'],op=r['op'],phrase=r['normalized']))
    objects_to_check={(repo,p) for repo,p,bl in groups}
    # Every lock with the exact builder path, including those with no pending member,
    # remains in the version table, with its independent build identity.
    for repo in locks:
        if repo.endswith('cutlass'):
            b=git_oid(repo,BUILDER)
            if b:groups.setdefault((repo,BUILDER,b),[]);objects_to_check.add((repo,BUILDER))
    rights={(r['repo'],r['path']):(r['file_license'],r['oid']) for r in rows('r15_b_release_source_positions.tsv.gz') if (r['repo'],r['path']) in objects_to_check}
    members={};cases=[];dsl=[];versions=[];skip=[];vectors=[]
    for (repo,p,bl),g in groups.items():
        right,oid=rights[repo,p]
        assert oid==bl==git_oid(repo,p)
        if not valid_license(right):
            skip.append((repo,p,bl,right,len(g)));continue
        if p.startswith(CONV) and p.endswith('.cu'):
            register_conv(repo,p,bl,g,cand,cases,members)
        elif p.endswith(BUILDER):register_builder(repo,p,bl,g,source(repo,bl),members,versions)
        elif repo==CCCL:register_cccl(p,bl,g,members,vectors)
        elif repo==FLASH:register_dsl(repo,p,bl,g,members,dsl)
    r11=defaultdict(list)
    for row in rows('r15_b_release_selector_dependencies.tsv.gz'):
        i=int(row['R3_member'])
        if i in members:r11[i].append(row['R11_table']+':'+row['physical'])
    out=[]
    for (repo,p,blob),g in groups.items():
        for r in g:
            i=r['member']
            if i in members:
                hint,fact,key,detail=members[i];x=cand[i]
                out.append((i,x['input_table'],x['physical'],repo,locks[repo],p,blob,r['n'],r['e'],r['kind'],rights[repo,p][0],hint,fact,key,detail,','.join(r11.get(i,()))))
    assert len(out)==len(members)
    dump('members.tsv.gz','member R3_table R3_physical repo commit path blob start end source_kind rights proposed_role fact case_or_scope detail exact_R11_dependencies',sorted(out))
    dump('conv_cases.tsv.gz','case repo commit path blob start end test guard closed unused_aliases operator main_A_B_acc epilogue_C_D tile_cluster_stage_schedule optional_fusion TestAllConv_calls unparsed_body exact_body_tokens_sha256 testbed_blob testbed_tokens_sha256 ConvProblemShape_blob ConvProblemShape_tokens_sha256',cases)
    dump('vectors.tsv.gz','member path blob start end vector R3_subject simple_declaration local_element local_name constructor_text fact',vectors)
    dump('dsl_calls.tsv','member repo commit path blob line scope surrounding_control operation fact',dsl)
    dump('builder_versions.tsv','repo commit path blob interface start end defining_lines',sorted(versions))
    dump('skipped_rights.tsv','repo path blob rights pending',skip)
    counts=Counter((z[11],z[12]) for z in out)
    dump('counts.tsv','proposed_role fact physical_members', [(a,b,n) for (a,b),n in counts.most_common()])
    dump('coordinate_differences.tsv.gz','member R3_table physical R15_repo R15_path R15_blob R15_line R16_repo R16_path R16_blob R16_line',repaired)
    for o in pools.values():o.close()
    print('selected',len(out),'cases',len(cases),'closed',sum(r[9] for r in cases),'DSL',len(dsl),'builder slots',len(versions),'rights held',len(skip),'R11 projections',sum(map(len,r11.values())))


if __name__=='__main__':
    run()
