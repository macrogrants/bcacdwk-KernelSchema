"""Factor only observed alternatives differing in exactly one value at all its occurrences."""
from collections import defaultdict
import re
token=re.compile(r'[A-Za-z_][\w.]*|(?<![\w.])(?:0x[\da-fA-F]+|\d+(?:\.\d+)?)')
def alternatives(cases):
    if len(cases)<2:return [(v,[v]) for v in cases]
    candidates=defaultdict(list)
    for s in cases:
        if len(s)<42 or len(s)>3500:continue
        grouped=defaultdict(list)
        for m in token.finditer(s):
            term=m[0]
            if term in {'const','sizeof','namespace','class','struct','typename','class','true','false','return','static','constexpr'}:continue
            grouped[term].append(m.span())
        for term,spans in grouped.items():
            if len(spans)>5:continue
            pieces=[];start=0
            for a,b in spans:pieces.append(s[start:a]);start=b
            pieces.append(s[start:])
            # A single named substitution is simultaneous at all positions.
            candidates[tuple(pieces)].append((term,s))
    viable=[]
    for key,vals in candidates.items():
        if len(vals)<2:continue
        terms=[t for t,s in vals];prefix=sum(map(len,key))
        saving=(len(vals)-1)*prefix-20-len(vals)*2
        if saving>35:viable.append((saving,key,vals))
    used=set();out=[]
    for _,key,vals in sorted(viable,key=lambda v:(-v[0],v[1])):
        valid=[(t,s) for t,s in vals if s not in used]
        if len(valid)<2:continue
        originals=[s for _,s in valid];used.update(originals)
        terms=[t for t,_ in valid]
        # Each value reconstructs a complete witnessed form. No new cross-product is introduced.
        pattern='〈x〉'.join(key)
        for t,s in valid:assert pattern.replace('〈x〉',t)==s
        out.append((pattern+'；x 取 '+ '、'.join(terms),originals))
    out.extend((v,[v]) for v in cases if v not in used)
    return sorted(out)
