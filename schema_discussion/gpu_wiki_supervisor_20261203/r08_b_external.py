"""Resolve versioned public chapters, the targeted FlashKDA record and rights boundaries."""
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError
from bs4 import BeautifulSoup
from r07_b_fetch import DEST, request, remote, table
from r08_b_fetch import asset, tree
from r08_b_reports import compact
from r08_b_study import leaves

FP=("junyimei/FlashKDA","ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0")
NV=("NVIDIA/nvbandwidth","82fc4e8c6afa0babb8687793678f615b3b8d793e")
ARCH="https://archive.docs.nvidia.com/nsight-compute/2025.4/"
CHAPTER={
"ProfilingGuide":{"metrics-overview":"吞吐指标取组成计数器百分比的最大值，区分 burst 与 sustained 峰值。","metrics-entities":"counter 按实例 sum/avg/min/max；每秒速率、active/elapsed 归一各有单位和时间窗。","metrics-naming-conventions":"识别计数所在硬件单元、流水级、方向、类型、roll-up 与 submetric。","cycle-metrics":"区分各硬件单元的时钟域及 active、elapsed 周期。","kernel-replay":"工具可重复运行同一 kernel，并在需要时保存、还原相关内存。","application-replay":"多 pass 时整个应用重新运行，需有可重现的 kernel、GPU 和 stream 匹配。","clock-control":"控制时钟会改变测量环境，none 留给目标工作负载和驱动。","cache-control":"flush 策略影响各 pass 的初始缓存内容，none 下应复核进入目标 launch 前的访问。","multi-pass-data-collection":"跨 pass 的比率可能受运行间差异影响；本批可以从每个 raw 的 replayer_passes 实查。","launch-metrics":"registers_per_thread 与 shared_mem_per_block_allocated 依所属 launch 的配置取值。","occupancy-metrics":"maximum_warps_per_active_cycle_pct 是资源限制下的 theoretical occupancy。","profiler-metrics":"replayer_passes 保留该结果的 profiling pass 数。"},
"NsightComputeCli":{"profile-import":"--import 可以过滤、读取离线报告。","output-pages":"session 给采集环境，raw 给选中 launch 的计数。","metrics-and-units":"指标名及单位须随值核对。","profile":"查询芯片可用的基名和 suffix，明确采集和过滤选项。","console-output":"同作者使用 base、print-fp、function 名显示，才能逐字符比同一 CSV。"},
"ReleaseNotes":{"updates-in-2025-4":"2025.4 发布条目与原采集器 2025.4.0.0 的位置。","updates-in-2025-4-1":"2025.4.1 增量与修复，报告导入器为这一小版本。"}}
def docs(which):
    url=ARCH+which+"/index.html";raw=request(url);s=BeautifulSoup(raw,"html.parser")
    ans=[]
    assert "2025.4.1" in s.get_text(" ",strip=True)
    for id,note in CHAPTER[which].items():
        section=s.find(id=id);assert section and section.name=="section"
        h=section.find(["h1","h2","h3","h4","h5","h6"])
        ans.append([which,url+"#"+id,h.get_text(" ",strip=True).replace("","").strip(),hashlib.sha256(raw).hexdigest(),note,"NVIDIA 文档定位与自写说明；正文未存档"])
    return ans

