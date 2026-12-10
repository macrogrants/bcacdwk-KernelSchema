"""H1 的原句和残缺语法；用内存文件只复核自写操作数的汇编准入。"""
import os
import re
from r12_a_common import *

source=table("r10_a_secondary.tsv")
allrows=[]; compiler="/usr/local/cuda-13.1/bin/ptxas"
version=subprocess.check_output([compiler,"--version"],text=True);assert "V13.1.115" in version
for i,r in source:
    if r["id"] not in {"HIT-104","HIT-105","HIT-440","HIT-441"}:continue
    c,path,ln=r["source_coordinate"].split(":");repo,rel=path.split("/",2)[1:];repo=AKA/"reference-projects"/repo
    data=git(repo,c,rel);line=data.decode().splitlines()[int(ln)-1]
    assert line.strip()
    use={"HIT-104":"跨厂商教学范围，未给板卡和每 SM/CTA 的可用量。","HIT-105":"作者示意的 SM 与 CU 分母不同，不能设作具体型号可见容量。",
         "HIT-440":"Hopper 示例中的宽范围，不覆盖 H100 卡档的独立 per-SM 和 per-block 约束。",
         "HIT-441":"文章的 H100 层级示意，A100 只作对照链接，未给具名工作集及测时窗。"}[r["id"]]
    allrows.append(["r10_a_secondary.tsv",i,r["id"],r["source_coordinate"],digest(data),"H1-ILLUSTRATION","","",use])
arguments={
155:"[r1],[r2]",164:"[r1],[bx,{r3,r4}],[r2]",165:"[r1],[bx,{r3,r4}],[r2],h",174:"r0,h8",
183:"{bx,by},[bz]",184:"{bx,by},[bz]",185:"{bx,by,bz,bw},[bp]",194:"[r1],32",203:"[r1],bx",212:"r1,32",221:"",
230:"{r0},[r1]",239:"[r1],bx,by,r2,p",240:"[r1],bx,by,r2,p",249:"[r1],{r0}"}
repairs={155:"clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.b128",
         165:"cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster",
         194:"tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32",203:"tcgen05.cp.cta_group::1.128x256b",
         212:"tcgen05.dealloc.cta_group::1.sync.aligned.b32",230:"tcgen05.ld.sync.aligned.32x32b.x1.b32",
         249:"tcgen05.st.sync.aligned.32x32b.x1.b32"}
syntax=[]
def assemble(arch,statement):
    data=(".version 9.1\n.target "+arch+"\n.address_size 64\n.visible .entry scope() {\n.reg .b32 r<5>;\n.reg .b64 bx,by,bz,bw,bp;\n.reg .pred p;\n.reg .b16 h;\n.reg .b8 h8;\n"+statement+"\nret;\n}\n").encode()
    infile=os.memfd_create("r12a-ptx");out=os.memfd_create("r12a-cubin")
    try:
        os.write(infile,data);os.lseek(infile,0,0)
        proc=subprocess.run([compiler,"--gpu-name",arch,"--output-file",f"/proc/self/fd/{out}",f"/proc/self/fd/{infile}"],pass_fds=(infile,out),capture_output=True)
        diag=proc.stderr.decode();os.lseek(out,0,0);b=os.read(out,100000)
        assert (proc.returncode==0)==bool(b),(arch,statement,diag)
        return proc.returncode,digest(data),digest(b) if b else digest(diag.encode())," ".join(x.partition("error")[2].strip(" :") for x in diag.splitlines() if "error " in x)
    finally:
        os.close(infile);os.close(out)
rr=table("r03_a_hardware_records.tsv")
for line,r in table("r10_a_records.tsv"):
    if r["action"]!="作者示例待词法复核":continue
    n=int(r["id"].split("-")[1]);m=rr[n-1][1];data=git(AKA,m["commit"],m["path"])
    base=pointer(json.loads(data),m["pointer"]).split()[0].rstrip(";"); assert base==r["source_value"].rstrip(";")
    archres=[]
    attempts=[("历史 mnemonic",base,arguments[n])]
    if n in repairs:attempts.append(("补全/更正后 mnemonic",repairs[n],arguments[n]))
    if n==174:attempts.extend([("相同拼法但源 .b16",base,"r0,h"),("去掉 .rn 的反控",base.replace(".rn.","."),"r0,h8")])
    for label,token,operands in attempts:
        for arch in ["sm_100a","sm_103a"]:
            statement=(token+" "+operands).strip()+";"
            rc,p,h,diag=assemble(arch,statement)
            syntax.append([r["id"],label,arch,statement,rc,p,h,diag])
            archres.append(arch+" "+label+" "+("可编" if not rc else "拒绝"))
    allrows.append(["r10_a_records.tsv",line,r["id"],m["commit"]+":"+m["path"]+"#"+m["pointer"],digest(data),"LEGACY-ISA ASM",base," / ".join(archres),
                    "仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。"])
assert len(allrows)==19
write("h1_limits","source_table source_line key physical_origin sha256 decision historical_spelling compile_scope use",allrows)
write("h1_syntax","record version target complete_tested_statement ptxas_rc input_sha256 cubin_or_diagnostic_sha256 diagnostic",syntax)
