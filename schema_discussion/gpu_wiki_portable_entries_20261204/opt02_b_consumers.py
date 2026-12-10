"""Read fixed Git blobs for tracked live modules, docs, bundled cases and archives."""
import csv
from collections import Counter,defaultdict
from pathlib import Path
import re
import subprocess

D=Path(__file__).resolve().parent
R=D.parents[1]
REV="8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af"
patterns={
    "GPU Wiki name":r"(?<![A-Za-z0-9])gpu[_-]wiki(?:[/\s.]|$)|GPU Wiki|gpu wiki",
    "AKA/ATH checkout":r"atrex[-_]kernel[-_]agent|athanor|(?<![a-zA-Z])b300kb|AKA_experiment|aka[-_]cuda[-_]operator[-_]library",
    "AKA/ATH word":r"(?<![A-Za-z0-9_])(?:AKA|ATH)(?![A-Za-z0-9_])",
    "bundled operator batch":r"aka[-_](?:cuda[-_]operators[-_]|four[-_]problems[-_])",
    "external eval SDK":r"atrex[-_](?:gateway[-_]client|bench)|harness.{1,4}atrex|agate[-_ ]SDK",
    "fixed/adjacent host path":r"/(?:home/shaohanyong[.]shy|Users/hanyong)/|\.\./(?:Atrex|AKA_|athanor|gpu[_-]wiki)|(?:CHECKOUT|REPO_ROOT|repo_root|ROOT)\.parent\s*/|git\s+clone|\$\{?(?:AKA|ATH|ATREX|B300KB)_(?:ROOT|DIR|PATH)",
}
compiled={name:re.compile(value,re.I) for name,value in patterns.items()}
def cls(s):
    if s.startswith('gpu_wiki/'):return 'wiki-internal'
    if s=='schema_discussion/README.md':return 'archive-index'
    if s.startswith('schema_discussion/'):return 'closed-discussions'
    if s.startswith('report/old/') or '/issues/archive/' in s:return 'archived-research'
    if s.startswith(('kernel_wiki/aka-cuda','kernel_wiki/aka-four','kernel_wiki/annotations')):return 'bundled-operator-snapshots'
    if s.startswith('schema_wiki/') and s!='schema_wiki/README.md':return 'published-schema-examples'
    if s.startswith('kernel_wiki/') and not s.startswith('kernel_wiki/tools/') and s not in ('kernel_wiki/README.md','kernel_wiki/GUIDE.md'):return 'operator-catalog-and-provenance'
    if '/tests/' in s or '/examples/' in s:return 'tests-and-examples'
    return 'live-modules-docs-reports'

def main():
    paths=Counter(); decoded=Counter(); matches=defaultdict(Counter); rows=[]
    tree=subprocess.check_output(['git','ls-tree','-rz',REV],cwd=R).split(b'\0')
    with subprocess.Popen(['git','cat-file','--batch'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE) as git:
        for entry in tree:
            if not entry:continue
            info,name=entry.split(b'\t',1);name=name.decode(); clsname=cls(name); paths[clsname]+=1
            if clsname=='closed-discussions':continue
            sha=info.split()[-1]; git.stdin.write(sha+b'\n');git.stdin.flush()
            n=int(git.stdout.readline().split()[2]); raw=git.stdout.read(n);assert git.stdout.read(1)==b'\n'
            if b'\0' in raw:continue
            try: lines=raw.decode('utf-8').splitlines()
            except UnicodeDecodeError:continue
            decoded[clsname]+=1
            for namepat,reg in compiled.items():
                nums=[str(i) for i,t in enumerate(lines,1) if reg.search(t)]
                if nums:
                    matches[clsname][namepat]+=1
                    rows.append([clsname,name,namepat,len(nums),','.join(nums)])
        git.stdin.close()
    with (D/'opt02_b_consumer_hits.tsv').open('w') as o:
        wr=csv.writer(o,delimiter='\t',lineterminator='\n')
        wr.writerow(['scope','path','selector','lines','line_numbers']);wr.writerows(rows)
    with (D/'opt02_b_consumer_counts.tsv').open('w') as o:
        wr=csv.writer(o,delimiter='\t',lineterminator='\n')
        wr.writerow(['scope','all_tracked_paths','utf8_blobs_scanned',*patterns])
        for c in sorted(paths):
            wr.writerow([c,paths[c],decoded[c],*(matches[c][k] for k in patterns)])
    print(dict(paths))
if __name__=='__main__':
    main()
