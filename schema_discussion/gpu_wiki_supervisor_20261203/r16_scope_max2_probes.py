"""CPU-side contract and arithmetic checks; read existing reports using the vendor API."""
import ast
from collections import Counter
import hashlib
import math
from pathlib import Path
import re
import subprocess
import tempfile
import struct
import sys
from types import SimpleNamespace as NS

from r16_scope_max2_migration import D, NOW, put, rows

ROOT = Path.home() / "gpu_wiki_collect_20261203"
QUACK = ROOT / "h1" / "aka" / NOW / "reference-projects" / "quack"
QREV = "0735c7d47572bff49b334d5edf35731dffbd2465"
observations = []


def note(group, method, inputs, result):
    observations.append((group, method, inputs, str(result)))


def source(path):
    return subprocess.check_output(["git", "-C", str(QUACK), "show", QREV + ":" + path]).decode()


def host_function(src, cls, name, env):
    module = ast.parse(src)
    body = next(n.body for n in module.body if isinstance(n, ast.ClassDef) and n.name == cls) if cls else module.body
    func = next(n for n in body if isinstance(n, ast.FunctionDef) and n.name == name)
    func.decorator_list = []
    tree = ast.Module(body=[ast.parse("from __future__ import annotations").body[0], func], type_ignores=[])
    exec(compile(tree, name, "exec"), env)
    return env[name]


