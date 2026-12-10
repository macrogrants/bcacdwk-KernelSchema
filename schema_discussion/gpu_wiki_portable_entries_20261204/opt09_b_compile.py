import subprocess,tempfile,csv,concurrent.futures,re
from pathlib import Path
from opt09_b_trace_sources import H,W,D
C=H/'atrex-kernel-agent/reference-projects/cutlass'
base=W/'programming/cute-cpp'
src=['#include <cute/tensor.hpp>','#include <cute/atom/copy_traits_sm100.hpp>','#include <cute/atom/mma_traits_sm80.hpp>','#include <cutlass/transform/pitch_linear_thread_map.h>','#include <type_traits>','using namespace cute;']
for row in csv.DictReader((base/'E60009-type-selections.tsv').open(),delimiter='\t'):
    st='Copy_Traits<'+row['store_atom']+'>';ld='Copy_Traits<'+row['paired_load_atom']+'>'
    for a,b in [(st+'::SrcLayout',ld+'::DstLayout'),(st+'::DstLayout',ld+'::SrcLayout'),(st+'::RefLayout',ld+'::RefLayout'),(ld+'::RefLayout',ld+'::SrcLayout'),(st+'::SrcLayout',row['store_src_from_load_dst']),(st+'::DstLayout',row['store_dst_from_load_src'])]:src.append('static_assert(std::is_same_v<'+a+','+b+'>);')
for row in csv.DictReader((base/'E60020-type-selections.tsv').open(),delimiter='\t'):
    ty,m,v=list(row.values())[:3]
    if not ty.startswith('MMA_Traits<SM80_'):continue
    src.append('static_assert(std::is_same_v<'+ty+'::'+m+','+v+'>);')
for sh,th,ac,ci,si in [(128,32,4,1,16),(128,64,4,1,8),(256,32,4,2,16)]:
    src.append(f'using M{th}_{sh}=cutlass::transform::PitchLinearStripminedThreadMap<cutlass::layout::PitchLinearShape<{sh},16>,{th},{ac}>; static_assert(M{th}_{sh}::Iterations::kContiguous=={ci} && M{th}_{sh}::Iterations::kStrided=={si});')
src+=['#ifdef WRONG','using S=Copy_Traits<SM100_TMEM_STORE_16dp128b1x>;','static_assert(std::is_same_v<S::SrcLayout,S::RefLayout>, "STORE register source is not the shared reference");','#endif','int main(){}']
def task(it):
    label,code,wrong=it
    with tempfile.TemporaryDirectory() as td:
        t=Path(td);p=t/'probe.cu';p.write_text(code)
        cmd=['nvcc','-std=c++17','-arch=sm_90a','-I'+str(C/'include'),'-I'+str(C/'tools/util/include'),'-I'+str(C/'examples/common'),'-c',p.name,'-o','probe.o']
        if label.startswith('actual Hopper'):
            ident=label.split()[3];cmd+=['-I'+str(next((C/'examples').glob(ident+'_*')))]
        if wrong:cmd+=['-DWRONG']
        result=subprocess.run(cmd,cwd=t,capture_output=True,text=True)
        if (result.returncode==0)==wrong:raise AssertionError((label,result.stderr[:3200]))
        if wrong:assert 'static assertion failed' in result.stderr,result.stderr[-1500:]
        return [label,result.returncode,next((line.strip() for line in result.stderr.splitlines() if 'static assertion failed' in line),'OK')]
jobs=[('74 TMEM STORE/LOAD + 4 traits per pair and concrete bit layouts; all direct SM80 fields; 3 stripmined maps','\n'.join(src),False),('swap STORE SrcLayout with RefLayout; must fail','\n'.join(src),True)]
for ex in (67,68):
    f=next((C/'examples').glob(str(ex)+'*/*blockwise_scaling.cu'));s=f.read_text()
    # Compile the actual config and builder instantiation. Intercept the formal parameter list separately to assert its 4th and 7th actual types.
    begin=s.index('using CollectiveMainloopWith');end=s.index('>::CollectiveOp;',begin)+len('>::CollectiveOp;')
    a=s[:end];assert '#if defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)' in a
    typ=a[begin:].split(' = ')[0].split()[-1];b=a[begin:].replace(typ,'AuditPositions',1).replace('cutlass::gemm::collective::CollectiveBuilder<','Capture<',1)
    ptr=' *' if ex==68 else ''
    a+='\ntemplate<class, class, class, class LA, int, class, class LB, int, class, class, class, class, class> struct Capture {using CollectiveOp=cute::tuple<LA,LB>;};\n'+b+f'\nstatic_assert(sizeof({typ}) > 0);\nstatic_assert(std::is_same_v<AuditPositions,cute::tuple<cute::tuple<LayoutA{ptr},LayoutSFA{ptr}>,cute::tuple<LayoutB{ptr},LayoutSFB{ptr}>>>);\n#else\n#error SM90 config not compiled\n#endif\n'
    jobs.append((f'actual Hopper example {ex} CollectiveBuilder positions A/B and complete collective',a,False))
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    data=list(pool.map(task,jobs))
with (D/'opt09_b_compile.tsv').open('w') as out:
    wr=csv.writer(out,delimiter='\t',lineterminator='\n');wr.writerow(['probe','nvcc_exit','evidence']);wr.writerows(data)
print(data)
