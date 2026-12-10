from r16_a2_db import DB
from r16_a2_core import *
import sqlite3
def run():
    c=sqlite3.connect('file:'+str(DB)+'?mode=ro&immutable=1',uri=True);c.row_factory=sqlite3.Row;out=[]
    for z in c.execute("select h.*,s.raw,s.license_basis from h join sources s using(repo,path,blob) where path in ('ATTRIBUTIONS-Python.md','ATTRIBUTIONS-CPP.md')"):
        p=z['path'];src=z['raw'].splitlines();lo,hi=z['lo'],z['hi'];t='\n'.join(src[lo-1:hi]);assert 1<=lo<=hi<=len(src) and 'SPDX' in '\n'.join(src[:8])
        assert 'license' in (' '.join(src[:160])).lower()
        hdr=next((s.strip('# ') for s in reversed(src[:lo]) if re.match(r'^#{1,5} ',s)),p)
        # Whole-file role comes from the actual provenance of all blocks, not a text hit on "GPU" or "copy".
        ctx='\n'.join(src[max(0,lo-6):min(len(src),hi+6)]).lower()
        description='第三方著作权、依赖与使用条款'
        if t.strip().startswith(('The NVIDIA CUDA Toolkit provides command-line','NVIDIA Nsight Development Platform, Visual Studio Edition')):description='随 EULA 重复的工具包/Visual Studio 环境产品功能简介，无 CLI 参数、GPU 或原报告'
        else:assert re.search(r'licen[cs]|copyright|clauses|redistribut|warrant|liabilit|source|software|notice|permission|version|disclaim|contributors|\bthis\b',ctx), (p,lo,hi)
        out.append((z['i'],ROLE,'','NIXL 的固定 '+p+' 在 '+hdr+' 节列'+description+'，这里是该发行的来源文档。',z['repo'],z['revision'],p,z['blob'],lo,hi,digest(t)))
    save('r16_a2_licence_members.tsv.gz','member status primary reason repo revision path blob lo hi sha256',out);print(len(out))
if __name__=='__main__':run()
