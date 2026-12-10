"""Resolve imported utilities and inherited reduction hooks against actual use sites in each frozen tree."""
from r16_a2_core import *
from r16_a2_footprints import Visitor
from r03_b_source import Objects
import ast
def run():
    selected=list(rows('r16_a2_entity_229_dispositions.tsv.gz'));gs=defaultdict(list)
    for r in selected:
        if r['limitation']:gs[r['repo'],r['revision']].append(r)
    proof=[];counts=Counter()
    for (rp,rv),rs in gs.items():
        root=LIVE if rp=='.' else POOL/rp;reader=Objects(root);search=defaultdict(list)
        for r in rs:search[Path(r['path']).stem].append(r)
        files=subprocess.check_output(['git','-C',root,'ls-tree','-rz',rv]);allfile={p.decode():meta.decode().split()[-1] for rec in files.split(b'\0') if rec for meta,p in [rec.split(b'\t',1)] if p.endswith(b'.py')}
        for p,bl in allfile.items():
            if rp=='.' and not(p.startswith(('src/aka/execution/profiling/nvidia/','tests/'))):continue
            if rp!='.' and not p.startswith(('quack/','tests/','test/','benchmark','examples/','cuLA/','cula/')):continue
            raw=reader.read(bl);stems=[s for s in search if s in raw or (s in ('softmax','topk','cross_entropy') and p.endswith('reduction_base.py'))]
            if not stems:continue
            try:tr=ast.parse(raw,filename=p)
            except SyntaxError:continue
            vis=Visitor();vis.visit(tr);ls=raw.splitlines();calls=[z for z in ast.walk(tr) if isinstance(z,ast.Call)]
            imports=[z for z in ast.walk(tr) if isinstance(z,(ast.Import,ast.ImportFrom))]
            for stem in stems:
                for r in search[stem]:
                    qn=r['named_entity'];leaf=qn.split('.')[-1];cl=qn.split('.')[0];found=[]
                    for imp in imports:
                        if isinstance(imp,ast.ImportFrom):
                            m=(imp.module or '').split('.')[-1]
                            if m!=stem:continue
                            # 'utils' is ambiguous in other directories; require benchmarks.utils or the sibling benchmarks module.
                            if stem=='utils' and not ((imp.module or '').endswith('benchmarks.utils') or Path(p).parent==Path(r['path']).parent):continue
                            for ix in imp.names:
                                if ix.name==leaf:
                                    for z in calls:
                                        if isinstance(z.func,ast.Name) and z.func.id==(ix.asname or leaf):found.append((z,'具名导入后实际调用',imp.lineno))
                        elif isinstance(imp,ast.Import):
                            for ix in imp.names:
                                if ix.name.split('.')[-1]!=stem:continue
                                receiver=ix.asname or ix.name
                                for z in calls:
                                    if isinstance(z.func,ast.Attribute) and ast.unparse(z.func.value)==receiver and z.func.attr==leaf:found.append((z,'模块导入后实际调用',imp.lineno))
                    if qn.endswith('.__call__') and p==r['path']:
                        for z in calls:
                            if ast.unparse(z.func)=='cute.compile' and z.args:
                                param=z.args[0];instances={}
                                for asg in ast.walk(tr):
                                    if isinstance(asg,ast.Assign) and isinstance(asg.value,ast.Call) and ast.unparse(asg.value.func)==cl:
                                        for ta in asg.targets:
                                            if isinstance(ta,ast.Name):instances[ta.id]=asg
                                if isinstance(param,ast.Call) and ast.unparse(param.func)==cl or isinstance(param,ast.Name) and param.id in instances and vis.scopes[z]==vis.scopes[instances[param.id]]:
                                    found.append((z,'对应类实例作为 cute.compile 的 callable',z.lineno))
                    if p=='quack/reduction_base.py' and qn.startswith(('CrossEntropy','Softmax','TopK')) and leaf in ('_threads_per_row','_num_threads'):
                        orig=original(rp,rv,r['path'])[1]
                        if any(re.search(r'^class '+re.escape(cl)+r'\(ReductionBase\)',l) for l in orig):
                            found+= [(z,'ReductionBase 的 self 调用使用该子类覆写',z.lineno) for z in calls if ast.unparse(z.func)=='self.'+leaf]
                    for z,mode,i in found:
                        a=z.lineno;b=z.end_lineno
                        proof.append((rp,rv,r['path'],qn,r['first'],p,bl,i,a,b,digest('\n'.join(ls[a-1:b])),'.'.join(q.name for q in vis.scopes[z]) or '模块',mode,ref(rp,rv,p,i),ref(rp,rv,p,a,b)));counts[r['path'],qn]+=1
        reader.close()
    save('r16_a2_entity_cross_module_consumers.tsv.gz','repo revision entity_file entity entity_first consumer_file consumer_blob import_or_definition line last consumer_sha256 caller use import_or_definition_url call_url',proof)
    print(len(proof),'use sites',len(counts),'entities with extra callers')
if __name__=='__main__':run()
