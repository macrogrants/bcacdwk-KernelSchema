"""Locate official Blackwell opcode descriptions for the exact compiled forms."""
import hashlib
import re
import urllib.request
from pathlib import Path
from bs4 import BeautifulSoup
from r08_a_build import DISC,table
url="https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html"
b=urllib.request.build_opener(urllib.request.ProxyHandler({})).open(url,timeout=25).read()
section=BeautifulSoup(b,'html.parser').find(id='blackwell-instruction-set')
nms=dict(FADD2='打包 FP32 加',FMUL2='打包 FP32 乘',FFMA2='打包 FP32 融合乘加',STAS='显式同步的异步 distributed shared store',CREDUX='向 uniform register 归约 vector register',UBLKCP='bulk data copy',UTMALDG='global→shared tensor load',UTMASTG='shared→global tensor store',LDTM='TMEM 矩阵读至寄存器',STTM='寄存器写 TMEM 矩阵',UTCHMMA='uniform matrix multiply and accumulate',UTCOMMA='uniform matrix multiply and accumulate',UTCQMMA='uniform matrix multiply and accumulate',UTCSHIFT='TMEM 内移位',UTCBAR='UMMA 完成用 barrier',UTCATOMSWS='TMEM 原子管理',IMMA='整数矩阵乘加',HMMA='半精度矩阵乘加',LDSM='shared memory 矩阵读',STSM='shared memory 矩阵写',MOVM='矩阵寄存器移动',UTCCP='TMEM 拷贝',MEMBAR='存储屏障',UGETNEXTWORKID='获取下一工作 ID')
rows=[]
for i,t in enumerate(section.select('table'),1):
 caption=' '.join(t.caption.stripped_strings) if t.caption else ''
 for j,tr in enumerate(t.select('tr'),1):
    cells=[v.get_text(" ",strip=True) for v in tr.find_all(["td","th"],recursive=False)]
    if len(cells)==2 and cells[0] in nms:
        op=cells[0];rows.append([op,nms[op],i,caption,j,url+'#blackwell-instruction-set',hashlib.sha256(b).hexdigest(),len(b),'§4.4 names CC 10.0 and 12.0; use as mnemonic glossary; exact target/modifiers from matching local cubin, cycles only from distinct device records'])
table(DISC/'r08_a_sass_manual.tsv',['opcode','short_interpretation','table_index_within_section','printed_caption','tr_including_headers','url','document_sha256','document_bytes','scope'],rows)
print(' '.join(list(section.stripped_strings)[:16]))
