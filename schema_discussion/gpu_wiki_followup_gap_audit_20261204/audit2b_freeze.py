from pathlib import Path
from tempfile import mkdtemp, TemporaryDirectory
import csv,hashlib,tarfile,gzip,shutil,json,subprocess,os,re,sys
D=Path(__file__).resolve().parent
W=Path(sys.argv[1]).resolve()
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def manifest(root):
    assert not any(p.is_symlink() or p.name==".git" for p in root.rglob("*"))
    return [(p.relative_to(root).as_posix(),sha(p)) for p in sorted(root.rglob("*")) if p.is_file()]
rows=manifest(W)
manifest_path=D/"audit2b_path_sha256.tsv"
with manifest_path.open("w") as f:
    writer=csv.writer(f,delimiter="\t",lineterminator="\n");writer.writerow(("path","sha256"));writer.writerows(rows)
archive=D/"audit2b_wiki.tar.gz"
with archive.open("wb") as data,gzip.GzipFile(filename="",mode="wb",fileobj=data,mtime=0) as gz,tarfile.open(fileobj=gz,mode="w") as tf:
    for path,_ in rows:
        p=W/path;ti=tarfile.TarInfo("gpu_wiki/"+path)
        ti.size=p.stat().st_size;ti.mode=0o755 if os.access(p,os.X_OK) else 0o644
        with p.open("rb") as fp:tf.addfile(ti,fp)
isolated=Path(mkdtemp(prefix="gpu-wiki-followup-r2-",dir="/tmp"))
with tarfile.open(archive) as tf:tf.extractall(isolated,filter="data")
copy=isolated/"gpu_wiki"
assert rows==manifest(copy)==manifest(W)
for prog in ("bash","env","rg","cat","ls","sed","awk","head","tail","wc","sort","find","sha256sum","cut","nl","tr","pwd","readlink"):
    src=Path(shutil.which(prog) or "/bin/"+prog).resolve()
    (isolated/"bin").mkdir(exist_ok=True)
    shutil.copy2(src,isolated/"bin"/prog)
    deps=subprocess.run(["ldd",src],text=True,capture_output=True).stdout
    for lib in re.findall(r"(/[^ ()\n]+)",deps):
        q=isolated/lib.lstrip("/")
        q.parent.mkdir(parents=True,exist_ok=True)
        if not q.exists():shutil.copy2(lib,q)
start=isolated/"start"
start.write_text('#!/bin/bash\nexec unshare -Urn chroot '+str(isolated)+' /bin/env -i PATH=/bin LANG=C /bin/bash -c \'cd /gpu_wiki && /bin/bash -c "$1"\' _ "$1"\n')
start.chmod(0o755)
observed=subprocess.check_output([start,'test ! -e /home && test ! -e /proc && test ! -e /gpu_wiki/.git && test ! -e /gpu_wiki/../schema_discussion && test -z "$(command -v git)" && pwd && find . -type f | wc -l'],text=True).splitlines()
assert observed==["/gpu_wiki",str(len(rows))]
res=dict(files=len(rows),dirs=len([p for p in copy.rglob("*") if p.is_dir()])+1,manifest=manifest_path.name,manifest_sha256=sha(manifest_path),archive=archive.name,archive_sha256=sha(archive),archive_bytes=archive.stat().st_size,clean_wiki=str(copy),offline_reader=str(start),isolated_observation=observed)
(D/"audit2b_freeze.json").write_text(json.dumps(res,indent=2)+"\n")
print(json.dumps(res,ensure_ascii=False))
