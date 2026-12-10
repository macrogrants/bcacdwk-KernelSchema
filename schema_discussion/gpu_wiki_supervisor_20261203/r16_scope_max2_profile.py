"""Independently join every residual Profile selector to a fixed source; retain scope axes."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import subprocess
from r16_scope_max2_migration import NOW, OLD, compact, git, put, rows, sha
from r16_scope_max2_facts import H1ROOT, LOCK

DASHBOARD = 465


def dashboard(tool, raw):
    obj = json.loads(raw)
    ls=raw.splitlines()
    selections=[]
    def walk(panels, pointer="/panels"):
        for i, p in enumerate(panels):
            sub=f"{pointer}/{i}"
            for j, t in enumerate(p.get("targets", [])):
                expr=t.get("expr", "")
                if not expr:
                    continue
                escaped=json.dumps(expr,ensure_ascii=False)
                locs=[n for n,l in enumerate(ls,1) if escaped in l]
                assert len(locs)==1,(sub,expr,locs)
                groups=re.search(r'avg by\(([^)]+)\)',expr).group(1)
                selections.append((tool["revision"],tool["blob"],p["id"],p["title"],sub+f"/targets/{j}/expr",locs[0],expr,groups,obj["schemaVersion"]))
            walk(p.get("panels", []),sub+"/panels")
    walk(obj["panels"])
    put("inspector_panels.tsv","commit dashboard_blob panel_id title json_pointer source_line actual_promql group_by dashboard_schema_version",selections)
    return selections


def main():
    ledger = list(rows("r16_b_profile_review.tsv"))
    pending = [z for z in ledger if z["state"]=="pending"]
    deps={name:dict(enumerate(rows(name),2)) for name in {x["table"] for x in pending}}
    old={(z["path"],z["start"],z["end"]):z for z in rows("r16_b_old_dispositions.tsv.gz")}
    rec={z["record"]:z for z in rows("r15_b_release_851.tsv.gz")}
    replay={z["history_id"]:z for z in rows("r16_scope_max2_851.tsv.gz")}
    candidates=defaultdict(list)
    for z in rows("r16_scope_max2_fact_positions.tsv.gz"):
        if z["axis"]=="old":candidates[z["physical_member"]].append(z["fact"])
    bindings={n: (state,msg,answers) for n,state,msg,answers in [
        (57,"来源角色","所选 NCU 行仅接受命令行 profiler 选择值；实际采集、时窗和结果回调度端。",""),
        (60,"来源角色","所选 NCU 行只规定请求解析允许的 profiler 名称；生产报告来自具体调用。",""),
        (89,"来源角色","schema 对象以尖括号指示填写工具、证据摘要、结论；是模板输入，不含一次生产采集。",""),
        (91,"来源角色","包装 format_summary 与 main 选用 CSV_LOCALIZE_BY_SYMPTOM，规则实现来自同一 classify_ncu 原模块；保留这个别名差异。",""),
        (94,"来源角色","所选行说明导出发生在 worker；生产时窗或本地解码数据不能由该注释建立。",""),
        (217,"旧作者比较线索","TileLang 排除作五栈实现；该作者单句提到 Nsight Compute 的相对比较，原字段与生产报告缺失。",""),
        (218,"来源角色","会议 Q&A 举 NCU stall 为例讨论 Proton；所选原句无报告或确定采集合同。",""),
        (222,"来源角色","固定副本的 Q&A 与 218 同 Git object/同一行；无该工具的独立采集，父锁分别保留。",""),
        (77,"具名技术内容可写","读取实际源代码的 collect，区分 SASS 单实例、可加源码行、无 PC 关联与不可加 rollup。","P-axes"),
        (74,"局部已核，其他原义保留","correlation_pcs 与 is_additive 分别检验；ncu_utils 的其他 helper 和选题另判。","P-axes"),
        (141,"具名技术内容可写","读者可复核实际 CC8.9 的四段计数、两种 grid 和下一节具名 Laptop 的独立窗；输出文本无生产版本。","P-LDSM"),
        (149,"具名技术内容可写","KDA decode 的 --ncu 改两个计数；计时 helper 把 setup 放到 start 外。","P-cula"),
        (146,"具名技术内容可写","intracard_cp 在 NCU/sanitizer 的默认 1/1 环中一对事件围起 n_iters。","P-cula"),
        (201,"具名技术内容可写","NCU 分支一次调用、同步并返回占位值；外层在 --ncu 跳过结果汇总。","P-ssu"),
        (202,"具名技术内容可写","SOL 分支同样一次调用；原 kernel、参数和 MTP 文件独立。","P-ssu"),
        (198,"局部已核，其他原义保留","checkpointing_ssu 的 --profile 包围参数遍历；区分 profiler API 开始位置与一次 action。","P-ssu"),
        (DASHBOARD,"具名技术内容可写","从 JSON 各 targets 的实际 PromQL 重建按节点数、操作、消息大小和 rank 分组；Grafana schema 42 不是捕获版本。","P-inspector"),
    ]}
    hist=Counter();res=[]; allpanels=[]
    for z in pending:
        t=z["table"];n=int(z["physical"]);x=deps[t][n]
        primary=state=role=loc=path=bl=parent=commit=why=fact=rights=""
        if "history_sections" in t:
            p=x["old_path"];a,b=x["start"],x["end"];v=old[p,a,b]
            bl=x["blob"];commit=OLD;parent="AKA 旧章";path=p;loc=f"{a}-{b}";state=v["status"]
            assert git('rev-parse',OLD+':'+path).decode().strip()==bl
            lines=git('cat-file','blob',bl).decode().splitlines()
            assert sha('\n'.join(lines[int(a)-1:int(b)]))[:16]==v["digest"]
            r13=v["r13_line"];fact=",".join(sorted(set(candidates[r13])))
            primary="old:"+r13
            if state.startswith("原范围"):
                role="工具轴须独立判"
                why="原处置依据为编程或来源边界；另核本原段的独立工具方法、权源和报告版本。"
            elif state.startswith("②"):
                role="须复核该来源角色是否覆盖工具问题";why=v['reason']
            else:
                role="具名技术内容待复读";why="从固定小节回读原设备、条件、生产工具版本和可复算原字段。"
            if any(f in (fact or '').split(',') for f in ['P-replay','P-communicator','P-sectors','H-B200-active','H-B200-clock','H-Orin-time','H-Orin-e2e','H-Orin-traffic','H-Orin-window']):
                role="已给候选答案，核逐行余义";why="候选事实与原坐标相交；表头或整段其他字段依然单判。"
            if "H-ROC-eligibility" in fact:
                why+=" 原章明确 headers 与共享库有不同权利，未发现原生产报告。"
            rights='AKA 旧章/嵌入上游各按原件；优先自写规则，第三方表值、代码与报告另核'
            hist[state]+=1
        elif "history_records" in t:
            rz=rec[x["id"]];h=rz["history_id"];rx=replay[h]
            assert rx['record_blob']==x['record_blob']==rz['record_blob']
            primary=h;parent="AKA 迁移记录";commit=x['old_revision'];path=x['old_path'];bl=x['old_blob'];loc=rz['original_interval'] or 'gitlink/合成'
            state=rx['replay'];role="记录生成来源已核，工具归属单判"
            why="记录主题/编程范围不能关闭工具投影；若是获准工具事实，需其确切旧段或固定工具及版本。"
            rights='不复制未知权利原件；看 851 表记录身份/原章权源'
        else:
            idx=n;parent=x['repo'];commit=x['revision'];bl=x['blob'];path=x['path'];assert LOCK[parent]==commit
            args=['git','-C',str(H1ROOT/parent)]
            assert subprocess.check_output(args+['rev-parse',commit+':'+path]).decode().strip()==bl
            binary=subprocess.check_output(args+['cat-file','blob',bl]);lines=binary.decode().splitlines()
            ls=[int(part) for part in x['matching_lines'].split(',') if part]; assert all(1<=i<=len(lines) for i in ls)
            loc=x['matching_lines'] or f"1-{len(lines)}(full object)"
            rights=x['file_license']+' @ '+x['license_source']
            if idx==DASHBOARD:allpanels=dashboard(x,binary.decode())
            if idx in bindings:
                role,why,fact=bindings[idx]
                if idx in (57,60):
                    assert len(ls)==1 and 'choices=("ncu", "nsys", "rocprofv3", "acu")' in lines[ls[0]-1]
                if idx==89:assert json.loads(binary).get("profile_evidence",{}).get("tool_used","").startswith("<")
                if idx==91:assert 'CSV_LOCALIZE_BY_SYMPTOM' in binary.decode() and 'return _main(localize_by_symptom=LOCALIZE_BY_SYMPTOM)' in binary.decode()
                if idx==94:assert len(ls)==1 and "never decoded using local ncu_report" in lines[ls[0]-1]
                if idx in (218,222):assert bl=="715f3dfbd410a6e399d9867274293ff0127be8bc" and ls==[73]
            else:
                role="原工具源码已定位，逐模式语义仍待处理"
                why="已核固定 blob 及完整选题命中行；不同 warmup、模板计数、启动方式和生产报告分别对齐。"
        res.append((z['selector'],t,n,parent,commit,path,bl,loc,primary,state,role,fact,why,rights))
    put('profile_661.tsv.gz','selector table physical parent commit path blob intervals old_or_record_id other_axis_state reviewed_state candidate_questions reason rights',res)
    print('profile',len(res),Counter(x[10] for x in res),'prior history',hist,'queries',len(allpanels))

if __name__=='__main__':
    main()
