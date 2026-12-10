"""Condense registered test configurations as paired, layer-labelled variant matrices."""
import html,re
from collections import defaultdict
def compact_type(s):
    from r17_b_compact import text
    s=text(s).strip('`')
    pairs={'ThreadblockShape=':'CTA ','WarpShape=':'warp ','InstructionShape=':'MMA ','Gemm ThreadblockShape=':'CTA ','OperatorClass=':'','ArchTag=':'','ThreadblockSwizzle=':'swizzle ','EpilogueOutputOp=':'epilogue ','ElementAccumulator=':'acc ','ElementA=':'A ','ElementB=':'B ','ElementC=':'C ','ElementD=':'D ','LayoutA=':'A layout ','LayoutB=':'B layout ','LayoutC=':'C layout ','LayoutD=':'D layout ','Stages=':'stages ','RowMajor':'R','ColumnMajor':'C','::value':'::value','EpilogueTileAuto':'auto tile','本epilogue':'epilogue','GemmIdentityThreadblockSwizzle<>':'identity','ThreadblockSwizzle':'swizzle','到达该处':'','使用本方法实参或成员':''}
    for a,b in sorted(pairs.items(),key=lambda t:-len(t[0])):s=s.replace(a,b)
    s=re.sub(r'(?<=<)_(\d+)|(?<=,)_(\d+)',lambda m:m[1] or m[2],s)
    s=re.sub(r'(?:^|；)([A-Za-z]+) ([^；]+)；\1 layout ([RC])(?=；|$)',lambda m:'；'+m[1]+' '+m[2]+'/'+m[3],s)
    return re.sub(r'>\s+>',r'>>',s).strip('； ')
def geometry(s):
    # Preserve independent CTA/warp/instruction tuples (a Cartesian product is not assumed).
    groups=defaultdict(list)
    for v in s.split('；'):
        m=re.fullmatch(r'(?:Gemm )?CTA ([^,]+),warp ([^,]+),MMA (.+)',v)
        if not m:return s
        groups[m[1],m[3]].append(m[2])
    return '；'.join('CTA '+a+' / warp '+', '.join(dict.fromkeys(w))+' / MMA '+i for (a,i),w in groups.items())
def make(r):
    from r17_b_compact import source_file
    v=r.cs;f=r.family
    if f=='cfg':
        # Original section heading is the architecture + OpClass selecting the branch.
        return ('row','fixtures',r.head+' · '+compact_type(v[0])+'；'+compact_type(v[1]),compact_type(v[2]),compact_type(v[3])+'；'+compact_type(v[4]))
    if f=='test':return ('row','fixtures',compact_type(v[0]) or source_file(r),compact_type(v[1])+'；'+geometry(compact_type(v[2])),compact_type(v[3]))
    if f=='case':return ('row','fixtures',r.head+' · '+compact_type(v[0])+' · '+compact_type(v[1]),compact_type(v[2]),compact_type(v[3])+'；'+('；'.join(html.unescape(x) for x in re.findall(r'<code>(.*?)</code>',r.cells[4]))))
    if f=='ref':return ('row','fixtures',compact_type(v[0]),compact_type(v[1]),compact_type(v[2]))
    if f=='old-expr':
        return ('row','historic',r.detail or r.bold or source_file(r),v[0],v[1] if re.search(r'\d',v[1]) else '')
    if f=='command':
        from r17_b_compact import shorten
        return ('row','capture',r.detail or r.bold or r.head,shorten(v[0]),'；'.join(shorten(x) for x in v[1:-1]))
    if f=='origin-cell':
        return ('row','history',r.bold or r.detail or r.head,v[0],v[1])
    if f=='metric-source':
        return ('row','metrics',r.head or r.detail,v[0],'；'.join(v[1:-1]))