def main():
    with ThreadPoolExecutor(max_workers=3) as pool:docsrows=sum(pool.map(docs,CHAPTER),[])
    table("r08_b_official.tsv",["manual","versioned_anchor","section_title","page_sha256","self_authored_scope","rights"],docsrows)
    fixed="docs/cfbi-decode-decision-record.json";ident="docs/cfbi-single-launch-table.json"
    # The suite is mixed-device; only the target record and ID joint are used.
    with ThreadPoolExecutor(max_workers=3) as pool:
        assets=list(pool.map(asset,[(FP,f) for f in ["LICENSE",fixed,ident]]))
    table("r08_b_flash_assets.tsv",["repo","commit","path","git_blob","sha256","bytes","local_relative_to_h3","project_license"],assets)
    root=DEST/FP[0]/FP[1];d=json.loads((root/fixed).read_bytes());md=json.loads((root/ident).read_bytes())["meta"]["devices"]["b300"]; assert md["cc"]=="10.3" and md["gpu"]=="NVIDIA B300 SXM6 AC"
    assert (root/"LICENSE").read_text().startswith("MIT License")
    revisions=[FP[1],d["meta"]["profile_commit"],d["meta"]["recorded_on"]]
    ts=[tree((FP[0],c)) for c in revisions]; names=[set(p.split("/")[-1] for p in t) for t in ts]
    refs=[]; coords=[]
    for i,x in enumerate(d["inputs"]["ncu"]):
        if "b300" not in x["name"]:continue
        assert all(x["name"] not in n for n in names)
        refs.append([fixed,f"/inputs/ncu/{i}",x["name"],x["sha256"],"|".join(revisions),"three recursive trees checked; named JSON absent; publisher reference only"])
    for sub,key in [("api_instances","b300"),("carveout","b300"),("launch","b300"),("production","b300"),("devices","sm_103a"),("compiled","sm_103a"),("configurations","sm_103a")]:
        obj=d["budget_table"][sub][key]; path=f"/budget_table/{sub}/{key}"
        for ptr,v in leaves(obj):
            coords.append([fixed,path+ptr,compact(v),sub, "B300 (sm_103a compiler values are static)" if key=="sm_103a" else "B300", "API occupancy" if sub=="api_instances" else "author "+sub])
    for i,x in enumerate(d["phase_profile"]["cells"]):
        if x["device"]=="b300":
            for ptr,v in leaves(x):coords.append([fixed,f"/phase_profile/cells/{i}"+ptr,compact(v),"phase profile; distinct instrumentation","B300","author phase summary; three processes per device; see meta.profile"])
    for ptr,v in leaves(md):coords.append([ident,"/meta/devices/b300"+ptr,compact(v),"device identity","B300","separately attributed versioned device record"])
    table("r08_b_flash_missing.tsv","record pointer publisher_filename publisher_sha256 three_tree_revisions checked_status".split(),refs)
    table("r08_b_flash_fields.tsv","source pointer value family device use".split(),coords)
    # Vendor nvbandwidth source is read in place; methodology statements below are independently phrased.
    evidence={"README.md":[(48,57,"memcpy buffer 以 MiB 表示；默认 median，另有 mean 开关。"),(261,268,"CE 通过 memcpy API；SM 路径使用 kernel，实际计费字节可按 block 和 SM 数截断。"),(288,297,"copy 测量以 CUDA events 计时并按 testSamples 重复。")],"nvbandwidth.cpp":[(218,224,"名字带 latency 时固定 2 MiB，其余用命令的 512 MiB 参数。")],"common.h":[(52,52,"latencyMemAccessCnt 固定为 1,000,000。")],"testcases.cpp":[(351,374,"peer 源和目标按 read/write access strategy 分配后落在 (srcDeviceId,peerDeviceId) 格。"),(1042,1052,"host-device latency 在每个 GPU 上逐个追 host buffer。"),(1055,1084,"P2P latency 每格以行 GPU 发出依赖 load，读列 GPU 上的 peer buffer；对角无每格读数。")],"memcpy.cpp":[(923,927,"doPtrChase 直接调用 latencyPtrChaseKernel；无 copy 样本统计层。")],"kernels.cu":[(255,265,"每个 launch 仅 targetBlock 执行依赖 load。"),(307,308,"grid 为 smCount，每个 block 一线程。"),(317,347,"按 targetBlock 累加 CUDA-event 秒数，乘 1e9 后除 nominal 1,000,000；此路径不读取 testSamples。")]}
    evidence["testcase.h"]=[(64,83,"host/device 的 src、dst 由 H2D/D2H strategy 选择，原输出箭头与 payload 同向。"),(108,124,"P2P read 的源为列侧 peer、目的为行侧设备，write 的源为行、目的为列；两者优选行侧上下文。"),(159,173,"普通缓冲 pair 的第一项在 srcDeviceId，第二项在 peerDeviceId，接入同一 access strategy。")]
    evidence["testcases.cpp"].append((309,334,"帮助的 read 说明从 peer 复制到 target，输出标签却用行→列；write 的帮助、输出箭头也分别为相反方向。"))
    evidence["json_output.cpp"]=[(74,94,"JSON 用 currentDevice 作为行、peer 作为列，按该顺序写出 matrix 和原文字标签。")]
    evidence["memcpy.cpp"] += [(353,359,"doMemcpy 的第一个形参是源缓冲，第二个形参是目的缓冲。"),(917,926,"latency 遍历的 SM 数来自 device 0 的 multiProcessorCount。")]
    evidence["testcase.cpp"]=[(118,137,"按 strideLen 在 2 MiB 固定数组中建立依赖链，端点分别用设备或主机地址。")]
    out=[]
    for file,spec in evidence.items():
        raw,h=remote(NV,file); n=len(raw.decode().splitlines())
        for first,last,note in spec:
            assert 0<first<=last<=n
            out.append([file,first,last,h,f"https://github.com/{NV[0]}/blob/{NV[1]}/{file}#L{first}",note,"自写方法＋固定行定位"])
    table("r08_b_nv_tool.tsv","source first last git_blob url method rights".split(),out)
    print(len(docsrows),len(refs),len(coords),len(out))
if __name__=="__main__":main()
