"""Independent old-key / filename / overlap reconciliation. All operations read-only.

    python -B opt02_a_verify.py --whole
    python -B opt02_a_verify.py --whole --published ~/gpu_wiki_portable_work_20261204/gpu_wiki
"""
import argparse
import json
import re
import subprocess
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

from opt02_a_build import D, REV, REPO, MANIFEST, tsv_file

# Parse real anchor markup tokens, not raw Markdown as if it were HTML. E.g. the
# prose "row<M、col<N" is literal Markdown content, not a multi-line HTML element.
TOKEN = re.compile(rb'<a\s+(?:[^>]*?\s)?id=["\'][^"\'<>]+["\'][^>]*>')
class Tag(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]
    def handle_starttag(self,tag,attrs):
        if tag=="a":self.ids.extend(v for k,v in attrs if k=="id")


def raw_ids(data):
    tag=Tag()
    for m in TOKEN.finditer(data):tag.feed(m[0].decode())
    tag.close()
    return tag.ids


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--whole",action="store_true")
    ap.add_argument("--published",type=Path)
    args=ap.parse_args()
    merged=tsv_file(D/"opt02_a_mapping.tsv.gz")
    es=tsv_file(D/"opt02_a_entries.tsv")
    if args.whole:
        merged+=tsv_file(D/"opt02_b_mapping.tsv.gz")
        es+=tsv_file(D/"opt02_b_entries.tsv")
    inventory=tsv_file(MANIFEST)
    originals={r['path'] for r in inventory if args.whole or r['path']=="README.md" or r['path'].startswith(("hardware/","microbench/"))}
    old={(p,"") for p in originals}
    # For independence from the batch reader and page-specific rule tables.
    gitpaths=subprocess.run(["git","-C",str(REPO),"ls-tree","-r","--name-only",f"{REV}:gpu_wiki"],check=True,capture_output=True).stdout.decode().splitlines()
    assert set(gitpaths)=={r['path'] for r in inventory}
    tree={r['path']:r['sha256'] for r in inventory}
    import hashlib
    for p in sorted(originals):
        data=subprocess.run(["git","-C",str(REPO),"cat-file","blob",f"{REV}:gpu_wiki/{p}"],check=True,capture_output=True).stdout
        assert hashlib.sha256(data).hexdigest()==tree[p]
        fragments=raw_ids(data)
        assert len(set(fragments))==len(fragments),p
        old.update((p,f) for f in fragments)
    projected=[(r['old_path'],r['old_fragment']) for r in merged]
    assert len(projected)==len(set(projected))==len(old) and set(projected)==old
    pp={r['path'] for r in es}|{"README.md"}
    assert len({r['id'] for r in es})==len(es)==len(pp)-1
    for row in es:
        assert Path(row['path']).name.startswith(row['id']+'-')
        assert re.fullmatch(r"E[1-9]\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*\.md",Path(row['path']).name)
    required=defaultdict(set)
    for r in merged:
        if r['action']=='remove':
            assert r['reason'] and not(r['new_path'] or r['new_fragment']),r
        else:
            assert r['new_path'] in pp and r['action'] in {'entry','section'},r
            if r['new_fragment']:required[r['new_path']].add(r['new_fragment'])
    checked=0
    if args.published:
        from urllib.parse import unquote
        pr=args.published.resolve(strict=True)
        for p in sorted(pp):
            ids=raw_ids((pr/p).read_bytes())
            assert not (required[p]-set(ids)), (p, sorted(required[p]-set(ids)))
            assert len(set(ids))==len(ids),p
        for a in tsv_file(D/"opt02_a_assets.tsv"):
            assert (pr/a['path']).is_file(),a
        for rd in [pr,*sorted(d for d in pr.rglob("*") if d.is_dir() and ".git" not in d.parts)]:
            doc=rd/"README.md"
            text=doc.read_text()
            known=set()
            for url in re.findall(r'\]\(([^)\n]+)\)',text):
                rel=unquote(url.split("#",1)[0]).removeprefix("./")
                known.add(rel)
            for child in rd.iterdir():
                if child.name in {"README.md",".git"}:continue
                required_link=child.name+"/README.md" if child.is_dir() else child.name
                assert required_link in known,(doc,required_link)
                checked+=1
    print(json.dumps({"old_files":len(originals),"old_fragments":len(old)-len(originals),"old_keys":len(old),
                      "entries":len(es),"missing_or_overlapping_old_keys":0,
                      "missing_target_paths_in_plan":0,"actions":dict(Counter(r['action'] for r in merged)),
                      "delivery_direct_children_checked":checked if args.published else None},ensure_ascii=False))
if __name__=="__main__":main()
