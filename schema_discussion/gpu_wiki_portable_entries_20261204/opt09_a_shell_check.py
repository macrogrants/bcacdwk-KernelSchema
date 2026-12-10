"""Parse every shell fence and the rocprofv3 parameter examples without executing the workloads."""
from pathlib import Path
import csv,hashlib,subprocess,re,sys,json
import mistune

d=Path(__file__).resolve().parent
wiki=Path(sys.argv[1]).resolve()
md=mistune.create_markdown(renderer='ast',plugins=['table'])
def nodes(ast):
    for n in ast:
        yield n
        yield from nodes(n.get('children',[]))
rows=[]
extra=[]
for p in sorted(wiki.rglob('*.md')):
    body=p.read_text()
    rel=str(p.relative_to(wiki))
    assert 'DE`R' not in body and not re.search(r'\$[A-Z][A-Z0-9_]{1,30}`[A-Z][A-Z0-9_]*"',body),rel
    scope=p.name.startswith('E21501-')
    for n in nodes(md(body)):
        if n['type']=='block_code':
            lang=n.get('attrs',{}).get('info','').split()
            text=n['raw']
            if lang and lang[0] in {'bash','sh','shell','zsh','console'}:
                kind='shell fence'
            elif (not lang or lang[0] in ('text','plaintext')) and re.search(r'(?m)^\s*(?:\$ )?(?:rocprofv3|rocprof|nsys|ncu|nvcc|ptxas|cuobjdump|python3|clang\+\+|g\+\+)\s',text):
                kind='untyped shell'
            else:continue
        elif n['type']=='codespan' and scope and (n['raw'].startswith(('--','-i ','-p ','-d ')) and n['raw']!='--'):
            text='rocprofv3 '+n['raw']
            kind='ATT section option fragment'
        else:continue
        q=subprocess.run(['bash','-n'],input=text+'\n',capture_output=True,text=True)
        assert q.returncode==0,(rel,kind,text,q.stderr)
        rows.append((rel,kind,hashlib.sha256(text.encode()).hexdigest(),text.splitlines()[0],q.returncode))
        if scope and kind=='shell fence':extra.append(text)
assert len(extra)==1 and '$DECODER_DIR' in extra[0]
# Inspect the argv produced by the shell for directories/programs that contain spaces.
mock='function rocprofv3() { printf "%s\\0" "$@"; }\n'+extra[0]
q=subprocess.run(['bash','-eu','-c',mock],env={'PATH':'/usr/bin:/bin','DECODER_DIR':'/rocm sdk/decoder libraries','APP':'/gpu bench/application'},capture_output=True,check=True)
assert q.stdout.split(b'\0')==[b'--att',b'--att-library-path',b'/rocm sdk/decoder libraries',b'--',b'/gpu bench/application',b'']
with (d/'opt09_a_shell_blocks.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(('article','scope','sha256','first_line','bash_n'));w.writerows(rows)
print(json.dumps({'md':len(list(wiki.rglob('*.md'))),'shell_fences':sum(x[1]=='shell fence' for x in rows),'untyped_shell':sum(x[1]=='untyped shell' for x in rows),'rocprofv3_inline_examples':sum(x[1]=='ATT section option fragment' for x in rows),'argv':q.stdout.decode().split('\0')[:-1]},ensure_ascii=False))
