"""Run only the fixed CPU-side CUTLASS generator entry points; no library or device build is emitted."""
import bisect,collections,csv,gzip,hashlib,inspect,json,os,sys,types
from pathlib import Path
root=Path(os.environ['R16_GENERATOR_ROOT']);dest=Path(os.environ['R16_GENERATOR_OUTPUT']);ccarg=os.environ['R16_GENERATOR_ARCH'];toolkit=os.environ['R16_GENERATOR_TOOLKIT'];probe=os.environ.get('R16_GENERATOR_SINGLE','')
sys.path.insert(0,str(root/'python'));sys.path.insert(0,str(root/'python/cutlass_library'))
import cutlass_library.generator as G
from cutlass_library.manifest import Manifest
def val(x):
    if x is None:return None
    if hasattr(x,'name'):return x.name
    if isinstance(x,(int,float,str,bool)):return x
    if isinstance(x,(tuple,list)):return [val(v) for v in x]
    return type(x).__name__
def field(x,k):
    return val(getattr(x,k,None)) if x is not None else None
counter=collections.Counter();first={};last={};forms=collections.defaultdict(set);fnlines=collections.defaultdict(set);versions=[];rolling=collections.defaultdict(hashlib.sha256);probe_cases=[];mod=G.__file__
objfile=gzip.open(dest.with_name(dest.name.replace('.json.gz','-objects.tsv.gz')),'wt');ow=csv.writer(objfile,delimiter='\t',lineterminator='\n')
ow.writerow('origin outer accepted operation_id operation_kind gemm_kind arch ordered_tensors accumulator instruction_shape cta_tile cluster stages kernel_schedule epilogue_schedule'.split())
class Audit(Manifest):
    def append(self,op):
        frame=sys._getframe(1);origin=outer=''
        while frame:
            n=frame.f_code.co_name
            if n.startswith('Generate') and not origin:origin=n
            if n.startswith('Generate'):outer=n
            frame=frame.f_back
        origin=origin or outer or 'direct'
        prev=self.operation_count
        super().append(op)
        accepted=self.operation_count>prev
        d=getattr(op,'tile_description',None);mi=getattr(d,'math_instruction',None);ops=[]
        for k in ('A','B','C','D','E','ScaleFactorA','ScaleFactorB','ScaleFactorD'):
            v=getattr(op,k,None)
            if v is not None:ops.append((k,field(v,'element'),field(v,'layout'),field(v,'alignment')))
        key=(origin,accepted);name=op.procedural_name();row=(name,field(op,'operation_kind'),field(op,'gemm_kind'),field(op,'arch'),ops,field(mi,'element_accumulator'),field(mi,'instruction_shape'),field(d,'threadblock_shape'),field(d,'cluster_shape'),field(d,'stages'),field(op,'kernel_schedule'),field(op,'epilogue_schedule'))
        ow.writerow((origin,outer,int(accepted),row[0],*[json.dumps(v,separators=(',',':')) for v in row[1:]]))
        if key not in first:first[key]=row
        last[key]=row;counter[key]+=1
        rolling[key].update((name+'\n').encode())
        forms[key].add(json.dumps((row[1],row[2],row[3],row[5],row[10],row[11]),separators=(',',':')))
        if probe:probe_cases.append(row)
def trace(frame,event,arg):
    if event=='call':return trace if frame.f_code.co_filename==mod else None
    if event=='line':fnlines[frame.f_code.co_name].add(frame.f_lineno)
    return trace
if hasattr(G,'define_parser'):
    args=G.define_parser().parse_args(['--architectures',ccarg,'--cuda-version',toolkit])
else:
    args=None
manifest=Audit(args)
if args is None:
    # Legacy public constructor supplies a no-args mode; preserve all original attributes except the CLI's selected target list.
    manifest.compute_capabilities=[int(x.rstrip('af')) for x in ccarg.split(';')]
original_version=G.CudaToolkitVersionSatisfies
def version(v,major,minor,patch=0):
    yes=original_version(v,major,minor,patch);versions.append((sys._getframe(1).f_code.co_name,str(v),major,minor,patch,bool(yes)));return yes
G.CudaToolkitVersionSatisfies=version
sys.settrace(trace)
if probe:
    getattr(G,probe)(manifest,toolkit)
else:
    drivers=[(int(n[10:]),n) for n in dir(G) if n.startswith('GenerateSM') and n[10:].isdigit()]
    for _,n in sorted(drivers):getattr(G,n)(manifest,toolkit)
sys.settrace(None)
objfile.close()
obj={'worker':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'args':[ccarg,toolkit,probe],'cases':[[*k,n,first[k],last[k],sorted(forms[k]),rolling[k].hexdigest()] for k,n in counter.items()],'trace':{n:sorted(ls) for n,ls in fnlines.items()},'version':list(sorted(set(versions))),'probe_cases':probe_cases,'admitted':manifest.operation_count,'module':Path(G.__file__).name}
with gzip.open(dest,'wt') as f:json.dump(obj,f,separators=(',',':'))
print(toolkit,ccarg,'actual',sum(counter.values()),'admitted',manifest.operation_count,'source functions',len(fnlines))
