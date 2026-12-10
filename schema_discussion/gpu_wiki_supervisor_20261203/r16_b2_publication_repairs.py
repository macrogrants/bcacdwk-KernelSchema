from r16_b2_core import *
from urllib.parse import urlsplit
def run():
    ranges=defaultdict(dict)
    for r in records('r16_b2_origin_issues.tsv'):
        if r['error']!='interval':continue
        assert 1<=int(r['first'])<=int(r['source_lines'])<int(r['last'])
        for p in r['pages'].split(' | '):ranges[p][r['url']]=re.sub(r'-L\d+$','-L'+r['source_lines'],r['url'])
    from contextlib import contextmanager
    affected={r['page'] for r in records('r16_b2_link_issues.tsv') if r['issue']=='internal link'}
    affected.update(ranges);counts=[]
    for p in sorted(affected):
        with (D/'r16_b2_publish.lock').open('a') as f:
            fcntl.flock(f,fcntl.LOCK_EX);fp=W/p;s=fp.read_text();t=s
            t=t.replace('](git@github.com:','](https://github.com/')
            for a,b in ranges[p].items():t=t.replace(a,b)
            if p.endswith(('device-gemm-input-contracts.md','collective-test-inputs.md','view-construction-and-shape-tests.md')):
                # Raw template syntax can be silently removed as an HTML tag, as well as becoming an accidental protocol link.
                kept=[];tokens=re.compile(r'<a id="[^"]+"></a>|</?(?:code|br|strong)>')
                for l in t.splitlines(keepends=True):
                    if l.startswith('|'):
                        seg=[];last=0
                        for m in tokens.finditer(l):seg.extend((l[last:m.start()].replace('<','&lt;').replace('>','&gt;'),m[0]));last=m.end()
                        seg.append(l[last:].replace('<','&lt;').replace('>','&gt;'));l=''.join(seg)
                    kept.append(l)
                t=''.join(kept)
            if p.endswith(('native-inputs-and-selected-effects.md','documented-constraints-and-use-cases.md','python-dispatch-and-rejection-conditions.md','source-python-call-choices.md')):
                t=re.sub(r'<code>([^<>]*?)</code>',lambda m:'<code>'+m[1].replace('[','&#91;').replace(']','&#93;')+'</code>' if re.search(r'\]\s*\(',m[1]) else m[0],t)
            if t!=s:
                fd,n=tempfile.mkstemp(dir=fp.parent)
                with os.fdopen(fd,'w') as o:o.write(t)
                os.chmod(n,0o644);os.replace(n,fp);counts.append((p,len(s.encode()),len(t.encode())))
    if counts:dump('r16_b2_publication_repairs.tsv','page previous_bytes corrected_bytes',counts)
    print(len(counts))
if __name__=='__main__':run()
