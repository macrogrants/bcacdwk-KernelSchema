from pathlib import Path
from tempfile import TemporaryDirectory
import re, subprocess, sys

src = Path(sys.argv[1]).read_text()
bins = Path("/opt/venv/python3.13.12/lib/python3.13/site-packages/triton/backends/nvidia/bin")
for exe, isa, arch in [(bins/"ptxas", "8.7","sm_90"), (bins/"ptxas-blackwell","8.8","sm_103a"), (Path("/usr/local/cuda/bin/ptxas"),"9.1","sm_103a")]:
    print(subprocess.check_output([exe,"--version"],text=True).splitlines()[-2],isa,arch)
    with TemporaryDirectory() as d:
        p=Path(d)/"entry.ptx"
        cub=p.with_suffix(".cubin")
        for order in ("acquire","relaxed","release"):
            p.write_text(src.replace("9.1",isa).replace("sm_103a",arch).replace(".acquire.",f".{order}."))
            asm=subprocess.run([exe, "-arch="+arch,p,"-o",cub],capture_output=True,text=True)
            print(order,asm.returncode)
            if order=="release":
                assert asm.returncode and "Illegal modifier '.release'" in asm.stderr,asm.stderr
                print(asm.stderr.splitlines()[0].split("line ",1)[1])
                continue
            assert asm.returncode==0,asm.stderr
            dis=subprocess.check_output(["cuobjdump","-sass",cub],text=True)
            for s in dis.splitlines():
                if re.search(r' (LDGMC\.|STG\.|CCTL\.)',s):print(s.split(";")[0].strip())
            assert "LDGMC.E.ADD.F32" in dis and "STG.E" in dis
