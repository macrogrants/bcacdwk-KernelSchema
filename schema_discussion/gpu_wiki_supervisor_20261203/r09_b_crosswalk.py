"""冻结三批来源与可读主段之间的证据路径；所有主段均为 R13 待定拟址。"""
import csv
import hashlib
import re
from collections import Counter,defaultdict
from pathlib import Path
from r09_b_common import C,D,rows,dump,js

H='hardware/nvidia/B300_hardware_datasheet.md#'
P='programming/ptx/b300-blockscaled-mma.md#'
M='microbench/nvidia/B300/memory.md#'
W='microbench/nvidia/B300/warp-collectives.md#'
I='microbench/nvidia/B300/instructions.md#'
S='programming/sass/b300-blockscaled-mma.md#'
CU='programming/cuda-cpp/b300-mxfp4-gemm.md#'
DSL='programming/cute-dsl/b300-blockscaled-gemm.md#'
CT='programming/cute-cpp/b300-blockscaled-gemm-layout.md#'
PUB='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#'
CASE='profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#'
AUTH='b6d72b970142dbed778212e25b1e73cb0abf3a38'
RUN='5f6902c536a2d35183d2d2cbe0ec2561364f4884'
CYCLE='8cc965b1593e5e050b178bb62fbbdc9be0d184e8'
NAP='f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7'
FLASH='ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0'
CUT='e8ecfad75b44d1ad56264f5001d877e9e47fe080'
def sl(x):return re.sub('[^a-z0-9]+','-',x.lower()).strip('-')
def rlist(name):return list(rows(name))
def cols(sr,refs):return '|'.join(t+':'+str(i) for t,i in refs)
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def official_anchor(k):
    n=int(k[1:])
    if k[0]=='H':
        return H+('identity' if n in (1,2,3,22) else 'topology' if n in (19,20,21) else 'memory' if n in (13,14,15,16) else 'execution-limits' if n>=23 else 'architecture' if n in (17,18) else 'tensor-core')
    return {7:P+'mma-i8',8:W+'credux-max-f32',9:I+'packed-f32',10:P+'ashift',11:P+'ashift',12:P+'two-cta-lifecycle',13:P+'two-cta-lifecycle',14:P+'f8f6f4-accumulator',15:P+'tmem-readback',16:P+'scale-vector',17:P+'operand-forms',18:M+'tma',19:M+'multicast',20:M+'cluster-store',21:CU+'tensor-map',22:CU+'build-target',23:CU+'example-89',24:DSL+'release-support',25:DSL+'input-contract',26:CU+'reference-check',27:P+'scale-vector',28:P+'two-cta-lifecycle'}.get(n,P+'build-target')
def targets():
    names=['r06_a_r7.tsv','r07_a_gap_matrix.tsv','r07_b_gaps.tsv','r08_a_gap_matrix.tsv','r08_b_gaps.tsv']
    tabs=[{next(iter(r.values())):(i,r) for i,r in rows(n)} for n in names]
    assert len(tabs[0])==14 and all(t.keys()==tabs[0].keys() for t in tabs)
    dests=[H+'identity',H+'tensor-core',H+'memory',P+'build-target',P+'ashift',P+'two-cta-lifecycle',P+'f8f6f4-accumulator',M+'multicast',I+'timing-windows',W+'credux-max-f32',H+'execution-limits',M+'pointer-chase',CU+'input-contract',CASE+'launch']
    rr=[]
    for (key,_),anchor in zip(tabs[0].items(),dests,strict=True):
        (ia,a),(ib,b),(ic,c),(id_,d),(ie,e)=[t[key] for t in tabs]
        rr.append([key,a['exact_local_basis'],a['question'],anchor,b['R7A_facts'],d['R8_evidence'],e['B_or_cross_evidence'],
                   d['boundary_and_H4_action'],e['R9_boundary'],' | '.join(f'{n}:{t[key][0]}' for n,t in zip(names,tabs))])
    dump('r09_b_gaps.tsv','question_group frozen_local_basis question proposed_anchor R7A R8A R8B H4A_bound H4B_bound evidence_rows',rr)

