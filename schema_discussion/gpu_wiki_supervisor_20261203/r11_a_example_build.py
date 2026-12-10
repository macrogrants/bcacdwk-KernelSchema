"""重新产生三个目标的单函数 PTX、cubin、反汇编并核对该机器指令。"""
from tempfile import TemporaryDirectory
from pathlib import Path
import re,subprocess,hashlib,tarfile
from r09_b_common import D,dump
from r03_b_source import LIVE
srcroot=LIVE/"reference-projects/cutlass"
assert subprocess.check_output(["git","-C",srcroot,"rev-parse","HEAD"],text=True).strip()=="e8ecfad75b44d1ad56264f5001d877e9e47fe080"
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
out=[]
with TemporaryDirectory() as tmp:
 t=Path(tmp);src=D/'r11_a_packed.cu'
 for tool in ('nvcc','ptxas','cuobjdump'):
  assert 'V13.1.115' in subprocess.check_output([tool,'--version'],text=True),tool
 archive=t/'headers.tar'
 subprocess.run(['git','-C',str(srcroot),'archive','--format=tar','--output='+str(archive),'e8ecfad75b44d1ad56264f5001d877e9e47fe080','include'],check=True)
 with tarfile.open(archive) as package:package.extractall(t,filter='data')
 for arch in ['sm_103','sm_103f','sm_103a']:
  p=t/(arch+'.ptx');b=t/(arch+'.cubin');s=t/(arch+'.sass')
  subprocess.run(['nvcc','-std=c++17','-arch='+arch,'-ptx','-I'+str(t/'include'),str(src),'-o',str(p)],check=True)
  subprocess.run(['ptxas','-arch='+arch,str(p),'-o',str(b)],check=True)
  s.write_bytes(subprocess.check_output(['cuobjdump','--dump-sass',str(b)]))
  asm=s.read_text();assert 'Function : packed_sum' in asm
  pc=re.search(r'/\*([0-9a-f]+)\*/\s+FADD2\b',asm)[1];ptx=p.read_text().splitlines()
  line=next(i for i,v in enumerate(ptx,1) if 'add.rn.f32x2' in v)
  out.append([arch,'13.1.115','packed_sum',line,pc,'FADD2',digest(src),digest(p),digest(b),digest(s),'同函数静态 PC；不含设备运行'])
dump('r11_a_example_builds.tsv','target toolkit function ptx_line relative_PC_hex opcode source_sha256 ptx_sha256 cubin_sha256 sass_sha256 evidence',out)
