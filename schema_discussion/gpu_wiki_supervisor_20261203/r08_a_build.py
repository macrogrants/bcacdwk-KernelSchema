"""Isolated assembly tests. CPU only. Input parameter bits stand for valid addresses/descriptors only when supplied by a caller; never launch these probes."""
import csv
import hashlib
import itertools
import os
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DISC = Path(__file__).resolve().parent
ROOT = Path.home() / "gpu_wiki_collect_20261203/h3/local/r8-sm103"
TOOLS = ("ptxas", "nvdisasm", "nvcc")
TARGETS = ("sm_103", "sm_103f", "sm_103a")
ROWS = []

def add(key, body, anchor, scope="exact form", keep=""):
    ROWS.append((key, body, anchor, scope, keep))

store32 = "st.global.b32 [a], r0;"
store16 = "st.global.b16 [a], h0;"
store64 = "st.global.b64 [a], t;"
for name,body,keep in [
    ("atom.global.add.f32", "atom.global.add.f32 r0, [b], r1;", store32),
    ("atom.global.add.f64", "atom.global.add.f64 t, [b], c;", store64),
    ("atom.shared.add.f32", "atom.shared.add.f32 r0, [r1], r2;", store32),
    ("atom.shared::cluster.add.u32", "atom.shared::cluster.add.u32 r0, [r1], r2;", store32)]:
    add(name,body,"parallel-synchronization-and-communication-instructions-atom",keep=keep)
add("barrier.cluster.wait","barrier.cluster.wait.acquire;","parallel-synchronization-and-communication-instructions-barrier-cluster")
add("barrier.red.popc.u32","bar.red.popc.u32 r0, 0, p;","parallel-synchronization-and-communication-instructions-bar",keep=store32)
add("clusterlaunchcontrol.query_cancel","mov.b128 q, {r1,r2,r3,r4}; clusterlaunchcontrol.query_cancel.is_canceled.pred.b128 p, q; selp.u32 r0, 1, 0, p;","parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-query-cancel","is_canceled form only",store32)
add("clusterlaunchcontrol.try_cancel.multicast","clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.multicast::cluster::all.b128 [r1], [r2];","parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-try-cancel")
add("cp.reduce.async.bulk.add","cp.reduce.async.bulk.global.shared::cta.bulk_group.add.u32 [b], [r1], 16;","data-movement-and-conversion-instructions-cp-reduce-async-bulk","u32 shared::cta→global, 16 bytes")
for name,body,keep in [
    ("cvt.f32.bf16","cvt.f32.bf16 r0, h1;",store32),
    ("cvt.rn.bf16.f32","cvt.rn.bf16.f32 h0, r1;",store16),
    ("cvt.rn.satfinite.e2m1x2.f32","cvt.rn.satfinite.e2m1x2.f32 u, r1, r2; mov.b16 h0, {u,u};",store16),
    ("cvt.rn.satfinite.e4m3x2.f32","cvt.rn.satfinite.e4m3x2.f32 h0, r1, r2;",store16),
    ("cvt.rp.satfinite.ue8m0x2.f32","cvt.rp.satfinite.ue8m0x2.f32 h0, r1, r2;",store16),
    ("cvt.rs.bf16x2.f32","cvt.rs.bf16x2.f32 r0, r1,r2,r3;",store32)]:
    add(name,body,"data-movement-and-conversion-instructions-cvt",keep=keep)
add("discard.global.L2","discard.global.L2 [b], 128;","data-movement-and-conversion-instructions-discard")
add("fence.mbarrier_init.release.cluster","fence.mbarrier_init.release.cluster;","parallel-synchronization-and-communication-instructions-membar")
add("fence.sc.sys","fence.sc.sys;","parallel-synchronization-and-communication-instructions-membar")
add("ldmatrix.x2.trans","ldmatrix.sync.aligned.m8n8.x2.trans.shared.b16 {r0,r5}, [r1];","warp-level-matrix-instructions-ldmatrix",keep=store32+" st.global.b32 [a+4], r5;")
add("mbarrier.arrive.shared::cluster","mbarrier.arrive.release.cluster.shared::cluster.b64 _, [r1];","parallel-synchronization-and-communication-instructions-mbarrier-arrive")
for name,suffix,ashape,bshape in [
    ("mma.sync.m16n8k16","m16n8k16.row.col.f32.f16.f16.f32","{r1,r2,r3,r4}","{r1,r2}"),
    ("mma.sync.m16n8k256.b1","m16n8k256.row.col.s32.b1.b1.s32.xor.popc","{r1,r2,r3,r4}","{r1,r2}"),
    ("mma.sync.m16n8k32.e4m3","m16n8k32.row.col.f32.e4m3.e4m3.f32","{r1,r2,r3,r4}","{r1,r2}"),
    ("mma.sync.m16n8k32.s8","m16n8k32.row.col.s32.s8.s8.s32","{r1,r2,r3,r4}","{r1,r2}")]:
    add(name,"mma.sync.aligned."+suffix+" {r5,r6,r7,r8},"+ashape+","+bshape+",{r1,r2,r3,r4};","warp-level-matrix-instructions-mma",suffix,"st.global.v4.b32 [a], {r5,r6,r7,r8};")
