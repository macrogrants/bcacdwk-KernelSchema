"""R09 A final independent static reader audit. Read frozen export and prior signed wiki. Only writes discussion ledger."""
from pathlib import Path
from collections import Counter,defaultdict
from urllib.parse import urlsplit,unquote
import csv,hashlib,re,sys,ast,json
import mistune
d=Path(__file__).resolve().parent
w=Path(sys.argv[1]).resolve()
old=Path(sys.argv[2])
def out(name,cols,rows):
    with (d/('opt09_reader_a_'+name+'.tsv')).open('w') as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow(cols);wr.writerows(rows)
def walk(nodes):
    for n in nodes:
        yield n
        yield from walk(n.get('children',[]))
def short(p):return str(p.relative_to(w))
render=mistune.create_markdown(renderer='ast',plugins=['table'])
manifest={row['path']:row for row in csv.DictReader((d/'opt09_final_sha256.tsv').open(),delimiter='\t')}
fs=sorted(p for p in w.rglob('*') if p.is_file())
assert set(manifest)=={short(p) for p in fs} and not any(p.is_symlink() for p in w.rglob('*'))
for p in fs:assert hashlib.sha256(p.read_bytes()).hexdigest()==manifest[short(p)]['sha256'],short(p)
md={p:p.read_text() for p in fs if p.suffix=='.md'}
anchors={p:re.findall(r'<a id="([^"]+)">',body) for p,body in md.items()}
parents=sorted(p.parent for p in md if p.name=='README.md')
assert {p for p in w.rglob('*') if p.is_dir()}|{w}==set(parents)
parsed={}; external=[]; docmedia=[]; directories=[]; scans=[]; indexMiss=[]; issues=[]; total=Counter(); eid={}
for p,body in md.items():
    tree=list(walk(render(body))); name=short(p)
    assert len(anchors[p])==len(set(anchors[p])),name
    link=[];lines=body.splitlines()
    for n in tree:
        if n['type'] in ('link','image'):
            href=n['attrs']['url'];parts=urlsplit(href)
            if parts.scheme or parts.netloc:
                external.append((name,href));continue
            target=(p.parent/unquote(parts.path)).resolve() if parts.path else p
            if not(target.is_relative_to(w) and target.is_file()) or (parts.fragment and unquote(parts.fragment) not in anchors.get(target,[])):
                issues.append((name,href,'missing target/fragment'))
            link.append(target)
    parsed[p]=link
    ntable=sum(n['type']=='table' for n in tree)
    nthead=sum(re.match(r'\|\s*:?-{3,}',l)!=None for l in lines)
    if ntable!=nthead:issues.append((name,ntable,nthead))
    total.update({'parsed_tables':ntable,'local_link_occurrences':len(link),'anchors':len(anchors[p])})
    if p.name.startswith('E'):
        number=p.name[:6]
        assert number not in eid and lines[0].startswith('# '+number)
        eid[number]=p
    docmedia.append((name,len(lines),len(anchors[p]),ntable,len(link)))
for p in parents:
    read=p/'README.md'
    children=[q/'README.md' if q.is_dir() else q for q in sorted(p.iterdir()) if q!=read]
    missing=[short(q) for q in children if q not in parsed[read]]
    indexMiss.extend(missing)
    badlabels=re.findall(r'\[(E\d+(?:[-–、， ]E?\d+)*)\]\(',md[read])
    directories.append((short(read),len(children),len(children)-len(missing),'|'.join(missing),len(badlabels)))
# All previous LOCAL link labels ending up as real bare paragraph tails now.
labels=defaultdict(set)
for p in old.rglob('*.md'):
    for l in p.read_text().splitlines():
        for label,href in re.findall(r'\[([^]\n]+)\]\(([^\s)]+)\)',l):
            if '://' not in href and len(label.strip())>=6 and not href.startswith('#'):
                labels[label.strip()].add(str(p.relative_to(old))+'=>'+href)
naked=[]
for p,b in md.items():
    for num,l in enumerate(b.splitlines(),1):
        if not l.endswith(('。','.')) or l.startswith(('#','|','<','[')):continue
        s=l.rstrip('。.')
        for piece in re.split(r'[。；]',s)[-3:]:
            z=piece.strip()
            if z in labels:naked.append((short(p),num,z,' | '.join(sorted(labels[z])[:2])))
pubrefs={
'private host/path':r'/home/|/Users/|/tmp/|/mnt/|/root/|ssh://|git@|~/|localhost|127\.0\.0\.1',
'private source/query':r'\b(?:atrex|athanor|b300kb|query\.sh|KernelSchema|AKA|Athanor)\b|(?:get|cells)\s+[cipq]:|git\s+(?:clone|fetch|pull)|submodule\s+update|邻仓|内网|私有仓|授权接口',
'possible external prerequisite':r'需(?:要)?(?:先)?(?:到|向|从).{0,10}(?:取得|下载|登录|申请)|登录|凭据|API.?key|令牌|密码|库外|回原(?!子)|见原(?!子)|查原(?!子)',
}
for p in fs:
    for num,l in enumerate(p.read_text().splitlines(),1):
        for k,r in pubrefs.items():
            for m in re.finditer(r,l,re.I):scans.append((short(p),num,k,m.group(),l[max(0,m.start()-43):m.end()+64]))
out('directory_coverage',['directory_index','direct_children','linked_children','missing_local_children','number_only_labels'],directories)
out('page_coverage',['page','lines','explicit_anchors','rendered_tables','local_links'],docmedia)
out('external_review',['file','line','class','hit','context'],scans)
out('bare_internal_candidates',['new_file','line','literal_tail','baseline_local_destination'],naked)
out('external_urls',['file','url'],external)
out('syntax_issues',['file','problem_or_rendered','target_or_source'],issues)
types=Counter(p.suffix for p in fs)
print(json.dumps(dict(files=len(fs),md=len(md),entry=len(eid),dirs=len(parents),file_types=types,external=len(external),external_distinct=len({h for _,h in external}),tokens=total,unindexed=indexMiss,syntax=issues,bare=len(naked),external_scan=Counter(x[2] for x in scans)),ensure_ascii=False,indent=2))
