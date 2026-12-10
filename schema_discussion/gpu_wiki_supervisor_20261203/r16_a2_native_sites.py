"""Use the shared statement/owner parser over A's independently frozen 79,399 source relations."""
import sqlite3
from r16_a2_db import DB
import r16_b2_sites as lib
def sql():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;return c
def main():
    with sql() as c:
        c.execute('drop view if exists corpus')
        c.execute('create view corpus as select i,repo,path,blob,lo,hi,revision,pos,tab,kind,phrase,scope,concept topic,original task,NULL status,primary_page,NULL proof from h')
    ro=sqlite3.connect('file:'+str(DB)+'?mode=ro&immutable=1',uri=True)
    # Keep source buffers independent of the writer's long DDL transaction.
    sources={ (r,b):s.splitlines() for r,b,s in ro.execute('select repo,blob,raw from sources') }
    lib.sql=sql;lib.lines=lambda r,b:sources[r,b];lib.source_index()
if __name__=='__main__':main()
