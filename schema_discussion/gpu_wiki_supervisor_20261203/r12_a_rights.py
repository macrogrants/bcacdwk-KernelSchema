"""按固定项目树、具体资产与现有受众核对用途。只写证据定位、哈希与结论。"""
import base64
import re
from concurrent.futures import ThreadPoolExecutor
from r12_a_common import *

def main():
    old=dict(table("r09_b_external_recheck.tsv"))
    checks=table("r09_a_candidates.tsv")
    def candidate(entry):
        i,r=entry;n=int(r["R7_ordinal"]);prev=old[i];u=prev["checked_fixed_endpoint"]
        if n==5:
            p=Path("/opt/nvidia/nsight-compute/2025.4.1/LICENSE");b=p.read_bytes()
            return [n,r["candidate"],str(p),digest(b),"安装软件的许可，与研究报告数据权分开",r["rights_and_retention"],r["R9_disposition"]]
        j=json.loads(fetch(u))
        if "/git/trees/" in u:
            assert not j["truncated"] and j["sha"]==prev["version_or_updated_at"]
            files=[x["path"] for x in j["tree"] if x["type"]=="blob"]
            cand=[p for p in files if re.search(r"(^|/)([^/]*licen[sc]e[^/]*|copying(?:\.[^/]*)?|third.party.notices?[^/]*)$",p,re.I)]
            root=[p for p in cand if "/" not in p]
            fingerprint=digest("\n".join(sorted(cand)).encode())
            status="固定树共 "+str(len(files))+" blobs；根级许可/声明 "+(", ".join(sorted(root)) or "未列")
            if n in [7,8]:
                assert not root
                prefix="b300/" if n==7 else "nvidia_b300/"
                status+="；目标子树祖先及子树文件无适用许可文件" if not any(p.startswith(prefix) for p in cand) else "；单文件例外按局部范围"
        else:
            body=j.get("body") or "";fingerprint=digest(body.encode())
            same=fingerprint==prev["count_or_body_hash"]
            status="PR/issue 正文与冻结摘要"+("相同" if same else "已改变，旧事实按已存冻结摘要")+"；根仓代码许可不转授附件和作者本机文件"
        return [n,r["candidate"],u,fingerprint,status,r["rights_and_retention"],r["R9_disposition"]]
    with ThreadPoolExecutor(6) as ex:
        rows=list(ex.map(candidate,checks))
    nvrev="82fc4e8c6afa0babb8687793678f615b3b8d793e"
    for filename in ["LICENSE","Licenses.txt","testcase.h","testcases.cpp","kernels.cu","json_output.cpp"]:
        u="https://api.github.com/repos/NVIDIA/nvbandwidth/contents/"+filename+"?ref="+nvrev
        j=json.loads(fetch(u));b=base64.b64decode(j["content"]);s=b.decode()
        if filename in ("LICENSE","Licenses.txt"):state="Apache-2.0 或第三方分项声明"
        else:
            listed=[r for _,r in table("r08_b_nv_tool.tsv") if r["source"]==filename]
            assert listed and len({r["git_blob"] for r in listed})==1 and listed[0]["git_blob"]==j["sha"]
            state="原实现 "+", ".join(r["first"]+"-"+r["last"] for r in listed)+"；指针方向或计时/分母"
        rows.append(["nvbandwidth",filename,u,digest(b),state,"Apache-2.0，第三方按 Licenses.txt；gpu004 的数据另记","固定原文件复读"])
    flash=table("r08_b_flash_missing.tsv"); names={r["publisher_filename"] for _,r in flash}
    revisions=flash[0][1]["three_tree_revisions"].split("|")
    for rev in revisions:
        u="https://api.github.com/repos/junyimei/FlashKDA/git/trees/"+rev+"?recursive=1"
        j=json.loads(fetch(u)); assert not j["truncated"] and j["sha"]==rev
        files={x["path"] for x in j["tree"] if x["type"]=="blob"}
        assert not names.intersection({Path(p).name for p in files})
        rows.append(["FlashKDA",rev,u,digest("\n".join(sorted(files)).encode()),"6 个具名输入均未在该树发布；"+str(len(files))+" blobs","MIT 的决策记录；未发布者的原文件需独立获得","缺原输入"])
    write("source_rights","ordinal asset checked_locator digest result release_rule disposition",rows)
if __name__=="__main__":
    main()
