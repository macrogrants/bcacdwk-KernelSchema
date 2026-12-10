"""Publish element/layout/pipeline bindings in the stack actually used by each locked source."""
import sqlite3
from r16_a2_core import *
from r16_a2_native_bindings import FIELDS,connect
from r16_a2_db import DB
import r16_b2_type_answers as implementation
def run():
    src=connect(DB);snap={};cute=set()
    for repo,path,b,raw in src.execute('select repo,path,blob,raw from sources'):
        snap[repo,b]=raw.splitlines()
        if '3rd/cutlass/' in path or re.search(r'(?m)^\s*#\s*include\s*[<"](?:cute|cutlass)/|\b(?:cute|cutlass)::[A-Za-z_]',raw):cute.add((repo,b))
    proto_names=dict(implementation.fieldpages);proto_titles=dict(implementation.titles);allrows=defaultdict(list);heads={}
    for stack in ('cute-cpp','cuda-cpp'):
        def select():
            c=sqlite3.connect(':memory:');c.row_factory=sqlite3.Row;c.execute('ATTACH ? AS src',(str(FIELDS),));c.create_function('is_cute',2,lambda r,b:int((r,b) in cute));c.execute('CREATE TEMP VIEW fields AS SELECT * FROM src.fields WHERE is_cute(repo,blob)='+str(int(stack=='cute-cpp')));return c
        implementation.bdb=select;implementation.lines=lambda r,b:snap[r,b];implementation.settled=lambda:{};implementation.fixture_src=lambda:defaultdict(set)
        implementation.fieldpages={k:'client-'+v for k,v in proto_names.items()};implementation.titles={k:'算子库集成 · '+v for k,v in proto_titles.items()}
        implementation.pg0=lambda key:'programming/'+stack+'/'+implementation.fieldpages[key]+'.md'
        def capture(fn,head,values):
            file=fn.replace('r16_b2_','r16_a2_client_');heads[file]=head;allrows[file].extend(values)
        implementation.dump=capture
        def write(pg,title,lead,blocks):
            dest=W/pg
            with (D/'r16_b2_publish.lock').open('a') as lock:
                fcntl.flock(lock,fcntl.LOCK_EX)
                if dest.exists() and not dest.read_text().startswith('# '+title+'\n'):raise ValueError(dest)
                if not dest.exists():dest.write_text('# '+title+'\n')
            if stack=='cuda-cpp':blocks=blocks.replace('](layout-and-pipelines.md)','](target-selection.md)')
            wiki_section(pg,'client-typed-conditions','来源类型、条件和消费位置',lead+'\n\n'+blocks)
        implementation.outpage=write
        def nav(pg,sections):
            target=pg if stack=='cute-cpp' else 'programming/cuda-cpp/target-selection.md'
            for anc,text in sections:wiki_section(target,'client-'+anc,'从算子库的实际类型与消费追踪选择',text.split('\n\n',1)[-1])
        implementation.patch=nav;implementation.run()
    for file,ls in allrows.items():
        assert len({str(r[0]) for r in ls})==len(ls);save(file,heads[file],ls)
if __name__=='__main__':run()
