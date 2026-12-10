"""从原发布地址复读版本化章节、同驱动产品表和授权范围。原文件仅在内存。"""
import re
import os
import zipfile
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup
from r12_a_common import *

def html(data):
    return BeautifulSoup(data, "html.parser")

def norm(s):
    return " ".join(s.split())

def official():
    indexed = {r["source_id"]:r for _,r in table("r07_a_sources.tsv")}
    wanted = "hpdf dpdf brief mig620 migp620 intro pci device caps bblog cc hgx topo tensor ptx129 ptx ptx133".split()
    lookups = {k:indexed[k]["url"] for k in wanted}
    lookups["pci-exact"] = lookups["pci"].replace("580.95.05","580.105.08")
    lookups["ptx131"] = "https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html"
    data = {}
    with ThreadPoolExecutor(6) as pool:
        for k,b in zip(lookups,pool.map(fetch,lookups.values()),strict=True):
            data[k]=b
    out=[]
    parsed={}
    for k,b in data.items():
        url=lookups[k]; origin=indexed.get(k,{})
        version=origin.get("version_and_date", "580.105.08" if k=="pci-exact" else "CUDA 13.1.1/PTX 9.1")
        same=digest(b)==origin.get("sha256")
        part="same bytes" if same else "added fixed version" if k not in indexed else "live envelope; compare anchored passage"
        if k in {"hpdf","dpdf","brief"}:
            assert same
            s=subprocess.check_output(["pdftotext","-layout","-","-"],input=b).decode()
            if k=="hpdf":
                page=s.split("\f")[4];lines=page.splitlines()
                def has_row(label,left,right):
                    return any(label in line and left in line and right in line and line.index(left)<line.index(right) for line in lines)
                for triple in [("FP32","80 TFLOPS","75 TFLOPS"),("GPU Memory | Bandwidth","279 GB HBM3E | 8 TB/s","270 GB HBM3E | 7.7 TB/s"),
                               ("FP4 Tensor Core","20 PFLOPS | 15 PFLOPS","18 PFLOPS | 14 PFLOPS"),("FP16/BF16 Tensor Core","5 PFLOPS","4.5 PLFOPS"),
                               ("INT8 Tensor Core","330 TOPS","307 TOPS"),("Total FP4","1,440 PFLOPS | 1,080 PFLOPS","144 PFLOPS | 108 PFLOPS")]:
                    assert has_row(*triple),triple
                assert "Dense is ½ sparse" in page
                part+="; p5 separate GB300 NVL72 and HGX B300 columns and footnotes 1/2 checked"
            if k=="dpdf":assert all(q in s for q in ["2.1 TB total","14.5 kW","15.1 kW","144 PFLOPS | 108 PFLOPS"])
        elif k!="topo":
            soup=html(b);parsed[k]=soup
        out.append([k,version,url,digest(b),part,"NVIDIA 发布物；自写事实及章节，未镜像"])
    for _,r in table("r09_b_dynamic.tsv"):
        k=r["source_id"];a=r["original_anchor"].split("#")[-1]
        el=parsed[k].find(id=a) or parsed[k].find(attrs={"name":a})
        if el.name in ("a","span") and not el.get_text(" ",strip=True):el=el.parent
        h=digest(norm(el.get_text(" ",strip=True)).encode())
        assert h==r["R7_digest"],(k,a)
        out.append([r["fact"]+"-"+a,"冻结段落",r["original_anchor"],h,"same normalized passage, R7/R9 digest","NVIDIA 发布物；自写事实及章节"])
    # Do not export case PCI numerics, deployment identifiers or input/output.
    rr=case_csv()
    values=[]
    for col in ("gpu_pci_device_id","gpu_pci_ext_device_id","gpu_pci_sub_system_id"):
        j=rr[3].index("device__attribute_"+col)
        uniq={int(row[j]) for row in rr[5:10]}
        assert len(uniq)==1
        values.append(uniq.pop())
    packed,ext,sub=values
    for k in ["pci","pci-exact"]:
        matches={"packed_and_subsystem":set(),"ext_device_only":set(),"ext_and_subsystem":set(),"public_tuple":set()}
        for tr in parsed[k].find_all("tr"):
            cols=[e.get_text(" ",strip=True) for e in tr.find_all("td",recursive=False)]
            if len(cols)<2:continue
            ids=[int(w,16) for w in re.findall(r"\b[0-9a-fA-F]{4}\b",cols[1])]
            if ids[:1]==[ext]: matches["ext_device_only"].add(cols[0])
            if ids==[packed>>16,sub&65535,sub>>16] and packed&65535==0x10de:
                matches["packed_and_subsystem"].add(cols[0])
            if ids==[ext,sub&65535,sub>>16]:matches["ext_and_subsystem"].add(cols[0])
            if ids==[0x3182,0x10de,0x20e6]:matches["public_tuple"].add(cols[0])
        assert matches=={"packed_and_subsystem":{"NVIDIA L20"},"ext_device_only":{"NVIDIA B300 SXM6 AC"},
                         "ext_and_subsystem":set(),"public_tuple":{"NVIDIA B300 SXM6 AC"}},k
        out.append(["PCI-"+k,"5/5 original case 0 rows",lookups[k]+" Appendix A; "+PRIVATE+":"+CASE+"/performance/ncu/0.csv:4,6-10",
                    digest(data[k]),"公开产品名称级比较：packed+subsystem→NVIDIA L20；ext device 独比→NVIDIA B300 SXM6 AC；ext+私有 subsystem 无完整匹配；公开 Moral 三元组独立命中 SXM6 AC。",
                    "私有匹配结果只在原授权受众；正式公共稿仅公开厂商独立表、Moral 自己的板型及原案证据边界"])
    for k in ["ptx129","ptx131","ptx","ptx133"]:
        s=parsed[k]
        for anchor in ["tcgen05-kind-shapes","tcgen05-matrix-shape-target-isa-note","tcgen05-shared-memory-descriptor-target-isa-note"]:
            el=s.find(id=anchor); assert el,(k,anchor)
            txt=norm(el.get_text(" ",strip=True))
            if anchor.endswith("kind-shapes"):
                k96=[t for t in el.select("tr") if "96" in norm(t.get_text(" ",strip=True)) and "K" in t.get_text()]
                part=f"{len(k96)} rows containing K=96; CTA-group and M/N read with rowspans"
            else:part=norm(" ".join(p.get_text(" ",strip=True) for p in el.select("p")))[:450]
            out.append([k+"-"+anchor,k,lookups[k]+"#"+anchor,digest(txt.encode()),part if anchor.endswith("kind-shapes") else
                        "K96 / leading-dimension byte-address 条款列 sm_103a" if "sm_103a" in part else "见已核固定条款","NVIDIA PTX；自写目标条件，逐版分列"])
    write("official","id version locator sha256 result rights",out)