def main():
    targets()
    sources=[];facts=[];rights={};h3=C/'h3'
    published={};cred={}
    def register(k,name,version,origin,status,scope,support,limits,auth,rights_at,retained,route,cross):
        sources.append([k,name,version,origin,status,scope,support,limits,auth,rights_at,retained,route,cross])
        rights[k]=auth
    def fact(k,id,summary,conditions,loc,how,route,reference):
        facts.append([k,id,summary,conditions,loc,how,route,reference])
    for n,r in rows('r07_a_sources.tsv'):
        key=r['source_id']; s='NV.'+key; a=rlist('r07_a_archives.tsv')
        loc=[x for _,x in a if x['permalink']==r['url']]
        ref=[(table,i,x) for table in ['r07_a_hardware.tsv','r07_a_programming.tsv'] for i,x in rows(table) if x['source_id']==key]
        anchors=list(dict.fromkeys(official_anchor(x['fact_id']) for _,_,x in ref))
        materials=(' | '.join(x['fact_id'] for _,_,x in ref) if ref else 'NCU 移植到 Python 的纯占用率计算接口；模型输入输出规格')
        source_notice=r['url']+'（同一出版物 Notices / 版权栏）'
        retained='原件未归档；上述版本、章节及 SHA256 见 r07_a_sources.tsv'
        if loc:
            retained=loc[0]['local_path'];source_notice=str(h3/'nvidia/cutlass'/loc[0]['commit']/'LICENSE.txt')+' + '+retained+' 文件头'
        if key.startswith('occ_'):
            retained='原安装 '+r['url'];source_notice='/opt/nvidia/nsight-compute/2025.4.1/LICENSE'
        if key.startswith('nvcc') or key=='cudart':
            source_notice='https://docs.nvidia.com/cuda/eula/index.html ; '+r['url']+'（固定分发件）'
        if key in ['cut420','cut440']:source_notice='固定 GitHub release；代码与正文分开，示例许可见 NV.cpp/NV.dsl'
        register(s,r['title'],r['version_and_date'],r['url'],'实取版本、章节或工具',r['exact_section'],materials,
                 '原厂、软件模型、目标或静态支持；具体部署用具名机器/编译证据',r['rights'],source_notice,retained,' | '.join(anchors) or H+'occupancy-model',f'r07_a_sources.tsv:{n}; r09_b_official_recheck.tsv:{n}')
        for t,i,x in ref:
            k=x['fact_id']
            fact(s,k,x.get('value_and_conditions',x.get('versioned_finding')),x.get('limit',x.get('boundary')),
                 x['locator'],x['evidence_class'],official_anchor(k),f'{t}:{i}')
    candidates=rlist('r07_b_candidates.tsv')
    dests=[PUB+'one-launch',M+'p2p-matrix',M+'p2p-matrix',I+'timing-windows',PUB+'metrics',W+'credux-max-f32',P+'scale-vector',M+'pointer-chase',M+'p2p-matrix',PUB+'metrics',CASE+'missing-metrics',CASE+'missing-metrics',W+'credux-max-f32',I+'timing-windows',P+'mma-i8',H+'effective-clock',CASE+'missing-metrics',H+'topology',CASE+'missing-metrics']
    statuses=['实取原始作者包/二进制/代码','实取作者测量与条件','实取工具方法','实取配置、登记、条件及特定作者行','实取版本化指标含义/离线查询','合并 H1 同 blob','权利未明，限定位','权利未明，限定位','权利未明，限定位','权利与 collector 未定，限定位','实验决策实取，6 个底层对象未取得','仅讨论表；报告不可得','目标冲突排除','仅支持声明；B300 实测未得','代码与数据分权；真机未得','机器配置旁证，仅定位','讨论截图线索；缺同报告','DCGM 验证表，未提供链路矩阵','发布仅本机路径，原报告不可得']
    r8src={r['source']:(i,r) for i,r in rows('r08_b_sources.tsv')}
    project=[f'Antoniomv7/gb300-microbench/{AUTH}',f'gpu004/napkin-math-gpu/{NAP}','',f'CycleScope-project/CycleScope/{CYCLE}','','','','','','',f'junyimei/FlashKDA/{FLASH}','','','','','','','','']
    for ix,((n,r),anchor,state,base) in enumerate(zip(candidates,dests,statuses,project,strict=True),1):
        k='E'+str(ix).zfill(2); name=r['candidate'];i,x=r8src[name];u=x['fixed_origin']; right=x['rights']
        retain='原件未在 H3 留存，按固定 URL 定位'; notice='固定来源的权利/缺项核查见 r09_b_external_recheck.tsv:'+str(n)
        if base:
            root=h3/base;retain=str(root);notice=str(root/'LICENSE')
            assert (root/'LICENSE').is_file()
            if ix==1:notice+='；发布 README:124；data/README 固定采集修订，采集源码同版 LICENSE='+str(root.parent/RUN/'LICENSE')
            if ix==4:notice+=' + '+str(root/'THIRD_PARTY_NOTICES.md')
        if ix==3:
            b='https://github.com/NVIDIA/nvbandwidth/blob/82fc4e8c6afa0babb8687793678f615b3b8d793e/'
            notice=b+'LICENSE | '+b+'Licenses.txt | '+b+'testcase.cpp#L1';right='工具 Apache-2.0；第三方另有 Notices。B300 实测数引用 E02；工具行自述与固定出处。'
        if ix==5:notice='三份在线手册 Notices；本地 /opt/nvidia/nsight-compute/2025.4.1/LICENSE';retain='原文未归档；本机 /opt/nvidia/nsight-compute/2025.4.1'
        if ix==6:
            retain=str(C/'h1/aka/e09aea9a1c888171d188559398e9d9ebe5b9eadf/reference-projects/quack')+' @ 0735c7d47572bff49b334d5edf35731dffbd2465'
            notice='H1 /LICENSE；H3 同 blob '+u.rsplit('/AI/',1)[0]+'/LICENSE'
        if ix==15:notice='固定仓根 LICENSE-CODE；论文本身及实验数据各自核定';right='根 LICENSE-CODE 管代码；B300 真机标 pending。论文许可不能由代码条款推出。'
        evidence=x['R8_row_mapping_or_prior_disposition']
        if ix==4:evidence+=' | r09_a_reference.tsv (500 NCU reference) | r09_a_capture.tsv (5 separate traces) | r09_a_reference_sources.tsv | r09_a_capture_sources.tsv | r09_a_wave.tsv | r09_a_tma.tsv | r09_a_partial34.tsv'
        register(k,name,r['examined_coordinate']+' ; '+u,u,state,r['connection_or_exclusion'],evidence,x['scope_boundary'],right,notice,retain,anchor if ix in (1,2,3,4,5,6,11) else '若得原件再核 '+anchor,
                 f'r07_b_candidates.tsv:{n} | r08_b_sources.tsv:{i} | r09_b_external_recheck.tsv:{n}')
    extra=[
        ('NV.ptx1311','PTX ISA 9.1', 'r08_a_manual.tsv','fixed_url','13.1.1 归档，41 个章标','NVIDIA Notices；自述章节条件',P+'build-target'),
        ('NV.sass1311','CUDA Binary Utilities','r08_a_sass_manual.tsv','url','13.1.1 §4.4 词汇表，仅明列 CC 10.0、12.0；SM103 对应取匹配 cubin','NVIDIA Notices；只留助记符、表号、定位',S+'mnemonics'),
        ('NCU.manual','Nsight Compute 三份归档','r08_b_official.tsv','versioned_anchor','2025.4 归档；Profiling Guide、CLI、Release Notes','NVIDIA Notices；自写，未留章节副本',PUB+'replay-controls'),
        ('CUT.e8','CuTe C++ headers','r08_a_excerpt_licenses.tsv','fixed_url','4.6.0；e8ecfad75b44d1ad56264f5001d877e9e47fe080','四段 BSD-3-Clause 保留文件头；固定 LICENSE.txt 29–34 明列 python/CuTeDSL 另属 EULA',CT+'atom-selection'),
        ('NV.tools131','本机 CUDA 工具链','r08_a_build_tools.tsv','tool','Linux x86-64 13.1.115 nvcc/ptxas/nvdisasm；另 R3 cuobjdump','发行程序按 Toolkit EULA；只记本次生成产物、目标、hash 与出错边界',P+'build-target'),
        ('RUN.build','自写 PTX、CuTe C++/DSL 构建','r08_a_builds.tsv','form','13.1.115+12.9.41/86、13.2.51，480 条 PTX×目标×版本，另 C++/DSL','本地自写测试；产物及编译日志含编译器/模板内容，Wiki 用自述和最短定位',S+'same-cubin'),
        ('OBS.audit','Moral 同报告的调试视图','r09_b_report_source.tsv','report','Moral 2025.4.0.0 采集、2025.4.1.0 离线读；作者包与源码分修订','作者数据随 BSD3 项目发布；只自写进程/核、行、PC 关联。不重发 NVIDIA/cuBLASLt 生成的机器码清单',PUB+'one-launch'),
        ('H1.case','KernelSchema 内部 MXFP4 case 0','r08_b_case_scope.tsv','original_file','448ab852500e244b07dff024418c27e6d097f320 对照项；另批授权，非 H3 新来源','逐报告公开权未见；可查证书、键和匹配，样本原值及具体输入留原库',CASE+'launch')]
    for k,name,tab,col,version,right,anchor in extra:
        arr=rlist(tab);r=arr[0][1];origin=r[col];ret='原件按版本化 URL 定位，未镜像';notice=origin.split('#')[0]+'#notices'
        if tab=='r08_b_official.tsv':
            origin=' | '.join(dict.fromkeys(a[col].split('#')[0] for _,a in arr));notice='各版文末 Notices；'+origin
        if k=='CUT.e8':ret=str(h3/'nvidia/cutlass'/CUT/'excerpts');notice=str(h3/'nvidia/cutlass'/CUT/'LICENSE.txt')
        if k in ('NV.tools131','RUN.build'):origin='r08_a_build_tools.tsv / r08_a_version_tools.tsv；实际构建目录 '+str(h3/'local/r8-sm103');ret=str(h3/'local/r8-sm103');notice='https://docs.nvidia.com/cuda/eula/index.html（编译器软件）'
        if k=='OBS.audit':ret=str(h3/'Antoniomv7/gb300-microbench'/AUTH);origin=ret+'/data/study-20261021T202311Z.tar.gz';notice=ret+'/LICENSE'
        if k=='H1.case':ret=str(D.parents[1])+'/kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm';notice='原包证书记录不授予第三方报告再发布权；r08_b_case_scope.tsv:rights'
        register(k,name,version,origin,'实取' if k!='H1.case' else '仅作既有内部受限对照',version,f'{len(arr)} 个原表位置见 {tab}','各记录按本版本/阶段/数据许可',right,notice,ret,anchor,tab)
    for ni,r in rows('r08_a_dsl_distribution.tsv'):
        n=r['package'];k='DSL.'+n;source=r['official_metadata']
        register(k,n,r['version']+' '+r['wheel']+' sha256='+r['verified_official_sha256'],source,'发行与元数据实核；R8 在该环境执行',
                 r['checked_installed_members']+' 个安装成员比对；覆盖成员按实际 wheel 判', '固定示例编译层、同产物关联 r08_a_dsl.tsv',
                 '当前是工具包软件范围；公开 BSD 示例及 B300 运行数据各自核证',
                 '4.4.0 的 Core Metadata 标 Other/Proprietary License，License-File=LICENSE；PyPI project_urls.License 指 CuTe DSL EULA',
                 'https://docs.nvidia.com/cutlass/media/docs/pythonDSL/license.html ; 固定 wheel Core Metadata 的 License-File: LICENSE，见 r09_b_rights.tsv',
                 '采集区留自建产物 h3/local/r8-sm103/dsl；wheel 原包未列入可归档原件',DSL+'compile-target',f'r08_a_dsl_distribution.tsv:{ni} | r09_b_rights.tsv')
    for ni,r in rows('r08_a_version_tools.tsv'):
        k='NV.nvdisasm.'+r['toolkit']
        register(k,'CUDA Binary Utilities / nvdisasm',r['disasm_version'],r['nvidia_manifest'],'包与工具版本实核',
                 r['disasm_archive_under_redist'],'各版静态反汇编','当前 PC 只在同一目标产物归属，非原 GPU 动态采样',
                 'NVIDIA Toolkit EULA；实取可执行结果与散列，未留工具归档','https://docs.nvidia.com/cuda/eula/index.html',
                 'h3/local/r8-sm103：自建件；分发包仅记录 '+r['disasm_archive_sha256'],S+'same-cubin',f'r08_a_version_tools.tsv:{ni}')
    for line,r in rows('r08_a_programming.tsv'):
        stack=r['stack'];anchor=(CT if 'CuTe C++' in stack else DSL if 'DSL' in stack else P if 'PTX' in stack else CU)+sl(r['fact_id'])
        k='H1.case' if 'H1' in stack else ('CUT.e8' if 'CuTe C++' in stack else 'RUN.build')
        fact(k,r['fact_id'],r['fact'],r['applicable_conditions']+'；'+r['boundary'],r['source_coordinate'],'按运行/文档/静态级别使用',anchor,f'r08_a_programming.tsv:{line} | '+r['proof_key'])
    for n,r in rows('r08_a_observations.tsv'):
        k=r['registry_key'];anchor=(M if any(t in k for t in ('mem','load','tma','cache')) else I)+'timing-windows'
        fact('E04',r['fact_id'],r['quantity_or_form']+' '+r['value']+' '+r['unit'],r['window_and_conditions']+' '+r['boundary'],r['original_line'],r['status'],anchor,f'r08_a_observations.tsv:{n}')
    for n,r in rows('r08_b_metrics.tsv'):
        fact('E05',r['full_key'],r['self_authored_definition'],r['denominator_or_scope']+'；原单位 '+r['original_unit'],r['official_chapter'],
             'B300 '+r['B300_reports_present']+'/34 报告出现，case0 '+r['L20D_case0_presence'],PUB+'metrics',f'r08_b_metrics.tsv:{n}')
    nv={x['r7_cell']:(i,x) for i,x in rows('r08_b_nvbandwidth.tsv') if x['r7_cell']}
    for n,r in rows('r07_b_source_rows.tsv'):
        k=r['id'];prefix,heading=r['intended_anchor'].split('#')
        anchor=(H if prefix.startswith('hardware/') else DSL if prefix.startswith('programming/') else
                ('profile/nsight-compute/nvidia-sm103/2026.1.1.0/b300-reference.md#' if '2026.' in prefix else PUB) if prefix.startswith('profile/') else
                I if heading in ('mma-window','instruction-windows') else M)+heading
        sid='E01' if 'Antoniomv7' in r['fixed_source'] else 'E04' if 'CycleScope' in r['fixed_source'] else 'E02'
        value=r['quantity']+' '+r['value']+' '+r['unit']
        conditions=r['method_and_boundary']+' | '+r['link_to_prior_or_limits']; use='R7 作者源条件与 R8 对照'
        link=f'r07_b_source_rows.tsv:{n}'
        if k=='NVF4-cublaslt':anchor=CU+'nvfp4-library-comparison'
        if k in nv:
            i,z=nv[k];value=z['testcase']+' '+z['original_value']+' '+z['unit']
            conditions='行 '+z['row']+'，列 '+z['col']+'；访问方 '+z['initiator_or_accessing_GPU']+'；载荷/端点 '+z['payload_direction_or_load_endpoints']+'；'+z['byte_window']+'；'+z['statistic']
            link+=f' | r08_b_nvbandwidth.tsv:{i}'; use='以 R8 复核的方向、单位替代原行'
        fact(sid,k,value,conditions,r['original_coordinate'],use,anchor,link)
    dump('r09_b_h3_sources.tsv','id source edition_or_original_coordinate origin acquisition B300_scope usable_evidence limitation rights evidence_of_rights original_retention proposed_anchor prior_rows',sources)
    dump('r09_b_h3_facts.tsv','source evidence_key usable_statement condition_unit_or_limit original_locator use_or_state proposed_anchor evidence',facts)
if __name__=='__main__':main()
