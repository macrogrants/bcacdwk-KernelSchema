from r16_b2_core import *
from r16_b_duplicates import tree
def gitref(repo,p):
    h=tree(repo).get(p)
    if not h:raise ValueError((repo,p))
    return h
