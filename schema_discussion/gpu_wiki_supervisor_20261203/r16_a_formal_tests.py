"""Run the source-field and operator checks against the real Wiki without rewriting R15 records."""
import os,sys
from pathlib import Path
from r15_a_common import D,out
W=D.parents[1]/'gpu_wiki'
jobs={'readers':('r15_a_reader_trials','run'),'fields':('r15_a_semantics','run'),'all-pages':('r15_a_reader_audit','run'),'cross':('r15_a_cross_review','main')}
if __name__=='__main__':
    import importlib
    m,f=jobs[sys.argv[1]];test=importlib.import_module(m)
    test.out=lambda name,*args:out(name.replace('r15_a_','r16_a_'),*args)
    getattr(test,f)(W)
