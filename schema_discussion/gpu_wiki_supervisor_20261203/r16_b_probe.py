from pathlib import Path
import subprocess,tempfile,csv
from r16_b_publish import D,rev
base=Path.home()/'atrex-kernel-agent/reference-projects/cutlass'
assert subprocess.check_output(['git','-C',str(base),'rev-parse','HEAD'],text=True).strip()==rev
with tempfile.TemporaryDirectory() as td:
    cmd=['nvcc','-std=c++17','--expt-relaxed-constexpr','-arch=sm_90a','-I'+str(base/'include'),'-c',str(D/'r16_b_visitor_probe.cu'),'-o',td+'/probe.o']
    rows=[]
    for m,expected in [('', ''),('RUNTIME_EDGE','is_static_v<EdgeTuple>'),('BAD_RANK','rank(EdgeTuple{}'),('SINGLE_NODE','sizeof...(Ops) > 1')]:
        r=subprocess.run(cmd+(['-D'+m] if m else []),capture_output=True,text=True)
        assert (r.returncode==0)==(not m) and (not expected or expected in r.stderr),r.stderr[:3500]
        rows.append([m or 'two-node',rev,'nvcc --expt-relaxed-constexpr -arch=sm_90a',r.returncode,expected or 'accepted'])
    with (D/'r16_b_visitor_probe.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['case','revision','compiler','exit','diagnostic']);w.writerows(rows)
