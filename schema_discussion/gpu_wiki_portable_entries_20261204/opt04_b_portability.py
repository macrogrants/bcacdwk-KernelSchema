"""Reader-path audit. Only input: exported gpu_wiki/. Stages the tested groups outside any repo."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

parser=argparse.ArgumentParser()
parser.add_argument("wiki",type=Path)
opts=parser.parse_args()
wiki=opts.wiki.resolve()
groups=("operators","profiling","layout","disassembly")
with tempfile.TemporaryDirectory(prefix="wiki R04 B no git ") as tmp:
    root=Path(tmp)/"GPU wiki export"
    base=root/"examples"
    for group in groups:
        shutil.copytree(wiki/"examples"/group,base/group)
    env={"PATH":"/no executables here","HOME":str(Path(tmp)/"new home"),"LANG":"C.UTF-8"}
    def run(label,group,argv,parts=(),rc=0,other=None):
        cmd=[sys.executable,"-I","-S","-B",*map(str,argv)]
        proc=subprocess.run(cmd,cwd=group,env=env,text=True,capture_output=True,input=other)
        out=proc.stdout+proc.stderr
        assert proc.returncode==rc and all(piece in out for piece in parts),(label,proc.returncode,parts,out)
        print(f"PASS {label} (exit={proc.returncode})")
        if label in ('FMHA','MoE','MXFP4','scale','classification','action','disassembly fixture','CUDA object'):
            print(proc.stdout.rstrip())
    op,pro,layout,dis=(base/g for g in groups)
    run("FMHA",op,["fmha_contract.py"],("out=2.671875","out=2.666015625","second_V_scale=2 returned=None BF16_out=7.0","BF16_out=3.5"))
    run("MoE",op,["moe_rounding.py"],("0.330078125","0.328125","0.33203125","BF16_y=1.09375 returned=None"))
    run("MXFP4",op,["mxfp4_writeback.py"],tuple(f"elements=16512 min={v} max={v} last={v}" for v in [28,14,15])+("rows=[1.0, -1.0, 4.0], [2.0, -2.0, 8.0]",))
    run("scale",layout,["scale_layout.py"],("unique=512 offsets=0..511 storage=512 B","unique=1024 offsets=0..1023 storage=1024 B"))
    run("classification",pro,["ncu_classifier.py"],("load sectors/requests=6 -> C-high","store bytes/sector=16 -> _mem-medium","E-medium, M-medium","short scoreboard=3 -> H-low"))
    run("classifier JSON",pro,["ncu_classifier.py","store_metrics.json"],('[["D", "medium"]]',))
    run("classifier stdin",pro,["ncu_classifier.py","-"],("[]",),other='{"launch__waves_per_multiprocessor":"n/a"}')
    run("non-object input",pro,["ncu_classifier.py","-"],("expected one JSON object",),rc=2,other='[]')
    run("action",Path(tmp),[pro/"ncu_action.py"],("3113.710 GB/s","1307.584 GB/s","median=3.5 µs","samples=10","abs_pc=0x140000090"))
    run("reader CSV path",pro,["ncu_action.py","--windows","windows.csv"],("A=3.5, B=4, C=1, D=3, E=5",))
    csv=(pro/'windows.csv').read_text()
    for label,data,why in [
        ("duplicate", csv+"A,r0-a0,50\n","duplicate"),
        ("negative",csv.replace(',2500',',-1'),"nonnegative"),("NaN",csv.replace(',2500',',NaN'),"finite"),
        ("missing time",csv.replace(',2500',','),"invalid raw"),("blank launch",csv.replace('A,r0-a0','A,'),"invalid capture"),
        ("four windows",csv.replace('E,r0-a0,5000\n',''),"exactly five"),("extra column",csv.replace(',4000',',4000,2'),"invalid capture")]:
        file=pro/(label+" fixture.csv");file.write_text(data)
        run("reject "+label,pro,["ncu_action.py","--windows",file],(why,),rc=2)
    run("SDK optional",pro,["ncu_action.py","report.ncu-rep"],("Nsight Compute SDK",),rc=2)
    run("reject negative PC",pro,["ncu_action.py","r.ncu-rep","--pc","-1"],("unsigned 64-bit",),rc=2)
    run("reject nonreport PC",pro,["ncu_action.py","--pc","0xb0"],("require a report",),rc=2)
    run("disassembly fixture",dis,["sass_offsets.py","blockscaled.ptx","probe_excerpt.sass"],("probe_block16 group=1 PTX=1 SASS=1 first_relative_pc=0xb0",))
    for tag,fn,suffix,expected in (("symbol","probe_other","", "unpaired"),("CTA group","probe_block16",".2CTA","unpaired"),("missing function",None,"","missing cuobjdump")):
        altered=(f"Function : {fn}\n" if fn else "")+f"/*00b0*/ @P0 UTCOMMA{suffix}.BLOCK16 ;\n"
        sample=dis/"mismatch.sass";sample.write_text(altered)
        run("detect "+tag,dis,["sass_offsets.py","blockscaled.ptx",sample],(expected,),rc=2)
    doubled=dis/"concatenated.sass"
    doubled.write_text(2*(dis/"probe_excerpt.sass").read_text())
    run("reject repeated Function across objects",dis,["sass_offsets.py","blockscaled.ptx",doubled],("select one cubin",),rc=2)
    code="""import runpy
