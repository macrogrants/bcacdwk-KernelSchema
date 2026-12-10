"""Read four single-comparator axes at native resolution. The two double-bar views repeat the same data."""
from pathlib import Path
import csv, subprocess, io, itertools
import numpy as np
from PIL import Image
D=Path(__file__).resolve().parent
W=D.parent.parent/'gpu_wiki/programming/cute-dsl'
with open(D/'gap01_a_mounts.tsv') as f:
    mount=next(x for x in csv.DictReader(f,delimiter='\t') if x['mount']=='reference-projects/quack')
repo=Path(mount['read_from']).expanduser()
pin=mount['pin']
data={}
proof=[]
def groups(indices):
    return [list(g) for _,g in itertools.groupby(indices, key=lambda x,c=itertools.count():x-next(c))]
for backward,bas in itertools.product([False,True],['pytorch','torchcompile']):
    name='quack_vs_'+bas+('_backward' if backward else '')+'_speedup.png'
    path='benchmarks/visual_outputs/'+name
    oid=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+path]).decode().strip()
    img=np.asarray(Image.open(io.BytesIO(subprocess.check_output(['git','-C',str(repo),'cat-file','blob',oid]))).convert('RGB')).astype('int16')
    r,g,b=img.transpose(2,0,1)
    mask=(b-r>90)&(b-g>90) if bas=='pytorch' else ((g-r>45)&(g-b>45))
    cols=np.flatnonzero(mask.sum(axis=0)>14)
    runs=groups(cols)
    red=(r-g>30)&(r-b>30)&(r>210)
    line=np.flatnonzero(red.sum(axis=1)>img.shape[1]*.10)
    intercepts=[];tops=[]
    for run in runs:
        x=run[len(run)//2]; ys=np.flatnonzero(mask[:,x]);intercepts.append(ys[-1]);tops.append(ys[0])
    zero=round(np.median(intercepts))+1;one=float(np.median(line))
    # Native y ticks, independently of the red 1x reference stripe and coloured bars.
    calibrations={(False,'pytorch'):(187,14,1161,2),(True,'pytorch'):(297,25,1119,5),(False,'torchcompile'):(201,1.2,1136,.2),(True,'torchcompile'):(215,9,1078,2)}
    hi,vhi,lo,vlo=calibrations[backward,bas]
    per_unit=(lo-hi)/(vhi-vlo)
    zero=hi+1.5+vhi*per_unit
    assert abs((zero-one)/per_unit-1)<.035
    dims=[4096,8192,16384,32768,65536] if backward else [8192,16384,32768,65536,131072]
    shapes=[(bs,seq) for bs in (1,4,8,16,32) for seq in dims if bs*seq*4096<=2**31]
    print(name,len(runs),len(shapes),zero,one)
    assert len(shapes)==len(runs) and max(intercepts)-min(intercepts)<=1
    for (bs,seq),y,run in zip(shapes,tops,runs):
        speed=(zero-y)/per_unit
        data.setdefault((backward,bs,seq),{})[bas]=speed
        proof.append((path,oid,bas,backward,bs,seq,run[len(run)//2],zero,one,y,speed))
with (D/'gap06_a_graph_readings.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['source','blob','comparator','backward_by_difference','B','sequence','bar_x','y_0','y_1','bar_top','ratio_before_rounding']);w.writerows(proof)
with (W/'E70010-rmsnorm-speedup.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['window','B','sequence','hidden','dtype','PyTorch_time_over_QuACK_approx','TorchCompile_time_over_QuACK_approx'])
    for (b,bs,seq),r in sorted(data.items()):
        w.writerow(['backward_by_difference' if b else 'forward',bs,seq,4096,'BF16',f"{r['pytorch']:.1f}",f"{r['torchcompile']:.1f}"])
