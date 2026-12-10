"""Look for old bindings in a full export plus concurrent active host edits. Git is read only."""
import base64
import collections
import csv
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile

host, gitdir = map(Path, sys.argv[1:3])
out = Path(__file__).parent
ref = '8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af'
raw = subprocess.check_output(['git','--no-optional-locks','-C',gitdir,'ls-tree','-r','--name-only','-z',ref,'--','gpu_wiki'])
old = {PurePosixPath(p.decode()).relative_to('gpu_wiki') for p in raw.split(b'\0') if p}
dirs = sorted({d for x in old for d in x.parents if str(d)!='.'},key=str)
def scope(s):
    if s.startswith('schema_discussion/'):return 'tracked-history'
    if s.startswith(('report/old/','schema_extract/issues/archive/')):return 'archived-research'
    if s.startswith(('kernel_wiki/aka-','kernel_wiki/annotations/')):return 'bundled-operators'
    if s.startswith('schema_wiki/') and s!='schema_wiki/README.md':return 'published-schemas'
    if '/tests/' in s or '/examples/' in s:return 'tests-and-examples'
    return 'host'
folder_parts={'hardware','profile','programming','microbench'}
def normalized(s):
    return str(s).lower().replace('_','-')
grp = {
 'old-qualified-file-and-variants': {normalized(p.with_suffix('')) for p in old if len(p.parts)>1},
 'old-filename-and-variants':{normalized(p.name).replace('.md',ext) for p in old if p.name!='README.md' for ext in ('.md','.markdown','.html')},
 'old-directory-and-variants':{normalized(p) for p in dirs if len(p.parts)>1},
 'wiki-name-or-construction':{'gpu-wiki','gpu/wiki','gpu wiki','gpuwiki','wiki/gpu','wiki-gpu','wiki gpu'},
 'single-component-term':{normalized(p.name) for p in dirs},
 'source-platform-or-private-locator':{'aka','ath','athanor','atrex','aka-experiment','atrex-kernel','atrex-gateway'}
}
fixpath=re.compile(rb"""%2f|%5c|["'][ \t]*(?:[/,])[ \t]*["']""",re.IGNORECASE)
translate=bytes.maketrans(b'ABCDEFGHIJKLMNOPQRSTUVWXYZ_\\',b'abcdefghijklmnopqrstuvwxyz-/')
suffixes={'.gz','.zip','.pdf','.pptx','.png','.jpg','.svgz','.woff','.woff2','.otf','.ttf','.pyc','.so'}
summary=collections.defaultdict(collections.Counter)
totals=collections.Counter()
scanned=collections.Counter()
details=[]
with tempfile.TemporaryDirectory(prefix='opt07-normalized-') as tmp:
    normalized_root=Path(tmp)/'text'; normalized_root.mkdir()
    for path in host.rglob('*'):
        rel=path.relative_to(host)
        if not (path.is_file() or path.is_symlink()) or rel.parts[0]=='gpu_wiki':continue
        cls=scope(str(rel)); totals[cls]+=1
        if path.suffix.lower() in suffixes: continue
        raw=str(path.readlink()).encode() if path.is_symlink() else path.read_bytes()
        if b'\0' in raw:continue
        try: raw.decode('utf-8')
        except UnicodeDecodeError:continue
        # Preserve physical lines. Normalise the literal segments of join/path expressions and URL slashes.
        if b'"' in raw or b"'" in raw or b'%' in raw:raw=fixpath.sub(b'/',raw)
        raw=raw.translate(translate)
        if b'//' in raw:raw=re.sub(rb'/{2,}',b'/',raw)
        dest=normalized_root/rel; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(raw)
        scanned[cls]+=1
    for category,patterns in grp.items():
        pat=Path(tmp)/'patterns'
        is_re=category in {'source-platform-or-private-locator','single-component-term'}
        if is_re:
            pat.write_text('(?:^|[^a-z0-9])(?:'+'|'.join(re.escape(p) for p in sorted(patterns))+')(?:$|[^a-z0-9])\n')
        else:
            pat.write_text('\n'.join(sorted(patterns))+'\n')
        args=['rg','--no-config','--hidden','--no-ignore','--no-unicode','-f',str(pat)]
        if not is_re:args+=['-F']
        archive=subprocess.run([*args,'-l','--null','schema_discussion'],cwd=normalized_root,capture_output=True)
        assert archive.returncode in (0,1),archive.stderr
        summary['tracked-history'][category]=len([p for p in archive.stdout.split(b'\0') if p])
        call=subprocess.Popen([*args,'--json','-g','!schema_discussion/**','.'],cwd=normalized_root,stdout=subprocess.PIPE)
        seen=set()
        for line in call.stdout:
            event=json.loads(line)
            if event['type']!='match':continue
            data=event['data']; name=data['path']['text'].removeprefix('./'); cls=scope(name); seen.add(name)
            if category=='single-component-term' or (category=='source-platform-or-private-locator' and cls not in {'host','tests-and-examples'}):continue
            for hit in dict.fromkeys(m['match'].get('text') or base64.b64decode(m['match']['bytes']).decode('utf-8','ignore') for m in data['submatches']):
                details.append((category,cls,name,data['line_number'],hit.strip(' /-,:([]')[:170]))
        assert call.wait() in (0,1)
        for item in seen:summary[scope(item)][category]+=1
with (out/'opt07_b_consumer_hits.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['selector','scope','file','line','normalised_match']); w.writerows(sorted(details))
print(json.dumps({'revision':ref,'old_paths':len(old),'old_directories':len(dirs),'patterns':{k:len(v) for k,v in grp.items()},
                  'host_files':totals,'utf8_scanned':scanned,'matched_files_by_scope':summary},indent=2))
