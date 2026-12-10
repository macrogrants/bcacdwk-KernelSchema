from r16_a2_core import *
from r16_a2_db import DB
import r16_b2_ptx as tech
import sqlite3
def run():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;snap={(r,b):s.splitlines() for r,b,s in c.execute('select repo,blob,raw from sources')};tech.sql=lambda:c;tech.lines=lambda r,b:snap[r,b];tech.settled=lambda:{}
    dest='programming/ptx/decoding-memory-and-matrix-forms.md'
    tech.outpage=lambda _,title,lead,blocks:wiki_section(dest,'client-instruction-spellings','算子内联 PTX 的指针、类型和完成协议如何从原指令判读？',lead+'\n\n'+blocks.replace('<a id="form-','<a id="client-form-').replace('[操作数和编译目标](decoding-memory-and-matrix-forms.md) · ',''))
    tech.patch=lambda pg,z:None
    def output(name,header,entries):
        rec=[]
        for e in entries:
            row=list(e)
            if row[2].startswith(tech.pg+'#'):row[2]=dest+'#client-'+row[2].split('#')[-1]
            rec.append(row)
        save('r16_a2_ptx_members.tsv.gz',header,rec)
    tech.dump=output;tech.run()
if __name__=='__main__':run()
