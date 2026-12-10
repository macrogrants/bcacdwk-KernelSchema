"""Validate release provenance in memory from public endpoints; emit hashes and locators only."""
import base64
import csv
import hashlib
import io
import json
import tarfile
import urllib.request
from pathlib import Path
from time import sleep

D=Path(__file__).resolve().parent
REV='5f6902c536a2d35183d2d2cbe0ec2561364f4884'
IMAGE='sha256:0725ed044e80c230fcd54218ae3edc2855897ef7813b20868bdb53b03b99ea1c'
HEADER='usr/local/cuda-13.1/targets/x86_64-linux/include/cccl/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h'
ACQ_FILES={'VERSIONS.env':'a33745029af38ffa0e632a43a2b1e76c92d4d9ca','Dockerfile':'40daa8d5eec7d3909fc4dda223e5a0572c683ab4','Makefile':'54c1e17ce5966f8c2b187b7d4de120b6e15457c4','scripts/run_gpu.sh':'472a07f4e93a0701b2734c2c5c3bcc6f90e35484'}
def sha(x):return hashlib.sha256(x).hexdigest()
def get(url,headers=None):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers=headers or {}),timeout=20) as f:return f.read()
        except OSError:
            if attempt==2: raise
            sleep(1)
def main():
    out=[]
    for path,blob in ACQ_FILES.items():
        url='https://api.github.com/repos/Antoniomv7/gb300-microbench/contents/'+path+'?ref='+REV
        x=json.loads(get(url));b=base64.b64decode(x['content']);assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==blob==x['sha']
        needles={'VERSIONS.env':[IMAGE,'13.1.0-devel-ubuntu24.04','linux/amd64'],'Dockerfile':['FROM ${BASE_IMAGE}'],'Makefile':['$(CUDA_IMAGE)@$(CUDA_IMAGE_DIGEST)'],'scripts/run_gpu.sh':[':/workspace']}
        assert all(s.encode() in b for s in needles[path])
        out.append(['采集修订',path,sha(b),len(b),url,'项目构建/运行配方；采集时文件系统未附签名'])
    base='https://nvcr.io/v2/nvidia/cuda/';token=json.loads(get('https://nvcr.io/token?service=registry&scope=repository:nvidia/cuda:pull'))['token']
    headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.docker.distribution.manifest.v2+json'}
    def obj(section,digest):
        url=base+section+'/'+digest;b=get(url,headers);assert sha(b)==digest[7:];return b,url
    b,u=obj('manifests',IMAGE);manifest=json.loads(b);out.append(['基础镜像','manifest',sha(b),len(b),u,'发行固定镜像；可用 NVIDIA 注册表同摘要复取'])
    b,u=obj('blobs',manifest['config']['digest']);conf=json.loads(b);assert conf['architecture']=='amd64' and 'CUDA_VERSION=13.1.0' in conf['config']['Env']
    out.append(['基础镜像','config',sha(b),len(b),u,'linux/amd64，CUDA 13.1.0'])
    layer=manifest['layers'][-1];b,u=obj('blobs',layer['digest']);assert len(b)==layer['size'];a=tarfile.open(fileobj=io.BytesIO(b));p=a.extractfile('var/lib/dpkg/status').read()
    stanza=next(s for s in p.decode().split('\n\n') if s.startswith('Package: cuda-cccl-13-1\n'))
    assert 'Version: 13.1.78-1\n' in stanza and 'Status: install ok installed' in stanza
    out.append(['基础镜像','var/lib/dpkg/status',sha(b),len(b),u,'最后一层实际安装 cuda-cccl-13-1 = 13.1.78-1'])
    for v,d in [('78','c51793dfb6294139b7be97b998640250dc31b026efc86ca35aa00eed3aebbb16'),('115','4295c03d6577d870964cb53a8fe7767888a0a583ca0e52b3f1b09d8afb7e5631')]:
        url='https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2404/x86_64/cuda-cccl-13-1_13.1.'+v+'-1_amd64.deb'
        b=get(url);assert sha(b)==d and b.startswith(b'!<arch>\n');off=8
        while off<len(b):
            name=b[off:off+16].decode().strip().strip('/');l=int(b[off+48:off+58]);sl=b[off+60:off+60+l];off+=60+l+(l%2)
            if name.startswith('data.tar'):break
        t=tarfile.open(fileobj=io.BytesIO(sl));s=t.extractfile(next(m for m in t if m.name.lstrip('./')==HEADER)).read();lines=s.decode().splitlines()
        assert 'cp.async.bulk.tensor.2d.shared::cta.global' in lines[253] and '__smem_bar' in lines[259] and sha(s)=='3ebb49b534219e44b5de32581b8f646c274fd773b4d6b2e56297e6d27b61645c'
        out.append(['镜像版本的发行包' if v=='78' else '独立修订对照','deb',sha(b),len(b),url,'固定 x86_64 厂商包'])
        out.append(['发行头','/'+HEADER,sha(s),len(s),url+'#data.tar.xz','254 为内联指令，260 为同一条 asm 的 shared mbarrier 操作数；仅给指纹、位置与自述'])
    with (D/'r12_b_header.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('role item sha256 bytes origin bound'.split());w.writerows(out)
    print('verified Git/NGC/package/member rows', len(out))
if __name__=='__main__': main()
