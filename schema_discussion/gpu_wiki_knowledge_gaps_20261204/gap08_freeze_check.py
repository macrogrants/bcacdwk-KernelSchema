"""Check a standalone, regular-file-only GPU Wiki export against the current publishing tree."""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict, deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

sys.path.insert(0, '/tmp/gpu-wiki-r06-cmarkgfm')
from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options

D = Path(__file__).resolve().parent
SOURCE = D.parents[1] / 'gpu_wiki'
parser = argparse.ArgumentParser()
parser.add_argument('export', type=Path)
parser.add_argument('--record', action='store_true')
args = parser.parse_args()
root = args.export.resolve()
assert root != SOURCE.resolve() and not root.is_relative_to(SOURCE.parent)
assert {p.name for p in root.parent.iterdir()} == {root.name}, 'snapshot has a neighbour'
assert not any((p / '.git').exists() for p in [root, *root.parents])
entries = sorted(root.rglob('*'))
assert all(not x.is_symlink() and not x.name.startswith('.') for x in entries)
files = [p for p in entries if p.is_file()]
dirs = [root, *(p for p in entries if p.is_dir())]
assert len(files) + len(dirs) == len(entries) + 1

def hash_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def read_table(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def save(name, head, rows):
    with (D / name).open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(head)
        writer.writerows(rows)

class Doc(HTMLParser):
    def __init__(self, p):
        super().__init__()
        self.ids = []
        self.urls = []
        self.images = []
        self.feed(github_flavored_markdown_to_html(p.read_text(), options=Options.CMARK_OPT_UNSAFE))

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            self.ids.append(d['id'])
        if 'href' in d:
            self.urls.append(d['href'])
        if tag == 'img':
            self.images.append(d.get('src', ''))

docs = {p: Doc(p) for p in files if p.suffix == '.md'}
seen_e = {}
links = []
errors = []
ext = []
nav = defaultdict(set)
types = Counter()
inventory = []
text_forbidden = re.compile(r'/home/|/Users/|schema_discussion|atrex-kernel-agent|athanor/|(?<![A-Za-z])FastPair|gpu_wiki_(?:gap_)?collect|gap0[1-9]_[ab]|tools/query\.sh|source_record\s*[:=]|[.]git/(?:objects|refs)', re.I)
for p in files:
    rel = p.relative_to(root)
    source = SOURCE / rel
    assert source.is_file() and not source.is_symlink()
    digest = hash_file(p)
    assert digest == hash_file(source), f'publishing tree differs {rel}'
    if p.name == 'README.md':
        role = 'directory index'
    elif p.suffix == '.md':
        role = 'E body'
        e = re.match(r'^(E\d{5})-[a-zA-Z0-9-]+\.md$', p.name).group(1)
        assert e not in seen_e and p.read_text().splitlines()[0].startswith('# ' + e), p
        assert e[1] in {'hardware':'1','microbench':'2','profile':'4','programming':'56789'}[rel.parts[0]]
        seen_e[e] = p
    elif p.suffix == '.tsv':
        role = 'E table'
        with p.open(newline='') as f:
            content = list(csv.reader(f, delimiter='\t'))
        assert len(content) > 1 and len(set(content[0])) == len(content[0]), rel
        if len({len(row) for row in content}) != 1:
            errors.append((str(rel), 'TSV column count'))
    else:
        role = 'example/license'
        assert (rel.parts[0] == 'examples' or 'LICENSE' in p.name) and p.suffix in {'.cu','.py','.ptx','.sass','.txt','.json','.csv'}, rel
    # All current publishable assets are UTF-8 text, including the independent SASS example.
    t = p.read_text()
    if text_forbidden.search(t):
        errors.append((str(rel),text_forbidden.search(t).group()))
    types[role] += 1
    inventory.append((str(rel),role,p.stat().st_size,digest))
assert set(p.relative_to(root) for p in files) == {p.relative_to(SOURCE) for p in SOURCE.rglob('*') if p.is_file()}
for p, d in docs.items():
    if len(set(d.ids)) != len(d.ids):
        errors.append((str(p.relative_to(root)), 'duplicate anchor'))
    if d.images:
        errors.append((str(p.relative_to(root)), 'embedded image '+','.join(d.images)))
    for u in d.urls:
        url = urlsplit(u)
        if url.scheme or url.netloc:
            if url.scheme not in ('http','https') or not url.hostname or url.hostname in ('localhost','127.0.0.1') or url.path.lower().endswith(('.png','.svg','.jpg','.webp','.jpeg')):
                errors.append((str(p.relative_to(root)),u))
            ext.append((str(p.relative_to(root)),u))
            continue
        dest = (p.parent / unquote(url.path)).resolve() if url.path else p
        anchor = unquote(url.fragment)
        if not dest.is_relative_to(root) or not dest.is_file() or (anchor and (dest not in docs or anchor not in docs[dest].ids)):
            errors.append((str(p.relative_to(root)),u))
            continue
        nav[p].add(dest)
        links.append((str(p.relative_to(root)),str(dest.relative_to(root)),anchor))
for p in dirs:
    index = p/'README.md'
    assert index in docs, p
    for child in p.iterdir():
        if child == index:
            continue
        dest = child/'README.md' if child.is_dir() else child
        if dest not in nav[index]:
            errors.append((str(index.relative_to(root)),f'missing direct child {dest.relative_to(root)}'))
for p in files:
    if p.suffix == '.tsv':
        owner = seen_e.get(p.name.split('-')[0])
        assert owner and owner.parent == p.parent, p
        if p not in nav[owner]:
            errors.append((str(owner.relative_to(root)),f'side table unlinked {p.name}'))
reachable = {root/'README.md'}
todo = deque(reachable)
while todo:
    p = todo.popleft()
    for nxt in nav[p] - reachable:
        reachable.add(nxt)
        todo.append(nxt)
assert not errors, json.dumps(errors[:100],ensure_ascii=False)
assert reachable == set(files), [p.relative_to(root) for p in set(files)-reachable]

orders = read_table(D/'gap03_a_actions.tsv')
r6 = {r['work_order']:r for r in read_table(D/'gap06_a_r45_tickets.tsv')}
configs = {'R04A':('gap04_a_orders.tsv','work_order','actual_primary_path_anchor'),'R04B':('gap04_b_actions.tsv','工单','正式 Wiki 落点'),'R05A':('gap05_a_orders.tsv','order','landing'),'R05B':('gap05_b_orders.tsv','order','wiki_destination')}
# Use the recorded schema for each writing round.
completed = {}
extras = []
for owner,(name,id_key,where) in configs.items():
    records = read_table(D/name)
    for r in records:
        key = r[id_key]
        if key not in r6 or r6[key]['owner'] != owner:
            extras.append((key,owner,r[where]))
        else:
            assert key not in completed
            completed[key]=(owner,r[where])
assert set(r6)==set(completed)=={r['work_order'] for r in orders}
assert {k for k,owner,a in extras}=={'DL-extra','GRP-extra','NIB'} and len(extras)==3
receipts=[]
def page_anchor(w):
    path,anchor=w.split('#',1)
    f=root/path
    assert f in docs and anchor in docs[f].ids,w
    return f
for r in orders:
    k=r['work_order']
    owner, actual=completed[k]
    f=page_anchor(r['primary_wiki_path_anchor'])
    page_anchor(actual)
    fr6=page_anchor(r6[k]['current_page'])
    assert owner == r['owner'] == r6[k]['owner'] and fr6==f
    receipts.append([k,owner,r['inputs'],r['primary_wiki_path_anchor'],actual,r6[k]['current_page'],hash_file(f)])
for extra,owner,actual in extras:
    f = page_anchor(actual)
    base = extra.removesuffix('-extra')
    receipts.append([extra,owner,'supplement to '+base,'within '+base,actual,r6[base]['current_page'],hash_file(f)])
candidates = read_table(D/'gap03_a_candidates.tsv')
by_key = {r['work_order']:r for r in orders}
edges = {(q['input_key'],k) for q in candidates for k in q['work_orders'].split(',') if k}
assert edges == {(k,r['work_order']) for r in orders for k in r['inputs'].split()}
assert len(candidates)==103 and len(edges)==116 and len({a for a,b in edges})==95
routes=[]
for q in candidates:
    targets=[k for k in q['work_orders'].split(',') if k]
    frozen=[]
    for k in targets:
        loc=r6[k]['current_page']
        f=page_anchor(loc)
        frozen.append(loc+' @ '+hash_file(f))
    routes.append([q['input_key'],q['r03_disposition'],','.join(targets),' | '.join(frozen),q['baseline_answer_or_limit'] if not targets else ''])
summary={'snapshot':str(root),'files':len(files),'directories':len(dirs),'types':types,'E_per_domain':dict(Counter(p.relative_to(root).parts[0] for p in seen_e.values())),'readmes':len(dirs),'unique_E':len(seen_e),'rendered_local_links':len(links),'with_fragment':sum(bool(x[2]) for x in links),'explicit_anchors':sum(len(d.ids) for d in docs.values()),'direct_readme_children_checked':len(entries)-len(dirs),'reachable_files':len(reachable),'external_citation_occurrences':len(ext),'external_citations':len(set(x[1] for x in ext)),'root_source_identical_file_hashes':len(inventory),'R03_R04_R05_R06_R08_joined_orders':Counter(r['owner'] for r in orders),'R03_candidates':103,'R03_to_orders_edges':116,'R03_candidates_with_orders':95,'R03_already_or_hold_only':8,'R05_extra_landings_within_existing_orders':3,'private_path_matches':0,'embedded_images':0,'invalid_links_or_anchors':0}
if args.record:
    save('gap08_final_sha256.tsv',['wiki_path','role','bytes','sha256'],inventory)
    save('gap08_final_candidates.tsv',['R03_input','R03_decision','orders','R08_file_anchors_and_SHA','existing_or_withheld_scope'],routes)
    save('gap08_final_orders.tsv',['R03_order','owner','R03_inputs','R03_planned_anchor','R04_or_R05_done_anchor','R06_checked_anchor','R08_file_sha256'],receipts)
    save('gap08_final_links.tsv',['from','to','fragment'],links)
    save('gap08_final_outlinks.tsv',['from','public_citation'],ext)
    (D/'gap08_final_checks.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