add("movmatrix.m8n8.trans.b16","movmatrix.sync.aligned.m8n8.trans.b16 r0, r1;","warp-level-matrix-instructions-movmatrix",keep=store32)
for name in ("redux.sync.add.f32","redux.sync.max.abs.f32","redux.sync.max.f32","redux.sync.add.u32"):
    add(name,name+" r0,r1,0xffffffff;","parallel-synchronization-and-communication-instructions-redux-sync",keep=store32)
add("stmatrix.x4","stmatrix.sync.aligned.m8n8.x4.shared.b16 [r1],{r1,r2,r3,r4};","warp-level-matrix-instructions-stmatrix")
add("tcgen05.commit.cta_group::2.multicast","tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64 [r1],h1;","tcgen-async-sync-operations-commit")
add("tcgen05.cp","tcgen05.cp.cta_group::1.128x256b [r1],b;","tcgen05-instructions-tcgen05-cp","one shape; completion protocol not exercised")
add("tcgen05.fence","tcgen05.fence::before_thread_sync;","tcgen05-special-sync-operations-fence","before_thread_sync instance of broad historical label")
add("tcgen05.fence::after_thread_sync","tcgen05.fence::after_thread_sync;","tcgen05-special-sync-operations-fence")
mma="tcgen05-mma-instructions-mma"
for name,modifier,group,mt in [
    ("tcgen05.mma.ashift","kind::f16.ashift",1,128),("tcgen05.mma.cta_group::2","kind::f16",2,256),
    ("mma-ts-control","kind::f16",1,128),("mma-ashift-2cta","kind::f16.ashift",2,256),
    ("mma-ashift-fill","kind::f16.ashift.collector::a::fill",1,128),
    ("mma-ashift-lastuse","kind::f16.ashift.collector::a::lastuse",1,128),("mma-ashift-discard","kind::f16.ashift.collector::a::discard",1,128),
    ("mma-ashift-use-invalid","kind::f16.ashift.collector::a::use",1,128),
    ("mma-i8","kind::i8",1,128),("mma-ss-ashift-invalid","kind::f16.ashift",1,128),
    ("mma-ws-ashift-invalid","kind::f16.ashift",1,128)]:
    descriptor=((mt>>4)<<24) | ((128>>3)<<17) | (int('i8' not in name)<<4) | ((2<<4) if 'i8' in name else 0)
    src="c" if "ss-" in name else "[r2]"
    prefix="tcgen05.mma.ws" if "ws-" in name else "tcgen05.mma"
    add(name,f"mov.b32 r9, {descriptor}; {prefix}.cta_group::{group}.{modifier} [r1],{src},b,r9,p;",mma+("-ws" if "ws-" in name else ""),f"M{mt}N128, "+("integer K32" if 'i8' in name else 'F16 inputs K16, F32 D')+f", idesc 0x{descriptor:08x}")
add("tma-load-linear-1k","cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b],1024,[r2];","data-movement-and-conversion-instructions-cp-async-bulk","global→cluster shared, 1024 bytes, normal issue only")
add("tma-load-2d","cp.async.bulk.tensor.2d.shared::cluster.global.mbarrier::complete_tx::bytes [r1],[b,{r2,r3}],[r4];","data-movement-and-conversion-instructions-cp-async-bulk-tensor","descriptor is dynamic; shape/bytes not imposed by opcode")
add("tma-multicast","cp.async.bulk.shared::cluster.global.mbarrier::complete_tx::bytes.multicast::cluster [r1],[b],4096,[r2],h1;","data-movement-and-conversion-instructions-cp-async-bulk","4096 bytes per destination; mask parameter")
add("tma-store-bulk-group","cp.async.bulk.global.shared::cta.bulk_group [b],[r1],1024; cp.async.bulk.commit_group; cp.async.bulk.wait_group.read 0;","data-movement-and-conversion-instructions-cp-async-bulk","read completion from source SMEM only; global visibility distinct")
add("weak-cluster-store","st.async.weak.shared::cluster.mbarrier::complete_tx::bytes.u32 [r1], r3,[r2];","data-movement-and-conversion-instructions-st-async","remote destination and target mbarrier must be in same CTA")
add("tcgen05.shift.cta_group::1.down","tcgen05.shift.cta_group::1.down [r2];","tcgen05-instructions-tcgen05-shift")
add("mma-plus-separate-shift","mov.b32 r9, 0x08200010; tcgen05.mma.cta_group::1.kind::f16 [r1],[r2],b,r9,p; tcgen05.shift.cta_group::1.down [r2];",mma,"M128N128K16 F16/F32, TS; separate shift of A")
for typ in ("f16","f32"):
    desc=0x08200000 | (16 if typ=="f32" else 0)
    add("mma-f8f6f4-D-"+typ,f"mov.b32 r9, {desc}; tcgen05.mma.cta_group::1.kind::f8f6f4 [r1],c,b,r9,p;",mma,f"M128N128K32 SS, E4M3/E4M3, D={typ}, idesc 0x{desc:08x}")
