"""Follow the visible labels from a directory inside the networkless export, without a root-level search."""
import csv, json, shlex, subprocess
from pathlib import Path
d=Path(__file__).resolve().parent
freeze=json.loads((d/'audit2b_freeze.json').read_text())
rows=list(csv.DictReader((d/'audit2a_routes.tsv').open(),delimiter='\t'))
fn='''
set -eu
walk() (
    cd "$1"
    href=$(awk -v needle="[$2](" 'index($0,needle) {v=substr($0,index($0,needle)+length(needle)); print substr(v,1,index(v,")")-1); exit}' README.md)
    test -n "$href"
    doc=${href%%#*}
    id=${href#*#}
    segment=$(awk -v id="id=\\"$id\\"" 'index($0,id) {f=1;next} /<a id=/ && f {exit} f {print}' "$doc")
    shift 2
    for fact in "$@"; do
        [[ $segment == *"$fact"* ]]
    done
    echo "$doc#$id"
)
'''
commands=[fn]
for r in rows:
    args=[r['given_directory'],r['selected_visible_link'],*json.loads(r['checked_text_or_values'])]
    commands.append('walk '+' '.join(shlex.quote(x) for x in args))
result=subprocess.check_output([freeze['offline_reader'],'\n'.join(commands)],text=True).splitlines()
assert len(result)==len(rows)
for href,r in zip(result,rows):
    assert (href.split('#')[-1]==r['first_article_fragment'].split('#')[-1])
print(f'Inside unshare -Urn/chroot, all {len(rows)} given directories -> selected visible link -> fragment contained the expected values. Only README.md and its first article were read per route.')
