from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote,urlsplit
from collections import Counter
import csv, hashlib, json, posixpath, shlex, subprocess, sys

D=Path(__file__).resolve().parent
freeze=json.loads((D/"audit3_final_freeze.json").read_text())
sys.path.insert(0,"/tmp/gpu-wiki-r06-cmarkgfm")
from cmarkgfm import github_flavored_markdown_to_html as gfm
from cmarkgfm.cmark import Options
def read(name):
    return list(csv.DictReader((D/name).open(),delimiter="\t"))
def contents(path):
    return subprocess.check_output([freeze["offline_reader"],"cat "+shlex.quote(path)],text=True)
class Render(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=set();self.links=[];self.active=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:self.ids.add(a["id"])
        if tag=="a" and a.get("href"):self.links.append([a["href"],""]);self.active=True
    def handle_endtag(self,tag):
        if tag=="a":self.active=False
    def handle_data(self,data):
        if self.active:self.links[-1][1]+=data
inputs=[]
for r in read("audit3_final_directory_routes.tsv"):
    inputs.append(("R2B",r["given_dir"],r["selected_visible_label"],r["selected_body_anchor"].partition("#")[2],[]))
for r in read("audit3_final_new_routes.tsv"):
    inputs.append(("R3B",r["given_dir"],r["visible_label"],r["target"].partition("#")[2],[]))
for r in read("audit3_fix_a_routes.tsv"):
    inputs.append(("R3A",r["start_directory"],r["visible_link"],r["direct_href"].partition("#")[2],json.loads(r["checked_fragment_text"])))
with (D/"audit3_final_isolated_routes.tsv").open("w") as f:
    wr=csv.writer(f,delimiter="\t",lineterminator="\n");wr.writerow(["group","first_read","visible_link","next_read","anchor","readme_sha256","body_sha256","unrelated_bodies"])
    for group,leaf,label,frag,points in inputs:
        first=leaf+"/README.md"
        idx=contents(first)
        doc=Render();doc.feed(gfm(idx,options=Options.CMARK_OPT_UNSAFE))
        u,=[href for href,txt in doc.links if txt==label]
        parsed=urlsplit(u);assert parsed.fragment==frag
        body=posixpath.normpath(leaf+"/"+unquote(parsed.path));raw=contents(body)
        assert '<a id="'+frag+'"></a>' in raw
        section=raw.split('<a id="'+frag+'"></a>',1)[1].split('<a id=',1)[0]
        assert all(token in section for token in points),(group,frag,points)
        wr.writerow((group,first,label,body,frag,hashlib.sha256(idx.encode()).hexdigest(),hashlib.sha256(raw.encode()).hexdigest(),0))
print(dict(Counter(row[0] for row in inputs)),sum(1 for _ in inputs),"pairs of separate file reads in final offline read-only mount")
