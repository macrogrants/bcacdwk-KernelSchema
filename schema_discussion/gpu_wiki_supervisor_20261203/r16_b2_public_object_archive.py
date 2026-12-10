"""Retain the independently checked public blobs used for fixed remote line links."""
from r16_b2_core import *
import tarfile,io
def run():
    meta={r['sha256']:r for r in records('r16_b2_fixed_public_replies.tsv') if r['outcome']=='固定公开原文已读取'}
    dst=D/'r16_b2_public_source_objects.tar.gz'
    with tarfile.open(dst,'w:gz') as out:
        for sha,r in sorted(meta.items()):
            f=Path('/tmp/kernel-wiki-r16-b2-public')/hash_text(r['raw']);buf=f.read_bytes()
            assert hashlib.sha256(buf).hexdigest()==sha and hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\0'+buf).hexdigest()==r['git_blob']
            entry=tarfile.TarInfo(sha);entry.size=len(buf);entry.mode=0o644;out.addfile(entry,io.BytesIO(buf))
    print(len(meta),dst.stat().st_size)
if __name__=='__main__':run()
