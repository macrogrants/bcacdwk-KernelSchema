"""Print a topic's source spans with original headings/table axes; editor use only.

    python -B opt02_a_topic.py E20006 --fragment load-wait
"""
import argparse
import json
import re

from opt02_a_build import CAT, D, ANCHOR, read_sources, tsv_file

RULE = re.compile(r"^\s*\|?\s*:?-{3,}")
HEAD = re.compile(r"^(#{1,4})\s+(.+)$")


def context(lines, pos):
    # Table already in progress when a subject-specific row goes to a second topic.
    # A header plus table introducer can be well before the selected line.
    head_at = pos
    for i in range(pos, -1, -1):
        if not lines[i].lstrip().startswith("|"): break
        head_at=i
    table = []
    if head_at+1<len(lines) and lines[head_at].lstrip().startswith("|") and RULE.match(lines[head_at+1]):
        table=lines[head_at:head_at+2]
    scope = {}
    summary = ""
    code=False
    fence=None
    for line in lines[:pos+1]:
        f=re.match(r'^\s*(`{3,}|~{3,})',line)
        if f and (not code or f[1][0]==fence):
            code=not code
            fence=f[1][0] if code else None
        if code:continue
        h=HEAD.match(line)
        if h:
            level=len(h[1])
            scope={k:v for k,v in scope.items() if k<level}
            scope[level]=h[2]
        if line.startswith("<summary>"):summary=line.removeprefix("<summary>").removesuffix("</summary>")
        elif "</details>" in line:summary=""
    nearby=[]
    for line in reversed(lines[:head_at]):
        if line.lstrip().startswith(("#", "|", "</details>")):break
        if line.strip() and not ANCHOR.fullmatch(line.strip()):
            nearby.insert(0,line)
    return list(scope.values()),summary,table,nearby


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entry",choices=[e.id for e in CAT.values()])
    parser.add_argument("--fragment",help="planned receiving section, without #")
    args=parser.parse_args()
    sources=read_sources(None)
    entry=CAT[int(args.entry[1:])]
    cuts=tsv_file(D/"opt02_a_content.tsv.gz")
    matched=0
    for cut in cuts:
        if cut['new_path']!=entry.path:continue
        if args.fragment and args.fragment!=cut['new_fragment']:continue
        lines=sources[cut['old_path']]
        start,end=int(cut['first_line'])-1,int(cut['last_line'])
        headings,summary,header,intro=context(lines,start)
        print(json.dumps({"new_section":cut['new_fragment'],"editor_old_path":cut['old_path'],
                          "first_line":start+1,"last_line":end,"headings":headings,"detail_scope":summary,
                          "table_header":header,"preceding_notes":intro,"baseline_content":lines[start:end]},ensure_ascii=False))
        matched+=1
    if not matched:
        raise SystemExit("No matching content span. Consult opt02_a_mapping.tsv.gz for a merged navigation target.")
if __name__=="__main__":main()
