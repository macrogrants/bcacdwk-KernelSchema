"""Second CCCL header set is a local B300-target compile control, outside the H1 physical count."""
import hashlib, tempfile, shutil
from pathlib import Path
import subprocess
from r16_scope_max1_select import CCCL, locks, dump
from r16_scope_max1_probe import MASK, RETAG, extract

def main():
    srcs=[]
    outs=[]
    with tempfile.TemporaryDirectory() as t:
        base=Path(t);fixed=base/'fixed';fixed.mkdir()
        extract(fixed,CCCL,['libcudacxx/include','thrust/thrust','cub/cub'])
        installation=Path(shutil.which('nvcc')).resolve().parents[1]/'include/cccl'
        configs=[('H1 '+locks[CCCL],3003002,[fixed/'libcudacxx/include',fixed/'thrust',fixed/'cub']),
                 ('本机 CUDA 13.1 工具链，编译对照',3001004,[installation])]
        for identity,v,includes in configs:
            for p in ['cuda/std/__cccl/version.h','cuda/__warp/lane_mask.h','thrust/iterator/detail/retag.h','thrust/device_vector.h']:
                file=next(root/p for root in includes if (root/p).is_file())
                srcs.append((identity,v,p,hashlib.sha256(file.read_bytes()).hexdigest()))
            for k,source,defs,text_to_find in [('mask',MASK,[],['activemask.b32','lanemask_lt']),
                                                ('implicit-unsigned',MASK,['-DBAD'],['no suitable constructor']),
                                                ('related-tag',RETAG,[],[]),
                                                ('unrelated-tag',RETAG,['-DBAD'],['retag'])]:
                cpp='#include <cuda/version>\nstatic_assert(CCCL_VERSION == '+str(v)+');\n'+source
                file=base/f'control_{v}_{k}.cu';file.write_text(cpp);ptx=file.with_suffix('.ptx')
                cmd=['nvcc','-std=c++17','-arch=sm_103a',*['-I'+str(p) for p in includes],*defs,'-ptx',str(file),'-o',str(ptx)]
                q=subprocess.run(cmd,capture_output=True,text=True)
                buf=q.stderr if q.returncode else ptx.read_text()
                ok=(bool(q.returncode)==bool(defs)) and all(token in buf for token in text_to_find)
                outs.append((identity,v,k,'sm_103a',q.returncode,int(ok),'|'.join(text_to_find),hashlib.sha256(cpp.encode()).hexdigest()))
    dump('cccl_versions.tsv','identity CCCL_VERSION header sha256',srcs)
    dump('cccl_controls.tsv','identity CCCL_VERSION case target exit verified required_witness snippet_sha256',outs)
    print([(r[1],r[2],r[4],r[5]) for r in outs])
    assert all(r[5] for r in outs)
if __name__=='__main__':
    main()
