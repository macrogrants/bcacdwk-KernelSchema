"""Run in an isolated, Git-free exported directory. Only the GFM renderer is an audit dependency."""
from collections import Counter
import csv
from hashlib import sha256
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, '/audit/cmark')
from cmarkgfm import github_flavored_markdown_to_html as gfm
from cmarkgfm.cmark import Options

class Rendered(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.widths, self.label = [], set(), [], None
        self.feed(gfm(path.read_text(), options=Options.CMARK_OPT_UNSAFE))
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if tag == 'a' and 'href' in a:
            self.href, self.label = a['href'], []
        if tag == 'tr':
            self.widths[-1].append(0)
        if tag == 'table':
            self.widths.append([])
        if tag in ('th', 'td'):
            self.widths[-1][-1] += 1

    def handle_endtag(self, tag):
        if tag == 'a' and self.label is not None:
            self.links.append((''.join(self.label), self.href))
            self.label = None

    def handle_data(self, value):
        if self.label is not None:
            self.label.append(value)


def run(argv, cwd, **kw):
    return subprocess.run(argv, cwd=cwd, check=True, text=True, capture_output=True, **kw).stdout

def check(root, host=False):
    wiki = (root / 'gpu_wiki' if host else root).resolve()
    peer = root.parent
    assert list(peer.iterdir()) == [root]
    assert not (root/'.git').exists() and not Path('/home/shaohanyong.shy').exists()
    try:
        socket.create_connection(('192.0.2.1', 443), .5)
    except OSError as e:
        assert e.errno == 101, e
        unreachable = str(e)
    else:
        raise AssertionError('network reachable')
    if host:
        assert ('GPU Wiki', 'gpu_wiki/README.md') in Rendered(root/'README.md').links
    files = set(p for p in wiki.rglob('*') if p.is_file())
    assert not any(p.is_symlink() for p in wiki.rglob('*'))
    with open('/audit/manifest.tsv') as manifest:
        expected = {wiki/r['path']: (int(r['bytes']),r['sha256']) for r in csv.DictReader(manifest,delimiter='\t')}
    assert set(expected)==files and len(files)==327
    for p,(n,h) in expected.items():
        raw=p.read_bytes()
        assert (len(raw),sha256(raw).hexdigest())==(n,h),p
    all_docs = {p: Rendered(p) for p in files if p.suffix=='.md'}
    all_links, remote, direct = Counter(), Counter(), {}
    for p,doc in all_docs.items():
        assert all(rows and len(set(rows))==1 for rows in doc.widths),p
        for label,href in doc.links:
            assert label.strip(),(p,href)
            u=urlsplit(href)
            if u.scheme:
                assert u.scheme=='https', href
                remote[href]+=1
                continue
            q=(p.parent/unquote(u.path)).resolve() if u.path else p
            assert q in files and q.is_relative_to(wiki) and not u.netloc, (p,href)
            assert not u.fragment or unquote(u.fragment) in all_docs[q].ids, (p,href)
            all_links[p]+=1
            if p.name=='README.md':
                direct.setdefault(p.parent,set()).add(q)
    edges=0
    for directory,targets in direct.items():
        children={p/'README.md' if p.is_dir() else p for p in directory.iterdir() if p!=directory/'README.md'}
        assert children<=targets,(directory,children-targets)
        edges += len(children)
    queue,seen=[wiki/'README.md'],set()
    while queue:
        page=queue.pop()
        if page in seen: continue
        seen.add(page)
        if page.name=='README.md':
            queue.extend(direct[page.parent])
    assert seen==files and edges==326
    entries=[p for p in files if re.fullmatch(r'E[0-9]{5}-[a-z0-9-]+\.md',p.name)]
    assert len({p.name[:6] for p in entries})==len(entries)==205
    all_tables={}
    for table in sorted(files):
        if table.suffix != '.tsv': continue
        with table.open(newline='') as f: rows=list(csv.DictReader(f,delimiter='\t'))
        assert rows and all(None not in row and None not in row.values() for row in rows), table
        all_tables[table]=rows
    query = next(rows for p,rows in all_tables.items() if p.name.startswith('E20101-'))
    match=[r for r in query if (r['kind'],r['cta_group'],r['a_source'],r['m'],r['k'],r['operation'],r['n'])==('f16','1','smem','32','16','ws','128')]
    assert len(match)==1 and float(match[0]['cycles'])==44
    expected_cmd={
        'scale_layout.py': 'storage=1024 B','sass_offsets.py blockscaled.ptx probe_excerpt.sass':'first_relative_pc=0xb0',
        'mxfp4_writeback.py':'body=9 tail=15','fmha_contract.py':'2.671875','moe_rounding.py':'1.09375',
        'ncu_action.py':'1307.584','ncu_action.py --windows windows.csv':'3.5','ncu_classifier.py':'D-medium',
        'ncu_classifier.py store_metrics.json':'"D", "medium"','warp_addresses.py':'K_split_half'}
    runs={}
    for path in (wiki/'examples').glob('*/README.md'):
        for line in path.read_text().splitlines():
            if not line.startswith('python3 '):continue
            cmd=line[len('python3 '):]
            if cmd not in expected_cmd: continue
            # -I -S deliberately remove the user site, PYTHONPATH and installed extensions.
            data=run([sys.executable,'-I','-S','-B',*cmd.split()],path.parent)
            assert expected_cmd[cmd] in data, (cmd,data)
            runs[cmd]=data.rstrip()
    assert runs.keys()==expected_cmd.keys(), runs.keys() ^ expected_cmd.keys()
    result=dict(root=str(root),manifest_sha256=sha256(Path('/audit/manifest.tsv').read_bytes()).hexdigest(),
                network_probe=unreachable,files=len(files),entries=len(entries),directories=len(direct),
                reachable=len(seen),direct_children=edges,rendered_md=len(all_docs),local_links=all_links.total(),
                anchors=sum(len(d.ids) for d in all_docs.values()),gfm_tables=sum(len(d.widths) for d in all_docs.values()),
                data_tables=len(all_tables),data_rows=sum(map(len,all_tables.values())),model_query=match[0],
                optional_urls=remote,runs=runs)
    if host:
        for script in ('schema_design/design_schema.py','schema_implement/implement_kernel.py',
                       'schema_optimize/optimize_schema.py','schema_workflow/workflow.py','schema_template/check_yaml.py'):
            assert 'usage:' in run([sys.executable,'-B',str(root/script),'--help'], root)
        catalog=root/'kernel_wiki/tools/catalog.py'
        listed=json.loads(run([sys.executable,'-I','-S',str(catalog),'list','--origin','AKA','--json'],root))
        item=json.loads(run([sys.executable,'-I','-S',str(catalog),'show','fmha_bf16','--json'],root))
        result['catalog']={'aka_entries':len(listed),'detail':item['id'],'origin':item['solution_origin']}
    return result

if __name__=='__main__':
    print(json.dumps(check(Path(sys.argv[1]), len(sys.argv)>2), ensure_ascii=False, indent=2))
