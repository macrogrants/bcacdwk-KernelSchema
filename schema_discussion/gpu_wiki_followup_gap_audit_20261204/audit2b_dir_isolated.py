import csv,hashlib,json,shlex,subprocess,sys
from pathlib import Path,PurePosixPath
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import posixpath
sys.path.insert(0,"/tmp/gpu-wiki-r06-cmarkgfm")
from cmarkgfm import github_flavored_markdown_to_html as gfm
from cmarkgfm.cmark import Options
D=Path(__file__).resolve().parent
start=json.loads((D/"audit2b_freeze.json").read_text())["offline_reader"]
def get(p):return subprocess.check_output([start,"cat "+shlex.quote(p)],text=True)
class Links(HTMLParser):
    def __init__(self):super().__init__();self.entries=[];self.active=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="a" and "href" in a:self.active=True;self.entries.append([a["href"],""])
    def handle_data(self,data):
        if self.active:self.entries[-1][1]+=data
    def handle_endtag(self,tag):
        if tag=="a":self.active=False
items=list(csv.DictReader((D/"audit2b_directory_routes.tsv").open(),delimiter="\t"))
with (D/"audit2b_isolated_reads.tsv").open("w") as dest:
    w=csv.writer(dest,delimiter="\t",lineterminator="\n")
    w.writerow(("first_read","first_md_sha256","selected_label","second_read","body_sha256","anchor","unrelated_bodies_opened"))
    for item in items:
        leaf=item["given_dir"];rm=leaf+"/README.md";idx=get(rm);doc=Links();doc.feed(gfm(idx,options=Options.CMARK_OPT_UNSAFE))
        url,=[u for u,label in doc.entries if label==item["selected_visible_label"]]
        parsed=urlsplit(url)
        path=posixpath.normpath(leaf+"/"+unquote(parsed.path));frag=unquote(parsed.fragment)
        body=get(path);assert f'<a id="{frag}"></a>' in body
        w.writerow((rm,hashlib.sha256(idx.encode()).hexdigest(),item["selected_visible_label"],path,hashlib.sha256(body.encode()).hexdigest(),frag,0))
print(len(items),"given leaf README reads +",len(items),"selected body reads inside network-disabled chroot")
