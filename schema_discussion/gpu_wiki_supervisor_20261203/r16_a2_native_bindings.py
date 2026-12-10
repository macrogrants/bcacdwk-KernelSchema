"""Recover original type/constant declarations and actual consumers in non-library-parent code."""
from r16_a2_db import DB
from r16_a2_core import *
import sqlite3
import r16_b2_bindings as binding
def connect(path):
    c=sqlite3.connect(path);c.row_factory=sqlite3.Row;return c
FIELDS=DB.with_name(DB.stem+'-bindings.sqlite')
def run():
    binding.sql=lambda:connect(DB);binding.bdb=lambda:connect(FIELDS);binding.settled=lambda:{}
    ro=connect(DB);snap={(r,b):s.splitlines() for r,b,s in ro.execute('select repo,blob,raw from sources')}
    binding.lines=lambda r,b:snap[r,b];binding.run()
if __name__=='__main__':run()