from pathlib import Path
fm=runpy.run_path('operators/fmha_contract.py')
mo=runpy.run_path('operators/moe_rounding.py')
mx=runpy.run_path('operators/mxfp4_writeback.py')
nc=runpy.run_path('profiling/ncu_action.py')
cl=runpy.run_path('profiling/ncu_classifier.py')
la=runpy.run_path('layout/scale_layout.py')
def fail(call,*args):
    try: call(*args)
    except ValueError: return
    raise AssertionError((call,args))
out,lse=[99],[99]
assert fm['half_attention'](out,lse,fm['bf16'],return_lse=False) is out and lse==[1.]
pair=fm['half_attention'](out,None,fm['fp16'],return_lse=True)
assert pair[0] is out and pair[1] is None
y=[99]; assert mo['write_token'](y,[]) is None and y==[0.]
for row in (bytes(),bytes(15),bytes(32)): fail(mx['decode_row'],row,[1.])
fail(mx['decode_row'],bytes(16),[float('nan')])
fail(mx['dot'],[1.],[1.,1.]); fail(mx['matrix_product'],[],[[2.]])
fail(mx['writeback'],[1.,3.],[0.])
x=[1.,-1.,3.,4.,-2.,7.];mx['writeback']([2.,4.,6.,8.,10.,12.],x,alpha=.5,c=x)
assert x==[2.,1.,6.,8.,3.,13.]
for row,k in ((-1,0),(0,-1),(0,64)): fail(la['scale_offset'],row,k)
for rows in (128,256):
    assert {la['scale_offset'](r,k) for r in range(rows) for k in range(64)}==set(range(rows*4))
for vals in ((1.,2.,0.),(-1.,2.,1.),(1.,2.,'NaN')): fail(nc['decimal_gbs'],*vals)
assert nc['pc_counts']('launch__registers_per_thread',[32],[0x140000090])=={}
assert nc['pc_counts'](nc['STALL'],[32],None)=={}
for counts,ids in (([1,2],[16]),([1.25],[16]),([-1],[16]),([1],[-1])): fail(nc['pc_counts'],nc['STALL'],counts,ids)
assert nc['pc_counts'](nc['STALL'],[2,5,3],[16,32,16])=={16:5,32:5}
assert cl['diagnose']({cl['METRICS']['waves']:False})==[]
"""
    run("independent checks for mutation, rounding, K, alias, span, units and ID types",base,["-c",code])
    ptxas,cuobjdump=shutil.which("ptxas"),shutil.which("cuobjdump")
    if ptxas and cuobjdump:
        # Optional compiler phase with the toolkit environment. No device is launched.
        subprocess.run([ptxas,"-arch=sm_103a","blockscaled.ptx","-o","probe.cubin"],cwd=dis,check=True)
        dump=subprocess.check_output([cuobjdump,"--dump-sass","probe.cubin"],cwd=dis,text=True)
        (dis/"probe.sass").write_text(dump)
        run("CUDA object",dis,["sass_offsets.py","blockscaled.ptx","probe.sass"],("probe_block16 group=1 PTX=1 SASS=1",))
        fixture=(dis/'probe_excerpt.sass').read_text()
        fresh="\n".join(l for l in dump.splitlines() if "Function :" in l or "UTCOMMA.BLOCK16" in l)+"\n"
        print("stored 13.1.115 excerpt equals current Toolkit output:",fixture==fresh)
    else:
        print("CUDA object: toolchain unavailable")
