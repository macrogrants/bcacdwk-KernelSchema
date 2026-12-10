"""只将同一原板、同义字段、相同原单位和数值连接。不同条件的历史比较保留。"""
import re
from r10_a_common import *
def apply(cells):
    seen={};legacy={r[0]:r for r in cells}
    def family(k,col):
        if k in ('vram','hbm capacity','memory capacity'):return 'vram'
        if k in ('memory bandwidth','hbm bandwidth'):return 'hbm bandwidth'
        if k in ('tdp','tgp','power consumption'):return k
        if k in ('xcds','xcd count','cus','compute units','cu count'):return 'xcd' if 'xcd' in k else 'cu'
        if k in ('lds per cu','lds / cu','lds capacity/cu','lds/cu','lds size per cu'):return 'lds/cu'
        if k in ('bf16 ridge point','ridge point (bf16)'):return 'bf16 ridge'
        if k in ('warp size','wavefront size'):return 'wavefront' if k=='wavefront size' else 'warp'
        if k in ('compute capability','l2 cache','max registers per thread','stream processors','register file per sm','texture units','cuda cores','cuda cores per sm','gpu boost clock','sm count','gpcs','pcie'):return k
        return ''
    def num(k,v):
        # Exact leading number with original spelling. TDP maximum and typical, width and bank organization remain distinguishable.
        v=v.lower().replace(',','').replace('**','').replace('~','').replace('≈','').replace('–','-').strip()
        ml=re.match(r'^([0-9.]+)\s*(tb/s|gb/s|gb|kb|mb|w|mhz|ghz|threads)?\b',v)
        if not ml:return v
        suffix=v[ml.end():].strip()
        if suffix and not (suffix.startswith('(') or (k=='vram' and re.match(r'^hbm|^gddr',suffix))):return v
        return (float(ml[1]),ml[2] or '',tuple(re.findall(r'hbm3e|hbm3\b|hbm2e|gddr7|ecc|up to|max-q',v)))
    ordered=sorted(cells,key=lambda r:(0 if r[12].startswith('并入额定') or r[12]=='分歧／分母另列' else 1 if r[4]=='原列或本节明确的型号' and not any(x in r[8].lower() for x in ['comparison','key differences',' vs ']) else 2))
    for r in ordered:
        if r[12] not in ('可写','并入额定／条件见原表','分歧／分母另列','并入同字段同条件'):continue
        # Use rsplit because the original row key can itself contain slash.
        k,col=r[5].rsplit(' / ',1);fld=family(k.lower(),col)
        if not fld or not r[4].startswith('原列或本节明确') or r[3] in ('','B300 | B200'):continue
        key=(r[3],fld,num(fld,r[6]));main=seen.get(key)
        if main and r[12]=='可写' and r[13]==r[0]:r[12]='并入同板同字段';r[13]=main[13];r[10]+=' 同板同字段主行 '+main[0]+'；本表列仍可溯源。'
        elif not main:seen[key]=r
    for r in cells:
        if r[13]==r[0]:continue
        t=r[13];visited={r[0]}
        while t in legacy and legacy[t][13]!=t:
            assert t not in visited;visited.add(t);t=legacy[t][13]
        r[13]=t
    return cells
