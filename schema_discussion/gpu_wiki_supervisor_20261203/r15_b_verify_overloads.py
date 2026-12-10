from r15_b_publish_core import *
import subprocess,tempfile,tarfile,io
def run():
 p='programming/cute-cpp/hopper-mma-operands.md';half='programming/cuda-cpp/half-conversion.md';files=[(p,'host-check'),(half,'ties'),('programming/cute-cpp/selecting-a-collective.md','layout')];res=[]
 with tempfile.TemporaryDirectory(prefix='r15b-published-')as t:
  a=Path(t);raw=subprocess.check_output(['git','-C',str(POOL/'reference-projects/cutlass'),'archive','e8ecfad75b44','include'])
  with tarfile.open(fileobj=io.BytesIO(raw),mode='r:') as z:z.extractall(a,filter='data')
  for pg,frag in files:
   s=(W/pg).read_text().split('<a id="'+frag+'"></a>',1)[1];code_=re.search(r'~~~cpp\s*\n(.*?)\n~~~',s,re.S)[1];fp=a/'verify.cpp';fp.write_text(code_);hasmain='int main(' in code_;cmd=['g++','-std=c++17','-O2','-I'+str(a/'include'),'-I/usr/local/cuda/include','-I/usr/local/cuda/include/cccl']
   if not hasmain:cmd+=['-c']
   cmd+=[str(fp),'-o',str(a/('check'if hasmain else 'check.o'))];q=subprocess.run(cmd,capture_output=True,text=True);assert q.returncode==0,q.stderr[:600]
   if hasmain:subprocess.run([str(a/'check')],check=True)
   res.append([pg+'#'+frag,sh(code_),subprocess.check_output(['g++','-dumpfullversion'],text=True).strip(),'完整 CPU 执行' if hasmain else '固定头静态断言通过'])
 dump('r15_b_release_cxx_checks.tsv','primary code_sha256 compiler outcome',res)
if __name__=='__main__':run()
