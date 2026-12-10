"""Only persist booleans and source coordinates from the authorized private case."""
import csv,sys,json,os,importlib.util
from pathlib import Path
os.environ['CUTE_DSL_ARCH']='sm_103a'
from cutlass import Float4E2M1FN as AB,Float8E8M0FNU as SF,BFloat16 as C
d=Path(__file__).resolve().parent
raw=d.parent.parent/'kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm'
s0=json.loads((raw/'problem/shape_cases.json').read_text())['0']['input_kwargs']
src=next((Path.home()/'gpu_wiki_collect_20261203/h3/nvidia/cutlass/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb').rglob('sm103_dense_blockscaled_gemm_persistent.py'))
spec=importlib.util.spec_from_file_location('r8_gate_only',src);module=importlib.util.module_from_spec(spec);sys.modules[spec.name]=module;spec.loader.exec_module(module)
M,N,K=(s0[v] for v in ('m','n','k'))
data=[('geometry',key,val,'problem/shape_cases.json /0/input_kwargs') for key,val in [('M>=1',M>=1),('M%128==0',M%128==0),('N%128==0',N%128==0),('K%32==0',K%32==0),('K%96==0',K%96==0),('K%256==0',K%256==0)]]
for tile,cl in [((128,128),(1,1)),((256,128),(2,1))]:
 v=module.Sm103BlockScaledPersistentDenseGemmKernel.can_implement(AB,SF,32,C,tile,cl,M,N,K,1,'k','k','n',False)
 data.append(('DSL4.4.0 pure host predicate',f'tile={tile},cluster={cl},VS32,AB K-major/C N-major,L1,regstore',v,'fixed release example lines 2472-2542'))
report=json.loads((raw/'performance/ncu/result.json').read_text())
data.append(('H1 capture','all recorded case0 kernels contain mxf4_gemm_kernel',all('mxf4_gemm_kernel' in str(row[0]) for row in report['shapes']['0']['kernels']),'performance/ncu/result.json /shapes/0/kernels'))
with (d/'r08_a_case0_gates.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['evidence','predicate','result','source']);w.writerows(data)
