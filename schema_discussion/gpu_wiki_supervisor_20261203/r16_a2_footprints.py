"""Reconstruct complete typed producer calls and their immediate consumers in locked Python functions."""
import ast,sqlite3
from r16_a2_db import DB
from r16_a2_core import *
class Visitor(ast.NodeVisitor):
    def __init__(self):self.calls=defaultdict(list);self.parents={};self.scopes={};self.stack=[];self.level=[]
    def visit(self,node):
        if self.stack:self.parents[node]=self.stack[-1]
        self.stack.append(node)
        entered=isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef))
        if entered:self.level.append(node)
        self.scopes[node]=tuple(self.level)
        if isinstance(node,ast.Call):self.calls[node.lineno].append(node)
        super().visit(node)
        if entered:self.level.pop()
        self.stack.pop()
    def until(self,n,cond):
        while n is not None:
            if cond(n):return n
            n=self.parents.get(n)
    def guards(self,n):
        child=n;guards=[]
        while child in self.parents:
            parent=self.parents[child]
            if isinstance(parent,ast.If):
                sign='else' if child in parent.orelse else 'if'
                guards.append(sign+' '+ast.unparse(parent.test))
            if isinstance(parent,(ast.FunctionDef,ast.AsyncFunctionDef)):break
            child=parent
        return ' ; '.join(reversed(guards))
def clean(n):return ast.unparse(n).strip()
def simple(n):
    if isinstance(n,(ast.Name,ast.Constant)):return True
    if isinstance(n,ast.Attribute):return simple(n.value)
    if isinstance(n,(ast.Tuple,ast.List)):return all(simple(x) for x in n.elts)
    if isinstance(n,ast.Subscript):return simple(n.value) and simple(n.slice)
    return False
def target_name(node):
    if isinstance(node,ast.Name):return node.id
    if isinstance(node,ast.Attribute) and isinstance(node.value,ast.Name) and node.value.id=='self':return 'self.'+node.attr
    return ''
def run():
    con=sqlite3.connect(DB);con.row_factory=sqlite3.Row;con.executescript('DROP TABLE IF EXISTS pycalls;CREATE TABLE pycalls(i INTEGER PRIMARY KEY,repo,path,blob,lo INTEGER,hi INTEGER,callee,expression,signature,scope,start INTEGER,end INTEGER,scope_sha,guards,statement,assigned,consumers,inputs_simple INTEGER, fq TEXT)')
    count=0
    for z in con.execute("select * from sources where lang='py'"):
        src=z['raw'];ls=src.splitlines();tree=ast.parse(src);v=Visitor();v.visit(tree);qualified={}
        for n in tree.body:
            if isinstance(n,ast.Import):
                for e in n.names:
                    if e.name=='cutlass' or e.name.startswith('cutlass.'):
                        local=e.asname or e.name;qualified[local]=e.name
            elif isinstance(n,ast.ImportFrom) and n.module and (n.module=='cutlass' or n.module.startswith('cutlass.')):
                for e in n.names:
                    if e.name!='*':qualified[e.asname or e.name]=n.module+'.'+e.name
        cache={};pending=[]
        for rec in con.execute("select * from h where repo=? and path=? and kind='CuTe DSL operation'",(z['repo'],z['path'])):
            line=rec['lo'];name=rec['phrase'].partition('；')[0];cs=[a for a in v.calls[line] if clean(a.func)==name]
            if len(cs)!=1:continue
            routes=[q for q in qualified if name.startswith(q+'.') or name==q];bound=max(routes,key=len) if routes else ''
            if not bound:continue
            resolved=qualified[bound]+name[len(bound):]
            node=cs[0];fs=v.scopes[node];fn=next((q for q in reversed(fs)if isinstance(q,(ast.FunctionDef,ast.AsyncFunctionDef))),None)
            if fn is None:continue
            stmt=v.until(node,lambda n:isinstance(n,ast.stmt));a=''
            if isinstance(stmt,ast.Assign) and len(stmt.targets)==1 and stmt.value is node:a=target_name(stmt.targets[0])
            if isinstance(stmt,ast.AnnAssign) and stmt.value is node:a=target_name(stmt.target)
            if fn not in cache:
                scope_src='\n'.join(ls[fn.lineno-1:fn.end_lineno]);uses=defaultdict(list)
                for sub in ast.walk(fn):
                    nm=target_name(sub);context=getattr(sub,'ctx',None)
                    if nm and isinstance(context,(ast.Load,ast.Store)):uses[nm].append((sub.lineno,isinstance(context,ast.Store),sub))
                cache[fn]=(digest(scope_src),uses)
            ssha,uses=cache[fn];dest=[]
            if a:
                later=sorted(uses.get(a,[]),key=lambda e:(e[0],e[1]))
                for n,ismut,sub in later:
                    if n<=node.end_lineno:continue
                    if ismut:break
                    st=v.until(sub,lambda t:isinstance(t,ast.stmt))
                    if st and not isinstance(st,(ast.FunctionDef,ast.ClassDef)):
                        frag=clean(st.test) if isinstance(st,(ast.If,ast.While)) else clean(st.iter) if isinstance(st,ast.For) else clean(st)
                        dest.append((n,frag))
            elif node is not stmt:
                par=v.parents.get(node)
                if isinstance(par,ast.Call):dest=[(par.lineno,clean(par))]
                elif isinstance(par,(ast.BinOp,ast.Compare,ast.Subscript,ast.Return,ast.For,ast.If,ast.Attribute,ast.Tuple)):dest=[(par.lineno,clean(par.test if isinstance(par,ast.If) else par.iter if isinstance(par,ast.For) else par))]
            expr=clean(node);sig=clean(node.func)+'('+', '.join([clean(arg) for arg in node.args]+[kw.arg+'='+clean(kw.value) for kw in node.keywords if kw.arg])+')'
            pending.append((rec['i'],z['repo'],z['path'],z['blob'],node.lineno,node.end_lineno,name,expr,sig,'.'.join(n.name for n in fs),fn.lineno,fn.end_lineno,ssha,v.guards(node),('assign '+a if a else type(stmt).__name__),a,json.dumps(dest,ensure_ascii=False),int(all(simple(a1) for a1 in node.args) and all(simple(kw.value) for kw in node.keywords)),resolved))
        con.executemany('insert into pycalls values('+','.join('?'*19)+')',pending);count+=len(pending)
    con.execute('CREATE INDEX pyop ON pycalls(callee)');con.commit();print('Precisely matched complete call expressions',count)
if __name__=='__main__':run()
