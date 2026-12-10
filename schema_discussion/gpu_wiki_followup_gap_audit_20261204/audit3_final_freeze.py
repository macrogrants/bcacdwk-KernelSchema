"""Generate the final portable wiki, hash all byte streams, and isolate the reader mount."""
from pathlib import Path
from tempfile import mkdtemp
import csv, gzip, hashlib, json, os, re, shlex, shutil, subprocess, sys, tarfile

work = Path(sys.argv[1]).resolve()
receipts = Path(__file__).resolve().parent
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def inventory(root):
    children = list(root.rglob("*"))
    assert all(not x.is_symlink() and x.name != ".git" for x in children)
    return sorted((p.relative_to(root).as_posix(), sha(p)) for p in children if p.is_file())

rows = inventory(work)
assert len(rows) == 385
manifest = receipts / "audit3_final_path_sha256.tsv"
with manifest.open("w") as f:
    writer = csv.writer(f, delimiter="\t", lineterminator="\n")
    writer.writerow(("path", "sha256"))
    writer.writerows(rows)
archive = receipts / "audit3_final_wiki.tar.gz"
with archive.open("wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz, tarfile.open(fileobj=gz, mode="w") as tar:
    for rel, digest in rows:
        file = work / rel
        member = tarfile.TarInfo("gpu_wiki/" + rel)
        member.size = file.stat().st_size
        member.mode = 0o755 if os.access(file, os.X_OK) else 0o644
        with file.open("rb") as source:
            tar.addfile(member, source)
root = Path(mkdtemp(prefix="gpu-wiki-followup-r3-final-", dir="/tmp"))
with tarfile.open(archive) as tar:
    archived = [(m.name.removeprefix("gpu_wiki/"), hashlib.sha256(tar.extractfile(m).read()).hexdigest()) for m in tar if m.isfile()]
    assert rows == archived
    tar.extractall(root, filter="data")
standalone = root / "gpu_wiki"
assert rows == inventory(standalone) == inventory(work)
for file in standalone.rglob("*"):
    file.chmod(0o555 if file.is_dir() or os.access(file, os.X_OK) else 0o444)
standalone.chmod(0o555)

# The reader has a private network namespace, just the small read-only command set, and a read-only wiki bind mount.
for program in "bash env rg cat ls sed awk grep head tail wc sort find sha256sum cut nl tr pwd readlink".split():
    binary = Path(shutil.which(program)).resolve()
    (root/"bin").mkdir(exist_ok=True)
    shutil.copy2(binary, root/"bin"/program)
    libs = subprocess.run(["ldd", binary], text=True, capture_output=True).stdout
    for lib in re.findall(r"(/[^ ()\n]+)", libs):
        target = root / lib.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            shutil.copy2(lib, target)
(root/"dev").mkdir()
(root/"dev/null").touch()
launcher = root / "start"
script = '''set -eu
mount --bind /dev/null "$1/dev/null"
mount --bind "$1/gpu_wiki" "$1/gpu_wiki"
mount -o remount,bind,ro "$1/gpu_wiki"
exec chroot "$1" /bin/env -i PATH=/bin LANG=C /bin/bash -c 'cd /gpu_wiki && exec /bin/bash -c "$1"' _ "$2"'''
launcher.write_text("#!/bin/bash\nexec unshare -Urnm --propagation private /bin/bash -c "+shlex.quote(script)+" _ "+shlex.quote(str(root))+' "$1"\n')
launcher.chmod(0o755)
probe = '''test ! -e /home && test ! -e /proc && test ! -e /gpu_wiki/.git && test ! -e /gpu_wiki/../schema_discussion && test -z "$(command -v git)" && test -c /dev/null && if (: > /gpu_wiki/.readonly-test); then exit 1; fi; test ! -e /gpu_wiki/.readonly-test && pwd && find . -type f | wc -l'''
test = subprocess.run([launcher,probe],capture_output=True,text=True,check=True)
assert "Read-only file system" in test.stderr, test.stderr
observed = test.stdout.splitlines()
assert observed == ["/gpu_wiki","385"] and rows == inventory(standalone)
res=dict(files=len(rows),directories=len(list(standalone.rglob("README.md"))),manifest=manifest.name,
         manifest_sha256=sha(manifest),archive=archive.name,archive_sha256=sha(archive),
         archive_bytes=archive.stat().st_size,clean_wiki=str(standalone),offline_reader=str(launcher),
         readonly_probe="creation rejected by private read-only bind mount",isolated_observation=observed)
(receipts/"audit3_final_freeze.json").write_text(json.dumps(res,indent=2)+"\n")
print(json.dumps(res))