for op in ("add","sub","mul","fma","max"):
    inputs="b,c,d" if op=="fma" else "b,c"
    add(op+".f32x2",f"{op}.rn.f32x2 t,{inputs};" if op!="max" else "max.f32x2 t,b,c;","floating-point-instructions-"+op,keep=store64)
for group in (1,2):
    add(f"alloc-protocol-{group}",f"tcgen05.alloc.cta_group::{group}.sync.aligned.shared::cta.b32 [r1], 32; tcgen05.relinquish_alloc_permit.cta_group::{group}.sync.aligned; ld.shared.b32 r0,[r1]; tcgen05.dealloc.cta_group::{group}.sync.aligned.b32 r0,32;","tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit","no intervening TMEM uses; participating full warp per CTA; compile only")
add("tcgen05.wait","tcgen05.wait::ld.sync.aligned;","tcgen05-instructions-tcgen05-wait","load-side instance, compare tmem-load-plain where a returned register is consumed")
for pack in ("","pack::16b."):
    add("tmem-load-"+("pack" if pack else "plain"),f"tcgen05.ld.sync.aligned.32x32b.x1.{pack}b32 {{r0}}, [r1]; tcgen05.wait::ld.sync.aligned;","tcgen05-instructions-tcgen05-ld",keep=store32)

def sha(data):return hashlib.sha256(data).hexdigest()
def table(path, cols, rows):
    with path.open("w") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n");w.writerow(cols);w.writerows(rows)

def assemble(task, *, assembler='ptxas', disassembler='nvdisasm', ptx_version='9.1', root=ROOT):
    target,row=task
    key,body,anchor,scope,store=row
    clean=re.sub('[^A-Za-z0-9]+','_', key).strip('_')
    p=root/target/clean;p.mkdir(parents=True,exist_ok=True)
    sources=f""".version {ptx_version}
.target {target}
.address_size 64
.visible .entry test(.param .u64 out_ptr,.param .u64 desc_b,.param .u64 desc_a,.param .u64 x64,.param .align 16 .b8 args[16]) {{
 .reg .b8 u; .reg .b16 h0,h1; .reg .b32 r<10>; .reg .b64 a,b,c,d,t; .reg .b128 q; .reg .pred p;
 ld.param.u64 a,[out_ptr]; ld.param.u64 b,[desc_b]; ld.param.u64 c,[desc_a]; ld.param.u64 d,[x64];
 ld.param.v4.b32 {{r1,r2,r3,r4}},[args]; cvt.u16.u32 h1,r1; setp.ne.u32 p,r4,0;
 {body}
 {store}
 ret;
}}
"""
    (p/"probe.ptx").write_text(sources)
    r=subprocess.run([assembler,"-O3","-arch="+target,"probe.ptx","-o","probe.cubin"],cwd=p,text=True,capture_output=True)
    diag=(r.stderr+r.stdout).strip()
    (p/"assemble.log").write_text(diag)
    cubin=p/"probe.cubin"
    if r.returncode:
        if cubin.exists():cubin.unlink()
        (p/"probe.sass").unlink(missing_ok=True)
        return [key,target,scope,body,sha(sources.encode()),r.returncode,diag.replace("\n"," | "),"","","",str(p.relative_to(ROOT)),anchor]
    sass=subprocess.check_output([disassembler,"-c","probe.cubin"],cwd=p,text=True)
    (p/"probe.sass").write_text(sass)
    ops=re.findall(r"/\*([0-9a-f]+)\*/\s+([^\n;]+);",sass)
    ins=" | ".join(f"{pc}: {op.strip()}" for pc,op in ops if not op.strip().startswith(("EXIT","BRA","NOP","LDC","ULDC","IMAD.MOV","MOV ","STG","S2R","HFMA2.MMA")))
    return [key,target,scope,body,sha(sources.encode()),0,diag.replace("\n"," | "),sha(cubin.read_bytes()),sha(sass.encode()),ins,str(p.relative_to(ROOT)),anchor]

if __name__=="__main__":
    ROOT.mkdir(parents=True,exist_ok=True)
    assert len({r[0] for r in ROWS})==len(ROWS)
    table(DISC/"r08_a_build_tools.tsv",["tool","version","binary_sha256"],[(name,subprocess.check_output([name,"--version"],text=True).strip().splitlines()[-2:],sha(Path(shutil.which(name)).read_bytes())) for name in TOOLS])
    tasks=itertools.product(TARGETS,ROWS)
    with ThreadPoolExecutor(max_workers=5) as pool:
        table(DISC/"r08_a_builds.tsv",["form","target","condition","subject_ptx","ptx_sha256","ptxas_rc","diagnostic","cubin_sha256","disassembly_sha256","selected_relative_pcs_see_full_sass","archive_relative_to_local_r8_sm103","manual_anchor"],pool.map(assemble,tasks))