def main():
    import torch
    import torch.nn.functional as F
    class Arch(int):
        @property
        def major(self):
            return int(self) // 10
    class_arg = NS(sm_90=Arch(90))
    soft = source("quack/softmax.py")
    for arch, width in [(80, 32), (90, 32), (100, 32), (120, 32), (120, 16)]:
        env = dict(cutlass=NS(base_dsl=NS(BaseDSL=NS(_get_dsl=lambda: NS(get_arch_enum=lambda: Arch(arch))))), Arch=class_arg, const_expr=lambda x: x)
        for cls in ("Softmax", "SoftmaxBackward"):
            select = host_function(soft, cls, "_set_cluster_n", env)
            threads = host_function(soft, cls, "_threads_per_row", env)
            for n in [8192, 8193, 16384, 16385, 32768, 32769, 131073, 262145]:
                obj = NS(N=n, dtype=NS(width=width))
                select(obj)
                note("Q-softmax-schedule","固定类的纯宿主选择函数；替换取架构接口",f"{cls} SM{arch} dtype_width={width} N={n}", f"threads_per_row={threads(obj)} cluster_n={obj.cluster_n}")
    top = source("quack/topk.py")
    env = dict(math=math)
    init = host_function(top,"TopK","__init__",env)
    row = host_function(top,"TopK","_threads_per_row",env)
    for n, k in [(128,8),(128,3),(96,8),(8192,8),(256,256),(4096,128),(128,128)]:
        obj = NS()
        try:
            init(obj, NS(width=16), n, k)
            v = "构造通过，threads_per_row=" + str(row(obj))
        except AssertionError as err:
            v = "构造断言拒绝 " + str(err)
        note("Q-topk-contract","固定构造器和宿主行线程函数",f"N={n}, k={k}",v)
    # Ordinary wrapper branches. Inject only row-level loss, so no GPU kernel is executed.
    ce = source("quack/cross_entropy.py")
    fake = NS()
    # Match the actual order of arguments by indexing the pinned call, avoiding hand-coded API assumptions.
    apply_node = next(n for n in ast.walk(next(n for n in ast.parse(ce).body if isinstance(n,ast.FunctionDef) and n.name=="cross_entropy")) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=="apply")
    names=[n.id for n in apply_node.args]
    fake.apply=lambda *values: (lambda z:F.cross_entropy(z["x"],z["target"],weight=z["weight"],ignore_index=z["ignore_index"],reduction="none"))(dict(zip(names,values)))
    wrapped=host_function(ce,None,"cross_entropy",dict(torch=torch,CrossEntropyFunction=fake))
    # Row 0 has p[target]=1/4; row 1 p[target]=3/4; row 2 is ignored. Different class weights distinguish denominators.
    x=torch.tensor([[0.,math.log(3)],[0.,math.log(3)],[math.log(3),0.]])
    t=torch.tensor([0,1,-100]); weights=torch.tensor([1.,3.])
    for target in [t,torch.tensor([-100]*3)]:
        for w in (None,weights):
            for mode in ("mean","sum","none"):
                res=wrapped(x,target,weight=w,reduction=mode)
                note("Q-CE-mean","固定公开 wrapper；CPU reference 代叶层并执行其真实 reduction",f"targets={target.tolist()} weights={None if w is None else w.tolist()} mode={mode}",res.tolist())
    leet=ROOT/"h1"/"aka"/NOW/"reference-projects/LeetCUDA"
    cpp=subprocess.check_output(["git","-C",str(leet),"show","a7d8838dd18acc923a55d5584c1a3d69b3e8888a:kernels/swizzle/hgemm_mma_swizzle.cu"]).decode().splitlines()
    orig="\n".join(cpp[291:302]);assert "return ((int(j / 8) ^ int(i / 4)) % 2) * 8;" in orig
    with tempfile.TemporaryDirectory(prefix="r16_scope_max2_",dir=D) as stage:
        stage=Path(stage);unit=stage/"probe.cu";exe=stage/"probe"
        unit.write_text("#include <cstdio>\n"+orig+"\nint main() { for(int i=0;i<16;++i) std::printf(\"%d %d %d\\n\",i,swizzle_A_j(i,0),swizzle_A_j(i,8)); }\n")
        subprocess.run(["nvcc","-std=c++17",str(unit),"-o",str(exe)],cwd=stage,check=True,capture_output=True)
        output=subprocess.check_output([str(exe)]).decode().splitlines();assert len(output)==16
        for i,line in enumerate(output):
            got=list(map(int,line.split()));assert got==[i,8*((i//4)%2),8*((i//4+1)%2)]
            note("C-swizzle","nvcc 编译固定 __host__ 原函数，宿主执行两组起点",f"row={i} j=0,8",got[1:])
    note("C-swizzle","作者另表秒数重算比值","RTX 3080 Laptop 4096³ W=1 R=10",0.00392888/0.00234496)
    for b in [0,1,2,3]:
        words = [b*t+256 for t in range(32)]
        note("C-sector","枚举 32 个 lane，各取一个 FP32，32 B sector",f"blockIdx={b}, blockDim=256",len(set(x//8 for x in words)))
    for name,stride in [("SoA",1),("AoS Point3D.x",3)]:
        note("C-AoS","对齐起点，32 lane 各取 4 B",f"{name} stride_words={stride}",len({(i*stride)//8 for i in range(32)}))
    for stride in (0,2,32,33):
        banks=Counter((lane*stride)%32 for lane in range(32))
        note("C-bank","32 banks×4 B，单次 warp 标量读",f"stride_words={stride}",f"banks={len(banks)} distinct_words/bank={1 if stride==0 else max(banks.values())} row_start_mod16={[(r*stride*4)%16 for r in range(4)]}")
    for h,w,k,tile in [(64,64,64,16),(128,64,64,16)]:
        no_reuse=h*w*k*2
        tiled=(h//tile)*(w//tile)*(k//tile)*2*tile*tile
        note("C-tiling","方形 tile，整除并只计显式 A/B 元素",f"H,W,K,S={h,w,k,tile}",f"without={no_reuse},tiled={tiled},output_writes={h*w},factor={no_reuse/tiled}")
    for values in [(math.log(2),math.log(2),math.log(4),0.)]:
        ma,mb=max(values[:2]),max(values[2:])
        sa=sum(math.exp(v-ma) for v in values[:2]);sb=sum(math.exp(v-mb) for v in values[2:])
        m=max(ma,mb);den=sa*math.exp(ma-m)+sb*math.exp(mb-m)
        note("Q-softmax-merge","分两段归约并核 PyTorch CPU",f"logits=ln(2,2,4,1); local denominators={sa},{sb}",f"merged={den}; probs={torch.softmax(torch.tensor(values,dtype=torch.float64),0).tolist()}")
    x=torch.tensor([math.log(8),0.,math.log(4),math.log(2)],dtype=torch.float64,requires_grad=True)
    values,inds=x.topk(2); probs=values.softmax(0); (probs*torch.tensor([2.,-1.],dtype=torch.float64)).sum().backward()
    note("Q-topk-output","答案按实际选中值计算，CPU reference 梯度", "x=ln(8,1,4,2), k=2, upstream=(2,-1)",f"indices={inds.tolist()} selected_prob={probs.tolist()} grad={x.grad.tolist()}")
    for u,f,clock,tca in [(9.66,1965,1965,9.6),(46.63,1939,1965,50.),(58.50,1586,1965,74.25)]:
        note("H-B200-clock","同一行原数独立复算",f"nominal_MFU={u}; observedMHz={f}; referenceMHz={clock}; TCA={tca}",f"per_clock={u*clock/f:.5f}%; printed_equation={u*f/clock:.5f}%; TCA-minus-per_clock={tca-u*clock/f:.4f}pp")
    for name,data in [("E2E",(8681,6360)),("isolated_prefill",(0.306,0.075)),("loaded_vs_idle",(16289,6360))]:
        a,b=data;note("H-Orin","同一历史表换算",f"{name}: a,b={a},{b}",f"a/b={a/b:.6f}; (a-b)/a={(a-b)/a:.6f}; (a-b)/b={(a-b)/b:.6f}")
    note("H-Orin-time","逐步计时分母和差", "97.2 ms wall; 29.7 ms kernel; 64 steps",f"residual={(97.2-29.7):.1f} ms, residual/wall={(97.2-29.7)/97.2:.6f}, repeated={64*(97.2-29.7):.1f} ms")
    note("H-Orin-traffic","十进制 GB/s 同一作者算式", "4.3GB; 168GB/s; 25.7ms measured",f"lower_bound={4.3/168*1000:.5f}ms; implied={4.3/.0257:.5f}GB/s; implied/reference={4.3/.0257/168:.6f}")
    for a,b in [(0x3f800000,0x3f800001),(0x3f800000,0x3f800040)]:
        vals=[(a & ~63) | (63 & ~0), (b & ~63) | (63 & ~1)]
        winner=max(range(2),key=lambda i:struct.unpack("f",struct.pack("I",vals[i]))[0])
        v=vals[winner]
        note("Q-topk-lowbits","依固定源码逐位演算；N=64 正有限 FP32，余列=0",f"bits[0:2]={hex(a)},{hex(b)}",f"winner={winner}, cleaned={hex(v & ~63)}, index={(~(v & 63)) & 63}")
    for arg, rc in [(["--communicator-num-peers","4"],1),(["--communicator","tcp","--communicator-tcp-num-peers","4"],0),(["--communicator","shmem"],1),(["--communicator-shmem-num-peers","2"],1)]:
        trial=subprocess.run(["ncu",*arg,"--version"],capture_output=True,text=True)
        assert trial.returncode==rc
        lines=(trial.stdout+trial.stderr).strip().splitlines()
        note("P-communicator","安装的 2025.4.1.0 CLI 实际参数解析；无采集", " ".join(arg),f"exit={rc} {lines[-1]}")
    for mode,counts,cycles in [("HMMA",8388608,67108864),("UTCHMMA",65536,16777216)]:
        note("H-B200-active","同一汇总数归一",f"{mode} counts={counts} TC_active={cycles} F=34359738368",f"F/instruction={34359738368/counts:.0f} F/active-cycle={34359738368/cycles:.0f}")
    for title,v in [('sweep',9/(3*4)),('spatial-tail',65/128)]:
        note("C-tile-waves","等时整块或固定几何的理论填充率",title,v)
    tool=subprocess.check_output(["ncu","--version"],text=True).strip().splitlines()[-1]
    helptext=subprocess.check_output(["ncu","--help"],text=True)
    start=helptext.index("--app-replay-match");end=helptext.index("--graph-profiling",start)
    for word in ["grid/block size, context id and stream id","exact order","without strict ordering","Unmatched kernels"]:
        assert word in helptext[start:end]
    note("P-replay","安装的 ncu --help 固定版本",tool,"name/grid/all；strict/balanced/relaxed；默认 grid/balanced")
    vendor_docs=Path("/opt/nvidia/nsight-compute/2025.4.1/docs")
    identities=[]
    for fact,doc,fragment,a,b,expected in [
        ("P-communicator","NsightComputeCli","launch",886,912,"communicator-tcp-num-peers"),
        ("P-replay","NsightComputeCli","profile",1148,1186,"app-replay-match"),
        ("P-sectors","ProfilingGuide","quantities",1435,1462,"Aligned 32 byte-chunk"),
    ]:
        html=(vendor_docs/doc/"index.html").read_bytes(); text=html.decode().splitlines(); section="\n".join(text[a-1:b])
        assert expected in section and ('id="'+fragment+'"') in html.decode()
        identities.append((fact,tool,doc,a,b,hashlib.sha256(html).hexdigest(),hashlib.sha256(section.encode()).hexdigest(),f"https://docs.nvidia.com/nsight-compute/2025.4/{doc}/index.html#{fragment}"))
    put("vendor_origins.tsv","fact installed_version document first last installed_html_sha256 section_sha256 vendor_link",identities)
    report_root=ROOT/"h3/Antoniomv7/gb300-microbench/b6d72b970142dbed778212e25b1e73cb0abf3a38/runs/study-20261021T202311Z"
    sys.path.insert(0,"/opt/nvidia/nsight-compute/2025.4.1/extras/python")
    import ncu_report as nr
    sources={r["member"]:r["sha256"] for r in rows("r15_b_release_reports.tsv")}
    rechecked=[]
    for part in ["gemm-profile-hot/01_4096x4096x4096_persistent_2cta_256x256","gemm-profile-hot/06_32768x512x4096_persistent_2cta","campaign-2/ncu/03_ldgsts_s4_bif32"]:
        f=report_root/(part+".ncu-rep")
        digest=hashlib.sha256(f.read_bytes()).hexdigest()
        assert sources[f.relative_to(report_root).as_posix()]==digest
        ctx=nr.load_report(str(f)); r=ctx.range_by_idx(0);action=r.action_by_idx(0)
        for k in ["device__attribute_display_name","gpu__time_duration.sum","dram__bytes_read.sum","dram__bytes_write.sum","launch__block_dim_x","launch__occupancy_per_register_count"]:
            if k not in action.metric_names():
                continue
            metric=action[k]; ids=metric.correlation_ids() if metric.has_correlation_ids() else None
            first=[] if ids is None else [ids.value(i) for i in range(min(3,metric.num_instances()))]
            rechecked.append((f.relative_to(report_root).as_posix(),digest,tool,ctx.num_ranges(),r.num_actions(),0,0,action.name(),k,metric.value(),metric.unit(),metric.num_instances(),metric.has_correlation_ids(),",".join(map(str,first))))
    put("report_api.tsv","member sha256 reader_version ranges actions_in_range range_idx action_idx kernel metric value unit instances has_correlation_ids first_up_to_3_ids",rechecked)
    put("probes.tsv","fact method input result",observations)
    print(len(observations),"probe rows;",len(rechecked),"report fields")


if __name__ == "__main__":
    main()
