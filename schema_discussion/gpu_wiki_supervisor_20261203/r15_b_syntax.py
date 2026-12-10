"""Scope and predicate identity for frozen C++ before documentation is emitted."""
import sys,re,functools
from pathlib import Path
sys.path.insert(0,'/tmp/r15b_parser')
from tree_sitter import Language,Parser,Point
import tree_sitter_cpp
from r03_b_source import Objects,POOL
parser=Parser(Language(tree_sitter_cpp.language()));obj={}
@functools.lru_cache(maxsize=12)
def cpp(repo,blob):
 if repo not in obj:obj[repo]=Objects(POOL/repo)
 b=obj[repo].read(blob).encode();return parser.parse(b),b.splitlines()
def tx(n): return re.sub(r'\s+',' ',n.text.decode(errors='replace')).strip()
@functools.lru_cache(maxsize=30000)
def enclosing(repo,blob,n):
 tr,lines=cpp(repo,blob);line=lines[n-1]; col=next((i for i,c in enumerate(line) if c>32),0)
 pos=Point(n-1,col);node=tr.root_node.descendant_for_point_range(pos,pos)
 cl=[];cond=[];fn='';seg='';vis=set()
 while node:
  t=node.type
  if t in ('class_specifier','struct_specifier'):
   nn=node.child_by_field_name('name')
   if nn:
    k=tx(nn)
    if len(k)<=125 and k not in vis:cl.append(k);vis.add(k)
  if t in ('preproc_if','preproc_ifdef','if_statement','else_clause','preproc_else','preproc_elif'):
   v=node.child_by_field_name('condition') or node.child_by_field_name('name')
   if v and len(x:=tx(v))<140 and not ('INCLUDED' in x or '_H_' in x or x.endswith('_HPP')):cond.append(('编译分支 ' if t.startswith('preproc') else '条件分支 ')+x)
   elif t in ('else_clause','preproc_else'):cond.append('前项的 else 分支')
  if t=='function_definition' and not fn:
   n1=node.child_by_field_name('declarator')
   while n1 is not None and n1.type in ('function_declarator','pointer_declarator','reference_declarator','parenthesized_declarator'):
    n1=n1.child_by_field_name('declarator') or (n1.named_children[0] if n1.named_children else None)
   if n1 is not None:
    k=tx(n1)
    if len(k)<100:fn=k
  node=node.parent
 return '::'.join(reversed(cl))+('::'+fn if fn else ''),'，'.join(reversed(cond))
