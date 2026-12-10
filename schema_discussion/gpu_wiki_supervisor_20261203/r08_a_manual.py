"""Check every linked ISA anchor against the exact toolkit release used for the assembly probes."""
import hashlib
import sys
import re
import urllib.request
from bs4 import BeautifulSoup
from r08_a_build import ROWS, DISC, table
URL="https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html"
EXTRA=["tcgen05-issue-granularity","tcgen05-data-path-layout-d","tcgen05-tensor-memory-ld-st-access-restrictions","tcgen05-packing-formats-mat-d","tcgen05-tensor-memory-ld-st-packing-unpacking","tcgen05-instuction-desc-kind-tf32-f16-f8f6f4","tcgen05-mma-scale-valid-comb-detail","tcgen05-kind-shapes","data-movement-and-conversion-instructions-cp-async-bulk-tensor","parallel-synchronization-and-communication-instructions-mbarrier-phase-completion","tcgen05-special-sync-operations-fence"]
if __name__=="__main__":
 with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(URL,timeout=25) as r:
    b=r.read()
 s=BeautifulSoup(b,"html.parser")
 anchors=sorted(set(x[2] for x in ROWS).union(EXTRA));arr=[]
 for a in anchors:
    n=s.find(id=a)
    if n is None:
        print("MISSING",a,[x["id"] for x in s.select("[id]") if a.split("-")[-1] in x["id"]][-26:]);continue
    t=" ".join(n.stripped_strings)
    header=n.find(re.compile('h[1-6]'))
    arr.append([a,(" ".join(header.stripped_strings) if header else t.split("")[0]).replace("",""),URL+"#"+a,hashlib.sha256(b).hexdigest(),len(b)])
    if any(k in sys.argv[1:] for k in [a,"all"]): 
        for word in ("ashift","Precision","Input Scale", "Target ISA Notes","with .ashift"):
            i=next((m.start() for m in re.finditer(re.escape(word),t) if m.start()>len(t)*0.2),-1)
            if i>=0:print(a,word,t[max(i-100,0):i+480])
 table(DISC/"r08_a_manual.tsv",["anchor","original_chapter","fixed_url","html_sha256","html_bytes"],arr)
