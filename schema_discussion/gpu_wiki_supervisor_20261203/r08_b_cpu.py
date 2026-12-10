"""Regenerate all nine analysis tables and seven figures from the published B300 study on CPU."""
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from r08_b_fetch import MORAL, asset, tree
from r08_b_reports import DISC, ROOT, table

def main():
    repo=ROOT.parent.parent
    paths=sorted(p for p in tree(MORAL) if p.endswith(".py") and p not in ["tests/test_protocol.py","scripts/pilot.py"])
    with ThreadPoolExecutor(max_workers=3) as pool: fetched=list(pool.map(asset,[(MORAL,p) for p in paths]))
    table("r08_b_cpu_assets.tsv","repo commit path git_blob sha256 bytes local_relative_to_h3 project_license".split(),fetched)
    with tempfile.TemporaryDirectory(prefix="r08_b_cpu_",dir=DISC) as tmp:
        out=Path(tmp)/"analysis"
        subprocess.run([sys.executable,"-B",str(repo/"analysis/analyze.py"),"--study",str(ROOT),"--output",str(out)],check=True,capture_output=True)
        rows=[]
        for p in sorted((ROOT/"analysis").iterdir()):
            rebuilt=out/p.name
            if p.suffix not in (".csv",".svg"):continue
            a,b=p.read_bytes(),rebuilt.read_bytes()
            h=lambda d:hashlib.sha256(d).hexdigest()
            rows.append([p.name,len(a),h(a),len(b),h(b),"identical bytes" if a==b else "different"])
        table("r08_b_cpu_reproduction.tsv","author_product author_bytes author_sha256 replay_bytes replay_sha256 status".split(),rows)
        assert len(rows)==16 and all(x[-1]=="identical bytes" for x in rows)
        print(len(rows),"identical. Python",sys.version.split()[0])
if __name__=="__main__":main()
