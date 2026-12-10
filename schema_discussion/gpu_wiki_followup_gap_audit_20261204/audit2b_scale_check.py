from pathlib import Path
import re,runpy,subprocess,sys
root=Path(sys.argv[1]).resolve()
file=root/"examples/layout/scale_layout.py"
off=runpy.run_path(str(file))["scale_offset"]
native=Path(__file__).with_name("audit2b_scale_native.out")
total=0
for raw in native.read_text().splitlines():
    m=re.fullmatch(r"(SFA|SFB) k=(\d+) stride=(\d+) used_extent=(\d+) total=(\d+) hash=([\da-f]+)",raw)
    side,k,stride,filtered,cosize,checksum=m.groups()
    rows=128 if side=="SFA" else 256
    k,stride,filtered,cosize=map(int,(k,stride,filtered,cosize))
    com=0
    expected_stride=(rows//128)*((k+63)//64)*512
    for b in range(2):
        for r in range(rows):
            for x in range(k):com=(com*131+off(r,x,k)+b*expected_stride)&((1<<64)-1)
    assert f"{com:016x}"==checksum and stride==expected_stride and cosize==filtered==2*stride
    out=subprocess.check_output([sys.executable,"-IB",file,"--k",str(k),"--batches","2"],text=True)
    assert f"batch stride={stride} B, total={cosize} B" in out
    print(side,k,rows*2*k,"offsets; stride",stride,"B")
    total+=rows*2*k
print("passed",total,"logical coordinate visits, four K, two batches, actual CuTe C++ host layout")
