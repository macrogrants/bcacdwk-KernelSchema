"""Exercise fixed NMS decisions and index aggregation sequentially on the host, against torchvision CPU."""
import csv, ctypes, hashlib, json, subprocess, tempfile
from pathlib import Path
import torch
import torchvision
D=Path(__file__).resolve().parent
r=next(x for x in csv.DictReader((D/'gap01_a_mounts.tsv').open(),delimiter='\t') if x['mount']=='reference-projects/LeetCUDA')
source=subprocess.check_output(['git','-C',Path(r['read_from']).expanduser(),'show',r['pin']+':kernels/nms/nms.cu'])
assert hashlib.sha256(source).hexdigest()=='49ff5c3baf5367873e61165234796aeeac877198a482dd990101e93e2b64c5f1'
s=source.decode()
kernel=s[s.index('__global__ void nms_kernel'):s.index('#define STRINGFY')]
collect=s[s.index('  for (int i = 0; i < num_boxes; ++i) {',s.index('auto keep_accessor')):s.index('  return torch::tensor(keep_indices')]
prefix='#include <algorithm>\n#include <vector>\nusing std::min; using std::max;\n#define __global__\nstruct dim {int x;}; static dim threadIdx, blockIdx, blockDim;\n'
adapter='''extern "C" int serial(const float* b, const float* s, int num_boxes,int* result) {
    std::vector<int> flags(num_boxes,-1); blockDim.x=32;
    for(int i=0;i<num_boxes;++i){blockIdx.x=i/32;threadIdx.x=i%32; nms_kernel(b,s,flags.data(),num_boxes,0.5f);}
    const auto& keep_accessor=flags;
    std::vector<int> keep_indices;
'''+collect+'''    std::copy(keep_indices.begin(),keep_indices.end(),result);
    return int(keep_indices.size());
}
'''
cases=[('identical reversed',[[0,0,1,1],[0,0,1,1]],[.2,.9],[0],[1]),('identical identity',[[0,0,1,1],[0,0,1,1]],[.9,.2],[0],[0]),('distinct equal scores',[[0,0,1,1],[2,2,3,3]],[.5,.5],[0,1],[0,1])]
with tempfile.TemporaryDirectory(dir='/var/tmp') as tmp:
    p=Path(tmp);cpp=p/'nms.cpp';cpp.write_text(prefix+kernel+adapter)
    subprocess.run(['/opt/rh/gcc-toolset-13/root/usr/bin/g++','-std=c++17','-O2','-shared','-fPIC',cpp,'-o',p/'nms.so'],check=True)
    raw=ctypes.CDLL(str(p/'nms.so')).serial;raw.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.POINTER(ctypes.c_int)];raw.restype=ctypes.c_int
    out=[]
    for label,boxes,scores,expected_pos,expected_orig in cases:
        b=torch.tensor(boxes,dtype=torch.float32);s=torch.tensor(scores,dtype=torch.float32)
        order=torch.argsort(s,stable=True,descending=True);selected=b.index_select(0,order).contiguous()
        result=(ctypes.c_int * len(b))()
        n=raw(selected.data_ptr(),s.data_ptr(),len(b),result);pos=list(result[:n])
        oracle=torchvision.ops.nms(b,s,.5).tolist();mapped=order[pos].tolist()
        assert pos==expected_pos and oracle==mapped==expected_orig
        out.append({'case':label,'scores':scores,'stable_order':order.tolist(),'source_sorted_positions':pos,'mapped_to_original':mapped,'torchvision_nms_cpu':oracle})
print(json.dumps({'source_sha256':hashlib.sha256(source).hexdigest(),'torch':torch.__version__,'torchvision':torchvision.__version__,'scope':'fixed C++ kernel body run index-by-index, fixed output loop, CPU torchvision; no GPU scheduling or historical input reenacted','cases':out},indent=2))
