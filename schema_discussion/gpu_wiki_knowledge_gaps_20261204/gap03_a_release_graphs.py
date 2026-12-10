"""Transcribe named axes in fixed CUTLASS graphics; every result is approximate."""
from pathlib import Path
import subprocess,struct,csv
d=Path(__file__).parent
c=Path.home()/'gpu_wiki_gap_collect_20261204'
rows=[]
def raster(name):
    path=c/name
    with path.open('rb') as f:
        w,h=struct.unpack('>2I',f.read(24)[16:])
    raw=subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(path),'-pix_fmt','rgb24','-f','rawvideo','pipe:1'])
    assert len(raw)==w*h*3
    def locate(x,bottom,top):
        misses=0; first=None
        for y in range(bottom-1,top-1,-1):
            pixels=[raw[3*(y*w+i):3*(y*w+i)+3] for i in range(round(x)-3,round(x)+4)]
            if sum(g-r>=8 and g-b>=10 for r,g,b in pixels)>=2:
                first=y;misses=0
            else:
                misses+=1
                if misses>2:break
        return first
    return locate
def emit(fig,device,work,layout,k,den,unit,value,note=''):
    rows.append([fig,device,work,layout,k,den,unit,value,note or ('图读约数' if value!='' else '无可辨柱/相对基线增量未分辨；空不等于确定0')])
loc=raster('gap01_a_cutlass31_preview.png')
layout=['NN','NT','TT','TN']*4+['NT','TT','TN','NN','TN']; op=sum(([x]*4 for x in ['F16←F16 β1','F16←F16 β0','F32←F16 β0','F32←BF16 β0','F32←TF32']),[])+['S32←U8/S8']
for i,(l,o) in enumerate(zip(layout,op)):
    for off,k in [(0,8192),(18,512)]:
        y=loc(117.8+63.80*i+off,695,19); v='' if y is None else f'{1+(695-y)/676:.2f}'
        emit('CUTLASS 3.1 + CUDA 12.1','H100 SXM5 700 W, M5632 N3072',o,l,k,'CUTLASS 3.0 + CUDA 12.0 same case','×',v,'柱顶到图的2.0显示上缘' if v=='2.00' else '')
loc=raster('gap01_a_cutlass-3.5.1-gemm-peak-performance_preview.png')
layout=['NN','NT','TT','TN']*3+['NT','TT','TN','NN','TN']; op=sum(([x]*4 for x in ['F16←F16','F32←F16','F32←BF16','F32←TF32']),[])+['S32←U8/S8']
for i,(l,o) in enumerate(zip(layout,op)):
    for off,k in [(0,8192),(19,512)]:
        y=loc(108.1+67.85*i+off,497,13);v='' if y is None else round((497-y)*80/484)
        emit('CUTLASS 3.5.1 + CUDA 12.5u1','H100 SXM5 700 W, M5632 N3072',o,l,k,'CUTLASS 3.1 + CUDA 12.1 same case','%增幅',v,'柱到80%图上缘，仅报图示' if v==80 else '')
loc=raster('gap01_a_cutlass-3.5.1-gemm-peak-performance-fp8_preview.png')
for i,pair in enumerate(['E5M2/E5M2','E4M3/E4M3','E4M3/E5M2','E5M2/E4M3']*2):
    y=loc(161+143.25*i,560,90); assert y is not None
    emit('CUTLASS 3.5.1 + CUDA 12.5u1 FP8','H100 SXM5 700 W, M5632 N3072',('F32 Fast' if i<4 else 'F32')+'←'+pair,'TN',8192,'CUTLASS 3.2 + CUDA 12.2 same case','%增幅',round((560-y)*30/469))
loc=raster('gap02_a/conv-small.png')
for i in range(20):
    for off,axis in [(0,'fprop'),(15,'dgrad'),(30,'wgrad')]:
        y=loc(92.5+68.45*i+off,820,117);assert y is not None,(i,axis)
        emit('CUTLASS 2.9 + CUDA 11.6','A100 容量/板型未给','ResNet50 F16←F16×F16+F32',axis,'Geomean' if i==19 else 'layer '+str(i+2),'matching cuDNN direction','%',({0:'89–90',15:'93–94',30:'104'}[off] if i==19 else round((820-y)*100/390)), '几何均值组框线较粗；取可辨约区间' if i==19 else '')
for op,v in zip(['NVFP4','MXFP4','MXFP8','S8','F8','F16','BF16','TF32'],[89,92,98,93,91,97,94,96]):
    emit('CUTLASS 3.8 + CUDA 12.8','Blackwell SM100，SKU/具体功率未知','16384×17920×16384',op,'16384','theoretical peak @ power','%',v,'据固定SVG柱顶；随机整数[-4,4]')
with (d/'gap03_a_release_graphs.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['figure_and_cuda','device_workload','output_and_input_or_shape','layout_or_direction_or_dtype','K_or_layer','normalizer','unit','approx_read','limits']);w.writerows(rows)
assert len(rows)==152