def licenses():
    out=[]
    for _,r in table("r09_b_rights.tsv"):
        p=Path(r["fixed_license_or_metadata_locator"])
        if not p.is_absolute() or not p.is_file():continue
        b=p.read_bytes();h=digest(b);assert h==r["sha256"]
        out.append([r["asset"],str(p),h,r["data_and_code_scope"],"固定原件 SHA256 相符"])
    for _,r in table("r08_a_dsl_distribution.tsv"):
        meta=json.loads(fetch(r["official_metadata"]))
        wheel=next(w for w in meta["urls"] if w["filename"]==r["wheel"])
        # Read from the configured package mirror, verified byte-for-byte with PyPI.
        public=wheel["url"]
        base=os.environ.get("PIP_INDEX_URL","https://pypi.org/simple").rstrip("/")+"/"+r["package"]+"/"
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(base,timeout=25) as listing:
            links=html(listing.read()).select("a[href]")
        selected=next((link["href"] for link in links if urllib.parse.unquote(link["href"].split("#",1)[0]).endswith(r["wheel"])),public)
        with opener.open(urllib.parse.urljoin(base,selected),timeout=30) as archive:
            b=archive.read()
        h=digest(b);assert h==r["verified_official_sha256"]
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            keys=[name for name in z.namelist() if name.endswith("/licenses/LICENSE")]
            assert len(keys)==1
            lic=z.read(keys[0]);text=lic.decode(errors="replace")
            assert "NVIDIA" in text and "License" in text
            out.append([r["package"]+" 4.4.0",wheel["url"]+"!/"+keys[0],digest(lic),"本发行包的 NVIDIA 许可仅随该包解释。C++ 头、作者报告和自写操作流程另查。","已核整包 SHA256 "+h+" 与包内正式 LICENSE 成员"])
    for _,r in table("r08_a_excerpt_licenses.tsv"):
        p=COL/"h3/nvidia/cutlass/e8ecfad75b44d1ad56264f5001d877e9e47fe080"/r["relative_to_h3_nvidia_cutlass_revision"]
        assert digest(p.read_bytes())==r["excerpt_sha256"]
        out.append(["CUTLASS C++ "+r["source_line_range"],r["fixed_url"],r["excerpt_sha256"],r["rights"],"该版 C++ 源段与包内 EULA 分列"])
    write("licenses","asset fixed_source sha256 permitted_use check",out)
if __name__=="__main__":
    official()
    licenses()
