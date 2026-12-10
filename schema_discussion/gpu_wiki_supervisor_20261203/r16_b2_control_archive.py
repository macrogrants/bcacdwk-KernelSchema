from r16_b2_core import *
import tarfile
cache=Path('/tmp/kernel-wiki-r16-b2-ptx-witness')
def save_object(group,target,test,src,obj,sass,stderr,cu_source=''):
    dest=cache/group/target/test;dest.mkdir(parents=True,exist_ok=True);(dest/'input.ptx').write_bytes(src.read_bytes());(dest/'ptxas.log').write_text(stderr.replace(str(src),'input.ptx'))
    if obj.is_file():(dest/'probe.cubin').write_bytes(obj.read_bytes());(dest/'probe.sass').write_text(sass)
    if cu_source:(dest/'original-kernel.cu').write_text(cu_source)
def pack():
    objs=sorted(p for p in cache.rglob('*') if p.is_file());assert len({p.parent for p in objs})==116
    dump('r16_b2_control_object_digests.tsv','relative_path bytes sha256',((p.relative_to(cache),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()) for p in objs))
    with tarfile.open(D/'r16_b2_control_objects.tar.gz','w:gz') as tar:
        for p in objs:tar.add(p,arcname=p.relative_to(cache))
    print('preserved',len(objs),'in',len({p.parent for p in objs}),'control cases')
if __name__=='__main__':pack()
