"""Check links written as prose that the renderer may silently turn into text after unescaped HTML."""
from r17_b_compact import *
from r17_b_verify import Parser,owned
import mistune
from concurrent.futures import ProcessPoolExecutor
def check(task):
    p=task
    s=(W/p).read_text();parser=Parser();parser.feed(mistune.create_markdown(escape=False,plugins=['table'])(s));uris=set(parser.links)
    issues=[];fence=''
    for i,l in enumerate(s.splitlines(),1):
        if l.startswith(('```','~~~')):
            if fence and l.startswith(fence):fence=''
            elif not fence:fence=l[:3]
            continue
        if fence:continue
        # URLs inside code examples are not reader links.
        clean=re.sub(r'<code>.*?</code>|`[^`]*`', '',l)
        for n,u in links.findall(clean):
            if (u.startswith(('https://','http://','#','../')) or '.md' in u) and u not in uris:
                issues.append((p,i,n,u))
    return issues
def run():
    pp=sorted(f.relative_to(W).as_posix() for f in W.rglob('*.md') if owned(f.relative_to(W).as_posix()))
    with ProcessPoolExecutor(max_workers=4) as workers:results=[r for subset in workers.map(check,pp) for r in subset]
    write('unrendered_links.tsv','formal_path line label literal_destination',results);print('written links absent from render',len(results));print(results[:15])
if __name__=='__main__':run()
