from r16_b2_core import *
def main():
    target='programming/cute-dsl/copy-and-completion.md';anchor='client-pdl-window-details';old0=(W/target).read_text().split('<a id="'+anchor+'"></a>')[1].split('<!-- end '+anchor+' -->')[0];header=next((x for x in old0.splitlines() if x.startswith('#')), '### PDL 设备动作前后访问哪些缓冲区');raw=(D/'r16_a2_pdl_supplement.md').read_text()
    def ptr(l):
        hits=re.findall(r'\((https://[^ )]+)\)',l);return hits[-1] if hits else ''
    by=defaultdict(list)
    for l in old0.splitlines():
        if ptr(l):by[ptr(l)].extend(re.findall(r'<a id="(pdl-window-[^"]+)"></a>',l))
    seen=set(re.findall(r'<a id="(pdl-window-[^"]+)"></a>',raw));out=[]
    for l in raw.splitlines():
        if '<a id="pdl-window-' in l:
            names=[x for x in by[ptr(l)] if x not in seen];seen.update(names)
            if names:l=l.replace('<a id="pdl-window-',''.join('<a id="'+x+'"></a>' for x in names)+'<a id="pdl-window-',1)
        out.append(l)
    body=header+'\n\n'+'\n'.join(out);assert len(re.findall('id="pdl-window-',body))==len(set(re.findall(r'id="(pdl-window-[^"]+)',body)))
    patch(target,[(anchor,body)]);print(len(seen))
if __name__=='__main__':main()
