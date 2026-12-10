"""Verify local destinations and restore substantive, bidirectional reader paths using the original topic graph."""
from r17_b_compact import W,D,links,idre,archives,write
from r17_b_language import MERGES
from urllib.parse import unquote,urlsplit
from pathlib import Path
from collections import defaultdict
import posixpath,re
def rel(src,dst):
    page,sep,aid=dst.partition('#')
    return (posixpath.relpath(page,posixpath.dirname(src)) if page!=src else '')+(sep+aid)
def trace(src,content):
    out=set()
    for _,uri in links.findall(content):
        u=urlsplit(uri)
        if u.scheme or u.netloc:continue
        name=posixpath.normpath(posixpath.join(posixpath.dirname(src),unquote(u.path))) if u.path else src
        out.add(name)
    return out
def visit(graph):
    seen={'README.md'};stack=['README.md']
    while stack:
        for p in graph.get(stack.pop(),set())-seen:stack.append(p);seen.add(p)
    return seen
def run():
    pages={f.relative_to(W).as_posix():f.read_text() for f in W.rglob('*.md')}
    old=archives();graph={p:trace(p,s)&pages.keys() for p,s in pages.items()}
    receipt=[]; owned=lambda p:p=='README.md' or p.startswith(('programming/','profile/'))
    def linkit(src,dst,caption,force=False):
        dest=dst.partition('#')[0]
        if not owned(src) or dest not in pages:return
        uri=rel(src,dst)
        if (']('+uri+')' in pages[src] if force else dest in graph[src]):return
        s=pages[src].rstrip();added=f'[{caption}]({uri})'
        pages[src]=s+'\n\n'+added+'\n';graph[src].add(dest);receipt.append((src,dst,caption))
    launches='programming/cuda-cpp/launch-and-data-movement.md'
    diag='programming/cute-cpp/diagnosing-instantiation-errors.md'
    bf='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md'
    res='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-resource-and-rollup-checks.md'
    cpp='programming/cuda-cpp/b300-mxfp4-gemm.md'
    ncu='profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md'
    pairs=[(cpp+'#dispatch',ncu+'#launch','到同一历史实例的 capture 查 launch','从报告回查源码的 K 分支'),
    (bf+'#rectangular',res+'#source-p-axes','核 06 号非方阵 action 的实例与 correlation ID','回到非方阵两种 tile 的时长和字节'),
    (diag+'#read-first-failing-predicate','programming/cuda-cpp/target-selection.md#sm80-fp64-warp-count','SM80 warpCount 的通过与拒绝','从此特化继续诊断其他层的失败'),
    (launches+'#current-device','programming/cuda-cpp/communication-requests-and-window-lifetimes.md#net-connect-status','通信成功返回和非空连接何时同时成立','检查 host 线程在调用前选中的设备')]
    for a,b,ab,ba in pairs:
        linkit(a.partition('#')[0],b,ab,True);linkit(b.partition('#')[0],a,ba,True)
    for p in pages:
        if owned(p) and p!='README.md' and not 'README.md' in graph[p]:linkit(p,'README.md#'+('by-tool' if p.startswith('profile/') else 'by-problem'),'返回工具入口' if p.startswith('profile/') else '按编程问题查 Wiki')
    before=visit(graph)
    while True:
        seen=visit(graph);missing={p for p in pages if owned(p)}-seen
        if not missing:break
        additions=[]
        for src in sorted(seen):
            if src not in old or not owned(src):continue
            for dst in trace(src,'\n'.join(old[src])):
                dst=MERGES.get(dst,dst)
                if dst in missing:additions.append((src,dst))
        if not additions:raise ValueError(('unreachable',sorted(missing)))
        # Pick the nearest topic, using the previous editorial relation, then walk outbound before adding more.
        src,dst=min(additions,key=lambda x:(posixpath.dirname(x[0])!=posixpath.dirname(x[1]),x[0]=='README.md',x))
        linkit(src,dst,pages[dst].splitlines()[0].lstrip('# '))
    for p,s in pages.items():
        if owned(p) and s!=(W/p).read_text():(W/p).write_text(s)
    write('navigation.tsv','source target reader_action',receipt)
    print('navigation edges',len(receipt),'originally unreachable B pages',len({p for p in pages if owned(p)}-before))
if __name__=='__main__':run()
