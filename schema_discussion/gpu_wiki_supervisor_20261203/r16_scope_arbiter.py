"""Rebuild the arbiter's independent fixed-object checks and responsibility partition."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import csv
import gzip
import hashlib
import json
import re
import subprocess
import sys
import tempfile

D = Path(__file__).resolve().parent
AKA = Path.home() / 'atrex-kernel-agent'
OLD = 'ebce3d754c46287d8008352c0a012b12f4f0651c'
BASE = 'e09aea9a1c888171d188559398e9d9ebe5b9eadf'
POOL = Path.home() / 'gpu_wiki_collect_20261203/h1/aka' / BASE
WIKI = D.parent.parent / 'gpu_wiki'


def rows(name):
    f = D / name
    with (gzip.open(f, 'rt') if f.suffix == '.gz' else f.open()) as fp:
        yield from csv.DictReader(fp, delimiter='\t')


def write(name, titles, seq):
    f = D / ('r16_scope_arbiter_' + name)
    with (gzip.open(f, 'wt') if f.suffix == '.gz' else f.open('w')) as fp:
        w = csv.writer(fp, delimiter='\t', lineterminator='\n')
        w.writerow(titles.split())
        w.writerows(seq)


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


@lru_cache(None)
def blob(repo, oid):
    return git(repo, 'cat-file', 'blob', oid)


def digest(v):
    return hashlib.sha256(v if isinstance(v, bytes) else v.encode()).hexdigest()


def expand(text):
    for part in text.split(','):
        if not part:
            continue
        a, _, b = part.partition('-')
        yield from range(int(a), int(b or a)+1)


def span(lines, a, b):
    assert 1 <= a <= b <= len(lines)
    return '\n'.join(lines[a-1:b])


def owner(repo):
    return 'B' if repo.rsplit('/', 1)[-1] in {'cccl', 'cutlass'} else 'A'


def origin_checks():
    seq = []
    for batch in ('max1','max2'):
        name = 'r16_scope_'+batch+('_fact_origins.tsv' if batch == 'max1' else '_fact_evidence.tsv')
        for q in rows(name):
            parent = q.get('repo', q.get('parent'))
            repo = AKA if parent == '@old' else POOL/parent
            rev = q.get('fixed_commit', q.get('commit'))
            oid = git(repo,'rev-parse',rev+':'+q['path']).decode().strip()
            assert oid == q['blob']
            a = int(q.get('first', q.get('start')))
            b = int(q.get('last', q.get('end')))
            s = span(blob(repo, oid).decode().splitlines(),a,b)
            assert 'span_sha256' not in q or q['span_sha256'] == digest(s)
            seq.append((batch,q['fact'],parent,rev,q['path'],oid,a,b,digest(s)))
    assert len(seq) == 154
    write('origins.tsv','review fact parent source_revision path blob first last independent_sha256',seq)


def source_partition():
    pending = {int(q['member']):q['repo'] for q in rows('r16_b_h1.tsv.gz') if q['status'].startswith('③')}
    marked = set()
    results = []
    count = Counter()
    for i,r in enumerate(rows('r16_b_source_tasks.tsv.gz'),2):
        ids = list(expand(r['member_intervals']))
        assert len(ids) == len(set(ids)) == int(r['pending_positions'])
        assert not marked.intersection(ids)
        assert all(pending[mid] == r['repo'] for mid in ids)
        marked.update(ids)
        role = owner(r['repo'])
        count[role] += len(ids)
        results.append((role,i,r['repo'],r['component'],r['original_question'],len(ids),r['member_intervals'],r['first_path'],r['first_blob'],r['first_line']))
    assert marked == pending.keys() and count == {'A':79399, 'B':206250}
    write('h1_shards.tsv.gz','R16_owner r16_source_tasks_record parent component original_question members member_intervals example_path example_blob example_first',results)


def migration_and_old():
    trees = git(AKA,'ls-tree','-r','-z',OLD,'gpu-wiki/docs').split(b'\0')
    old = {p.decode(): meta.decode().split()[2] for line in trees if line for meta,p in [line.split(b'\t',1)] if p.endswith(b'.md')}
    files = {q['path']:q for q in rows('r16_scope_max2_old_files.tsv')}
    assert old.keys() == files.keys() and len(old) == 446
    oldrows = defaultdict(dict)
    for r in rows('r16_b_old_dispositions.tsv.gz'):
        oldrows[r['path']][int(r['r13_line'])]=r
    extras = defaultdict(dict)
    for r in rows('r16_scope_max2_old_unindexed_lines.tsv.gz'):
        extras[r['path']][int(r['original_line'])]=r
    routers = defaultdict(dict)
    for r in rows('r16_scope_max2_old_routers.tsv.gz'):
        routers[r['path']][int(r['line'])]=r
    hard = defaultdict(set)
    for r in rows('r03_a_historical_sources.tsv'):
        hard[r['path']].add(r['record'])
    file_audit, mixed = [], []
    with tempfile.TemporaryDirectory(prefix='r16-actual-builder-') as temp:
        root = Path(temp)
        historical = root/'gpu-wiki-md'
        build = root/'gpu-wiki/tools/build_kernel_records.py'
        build.parent.mkdir(parents=True)
        builder_oid = git(AKA,'rev-parse',BASE+':gpu-wiki/tools/build_kernel_records.py').decode().strip()
        assert builder_oid == '304401d6d4f0dfa65c57f3f97fd592d1b3944f4e'
        build.write_bytes(blob(AKA,builder_oid))
        historical.mkdir()
        (historical/'manifest.json').write_bytes(git(AKA,'show',OLD+':gpu-wiki/manifest.json'))
        for p, oid in old.items():
            f = files[p]
            raw = blob(AKA,oid)
            dest = historical/p.removeprefix('gpu-wiki/')
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(raw)
            lines = raw.decode().splitlines()
            nz = {i for i,s in enumerate(lines,1) if s.strip()}
            assert oid == f['blob'] and len(lines) == int(f['lines'])
            indexed = set()
            for r in oldrows[p].values():
                a,b = int(r['start']),int(r['end'])
                assert digest(span(lines,a,b)).startswith(r['digest'])
                indexed.update(range(a,b+1))
            if indexed:
                assert nz-indexed == extras[p].keys()
                kind='324 篇旧正文'
                for n,e in extras[p].items():
                    raw_line=lines[n-1]
                    assert digest(raw_line) == e['raw_line_sha256']
                    if '未归类尾文' not in e['source_role']:
                        continue
                    tail = re.sub(r'^\s*(?:`{3,}|~{3,})','',raw_line).strip()
                    assert digest(tail)==e['fence_tail_sha256']
                    # This is a reading assignment. A heading can be substantive.
                    if re.match(r'^#{1,6}\s',tail): direction='完整读尾标题及下属章；继承/更正/在标题独有的条件另判'
                    elif tail.startswith('|'): direction='把同行表头连到每个原表行；保留列单位、版本、生产/消费角色'
                    elif re.search(r'[0-9].*?(?:TFLOPS|GB/s|GFLOPS|QPS|GPU|KB|GB|stall|%)|QPS',tail,re.I): direction='实测/默认值/目标线索逐个查原主体、版本、计量窗、分母、权源'
                    else: direction='混行技术陈述/示例启语/坏格式；连前后正文，按实际动作、输入、结果判'
                    mixed.append((p,oid,n,e['raw_line_sha256'],e['fence_tail_sha256'],e['previous_r13'],e['next_r13'],direction))
            elif p in hard:
                assert set(f['original_A_records'].split(',')) == hard[p]
                kind='20 篇既有硬件证据'
            else:
                assert nz == routers[p].keys()
                assert all(digest(lines[i-1])==r['sha256'] for i,r in routers[p].items())
                kind='102 篇入口'
            file_audit.append((p,oid,kind,len(lines),len(nz),len(oldrows[p]),len(indexed & nz),len(extras[p]),len(routers[p]),','.join(sorted(hard.get(p,())))))
        result=subprocess.run([sys.executable, str(build),'--all','--docs-root',str(historical/'docs')],check=True,capture_output=True,text=True)
        full = {}
        for f in (root/'gpu-wiki/kernel_wiki/records').rglob('*.json'):
            if f.name != 'index.json':
                rec=json.loads(f.read_bytes())
                full[rec['id']]=rec['payload']
        assert len(full)==847
        native={r['history_id']:r for r in rows('r16_scope_max2_851.tsv.gz')}
        recovered={}
        for key,r in native.items():
            rid=r['record_id']
            assert git(AKA,'rev-parse',BASE+':'+r['record_path']).decode().strip()==r['record_blob']
            stored=json.loads(blob(AKA,r['record_blob']))
            assert rid==stored['id']
            if rid in full:
                assert stored['payload']==full[rid]
                recovered[key]=stored['payload']
            else:
                ls=git(AKA,'ls-tree',BASE,r['origin_path']).decode().split()
                assert ls[:3]==['160000','commit',r['origin_object']]
        assert len(native)==851 and len(recovered)==847
        spans=defaultdict(list)
        union=set()
        for s in rows('r16_scope_max2_field_spans.tsv.gz'):
            w=(s['history_id'],s['field'])
            p=s['origin_path']
            assert old[p] == s['origin_blob'] and not s['missing_nonblank_code_lines']
            a,b=int(s['old_start']),int(s['old_end'])
            ob=span(blob(AKA,old[p]).decode().splitlines(),a,b)
            hashed = s['content_sha256']
            assert digest(ob)==hashed or any(digest(m.group())==hashed for m in re.finditer(r'```.*?```',ob,flags=re.S))
            expected={mid for mid,r in oldrows[p].items() if int(r['start'])<=b and a<=int(r['end'])}
            assert expected==set(expand(s['covered_r13_ids']))
            union.update(expected)
            spans[w].append(s)
        members={(r['history_id'],r['original_field']):r for r in rows('r16_b_payload_dispositions.tsv.gz') if r['status'].startswith('③')}
        checks = []
        for f in rows('r16_scope_max2_fields.tsv'):
            key = (f['history_id'],f['field'])
            record=members[key]
            val=recovered[key[0]]
            for k in key[1].split('/'):
                val=val[int(k)] if isinstance(val,list) else val[k]
            valsha = digest(json.dumps(val,sort_keys=True,ensure_ascii=False,separators=(',',':')))
            assert valsha==record['field_sha256']==f['field_sha256']
            assert set(expand(f['original_r13_ids']))=={mid for s in spans[key] for mid in expand(s['covered_r13_ids'])}
            assert spans[key] and len(spans[key])==int(f['parts'])
            checks.append((*key,record['record_blob'],valsha,builder_oid,f['origin'],f['original_r13_ids'],len(spans[key]),'② 仅迁移表示；见原章节/围栏及同行尾文独立去向'))
        assert len(checks)==len(spans)==len(members)==364 and len(union)==2931
        assert sum(map(len,spans.values()))==1175
    write('fields.tsv','history_id field record_blob value_sha256 native_builder_blob origin_path original_r13_ids source_spans decision',checks)
    write('old_446.tsv','path blob source_purpose physical_lines nonblank old_intervals indexed_nonblank extra_nonblank navigation_nonblank hardware_records',file_audit)
    assert len(mixed)==101
    write('old_101.tsv','path blob physical_line source_sha256 tail_sha256 previous_r13 next_r13 required_check',mixed)
    print(result.stdout.strip(), '|',len(checks),'migration projections;',len(mixed),'mixed lines')


if __name__=='__main__':
    origin_checks()
    source_partition()
    migration_and_old()
