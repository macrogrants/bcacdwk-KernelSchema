"""Bind each original heading to its actual child positions and resolve independently quantitative headings and navigation."""
from r16_a2_core import *
from r16_a2_r11_match import numbers
import html,posixpath
from urllib.parse import urlsplit,unquote
A='programming/cuda-cpp/attention-measurement-windows.md'
MI='hardware/amd/MI308X_hardware_datasheet.md';MI4='hardware/amd/MI355X_hardware_datasheet.md'
B='hardware/nvidia/B200_hardware_datasheet.md';S='programming/cute-dsl/sm120-state-and-copy-controls.md'
amount=re.compile(r'(?<![\w])\d+[\d.,]*(?:\s*[-–→~]\s*\d+[\d.,]*)?\s*(?:[µμ]s\b|ms\b|ns\b|TFLOP|GFLOP|GB/s|TB/s|Ki?B\b|Mi?B\b|cycles?\b|%|[×x]\s*(?:speed|fast|slow|improv|regress|gain|over|vs|of|more))',re.I)
decision=re.compile(r'\b(?:must|cannot|silently|incompatible|requires?|rejects?|only supports?|is slower|is faster|instead of|deadlocks?|hangs?|incorrect|causes?|fails?)\b',re.I)
def explain(p,heading):
    name=Path(p).stem
    if name=='cdna3-attention-backward-dkdv-bf16-causal-mask-optimization':return MI,'BF16 causal，B=1024、H=8、S=326（补齐至 352）、D=64。dQ 与 dK+dV 分开；V2 虽快却正确性失败。V11 的 4.834 至 V12 的 4.690 ms 按这两项约 −2.98%，标题的 −1.6% 未给出同样分母。'
    if name=='cdna3-flash-attention-bf16-mask-optimization':return MI,'独立的 free-mask 前向，FP32 mask 按头广播。5.25→4.14 ms 属作者的 vec mask 与 bit-packed 二元掩码路径；换掩码语义须重验。'
    if name=='cdna3-flash-attn-bwd-bf16-arbitrary-mask-integration':return MI,'BF16 arbitrary mask，Q/K/V=(1024,8,316,64)。F.pad 在 API 内外会改变计时边界，最终 11.7 ms 是组合路径；dQ 与 dK/dV 的 kernel 时长另核。'
    if name=='cdna3-sage-attention-flydsl-optimization':return MI,'旧 SageAttention 实验的版本演化。不同 VT stride、V/K 缓冲和调度同时影响 LDS/VGPR，输入精度、shape 与比较基线必须沿原例。'
    if name in ('attention-backward-dkdv-pitfalls','flash-attn-pitfalls'):return MI,'旧 MI308X FlyDSL 的作者观察；分两遍、改变 wave 数、BLOCK_M、LDS 复用或指令顺序属于不同对照。单 wave 删 barrier 的旧题目只对依赖与可见性已满足的原实现成立。'
    if 'cdna4' in p:return MI4,'载明 MI355X/gfx950 的作者配置或优化阈值。保留工作负载与比较器，Triton/FlyDSL/Gluon 本身沿前端边界；百分比不作卡规格。'
    if 'cdna3' in p:return MI,'历史 AMD 案例/指南中的停止或优化条件；90% 是作者的经验判断，不能替代该 kernel 的计数证据。'
    if 'orin' in name:return A,'设备为 Jetson AGX Orin；FA2 与 SDPA 的数据形状、3.27 或 27% 等精确定义须从相同阶段读。框架时间用完整墙钟减具名 GPU 窗，分母不能换成设备时间。'.replace('3.27 或 27% 等精确定义','速比和延迟缩短的定义')
    if name=='gdn-decode-kernel-no-tensor-core':return A,'原 decode 为逐 token 的 state-vector 更新，padding 到 MMA tile 可能浪费计算且主流量来自状态；是否能用 tensor 指令与是否有端到端收益是两问。此例没有证明全部 decode 实现物理上都不能使用 tensor core。'
    if name=='operator-optimization-cookbook':return A,'社区 A100 FP32 softmax，shape=(49152,128)。标题的小数经舍入；算 speedup 取表内同 shape、同入口的未舍入时间，独立测量身份未给。'
    if name=='cutlass-python-blackwell-gemm-peak-performance':return B,'讲义同时写目标/参考 1640 TFLOP/s 与 1.35 GHz；各阶段结合 tile/输入、GPU 及实际表行，不能把转述的参考值当这次 GPU 采样。'
    if name=='nvidia-cuda-toolkit-blackwell-support':return A,'CUDA 12.8 条件 graph 节点可避免某些 GPU→host 决策往返；2× 为旧指南示例，缺同卡工作负载不可推广。'
    if name=='blackwell-tcgen05-gemm-from-scratch':return B,'原 B200 教程的 1476/1507 TFLOP/s≈97.94%，基线 cuBLAS 与最终 kernel 的 tile/调度组合限定该比值。'
    if name=='colfax-blackwell-gemm-part3-85-percent-sota':return B,'85% 以该教程的 cuBLAS SOTA 对照为分母，路径组合 multicast、2-SM、warp-specialization 与输出双缓冲，各项无独立归因。'
    if name=='flash-attention-4-blackwell-hardware-imbalance':return A,'20–30× 比较 CuTe DSL 与 C++ 模板编译，须固定缓存、镜像、目标、编译器与工作量；不属于 attention kernel 运行时加速。'
    if name=='tca-51-mfu-8-hidden-performance-loss':return A,'tensor core active 与 MFU 使用不同分子和分母；51% 活动占比不能推出 MFU 等于 51%。'
    if 'sm120' in name or name=='v3-fa-fusion-deferred-plan':return S,'原卡/版本限定。MoE 是 CUDA Graph 时长或 NCU 子窗；独立量化以 1099 GB/s D2D 为参考，读写比改变时可超过同一 memcpy 分母。D=256 的融合仍是计划，99 KB 是原例资源上限。'
    return A,'原作者将此数用于具名算法的比较、阈值或测量；设备、编译、输入与时间边界只有原章明确给出时才能继承。'
def run():
    originalrows={int(r['r13_line']):r for r in rows('r16_b_old_dispositions.tsv.gz')};extra={int(r['r13_line']):r for r in rows('r16_a2_old_signed.tsv.gz')};head=list(rows('r16_a2_tree_headings.tsv.gz'));entries=[];pub=defaultdict(lambda:defaultdict(list));pgkey={};docs={}
    for r in head:
        p=r['path'];a=int(r['line']);bl,ls=original('@old',OLD,p);assert bl==r['blob'] and digest(ls[a-1])==r['sha256'];ns=numbers(r['subordinate_r13_ids']);children=[extra.get(n,originalrows[n]) for n in ns]
        prim=list(dict.fromkeys(x['primary'] for x in children if x.get('primary')));states=Counter(x['status'] for x in children)
        h=r['heading'];indep=bool(amount.search(h)) or Path(p).stem=='gdn-decode-kernel-no-tensor-core' and a in (1,46)
        if indep:
            pg,why=explain(p,h);key='old-heading-'+digest(p+':'+str(a))[:14];ad=pg+'#'+key;st=READ
            pub[pg][p].append((a,key,h,why));pgkey[p,a]=ad
        elif decision.search(h):
            eligible=next((x for x in prim if x),None);st=READ if eligible else (OUT if states and states.keys()=={OUT} else ROLE)
            ad=eligible or '';why='这个标题确认本节的对象/条件；其正式问题和限制由本节的实际下属原段逐项传递。' if ad else '定版前端限制或源章节提要，保存完整下属位置及各自证据层级。'
        else:st=ROLE;ad='';why='章节名称、卡/版本、单位或组织标签传给实际下属原段，同一标题不产生第二次运行。'
        entries.append((p,bl,a,r['sha256'],h,r['subordinate_r13_ids'],r['section_sha256'],json.dumps(states,ensure_ascii=False),st,ad,why))
    for pg,groups in pub.items():
        body='下列历史标题包含独立数字、分母或容易误读的结论。保留原作者的版本标签和单位，回同节的测试输入、正确性与对照方法解释。'
        for p,rs in groups.items():
            title=Path(p).stem;body+='\n\n<details>\n<summary>'+html.escape(title)+'</summary>\n\n'+rs[0][3]+'\n\n| 旧章所述的改动或数值 | 固定章节 |\n|---|---|\n'+'\n'.join('| <a id="'+key+'"></a>'+html.escape(h).replace('|','&#124;')+' | [L'+str(a)+']('+ref('@old',OLD,p,a,min(a+5,len(original('@old',OLD,p)[1])))+') |' for a,key,h,why in rs)+'\n\n</details>'
        wiki_section(pg,'historic-quantitative-headings','旧标题里的速度、百分比和资源如何回到同一次比较？',body)
    save('r16_a2_heading_dispositions.tsv.gz','path blob line sha256 heading original_child_ids section_sha256 child_dispositions status primary reason',entries)
    nav=[];existing={r['old_path'] for r in rows('r16_a2_tree_446.tsv')}
    for r in rows('r16_a2_tree_navigation.tsv.gz'):
        p=r['path'];a=int(r['line']);bl,ls=original('@old',OLD,p);t=ls[a-1];assert bl==r['blob'] and digest(t)==r['sha256'];links=[]
        for u in re.findall(r'\[[^\]]*\]\(([^) ]+)\)',t):
            qt=urlsplit(u)
            if qt.scheme:links.append('外部文章/索引 '+u);continue
            dest=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(qt.path)))
            links.append(('同树 Markdown ' if dest in existing else '目录/其他对象或原导航失配 ')+dest)
        st=ROLE;ad='';why='按原链接、目录分层及同树实际目标记录，链接标签不独立提供一次 GPU 量测。'
        if '98% of cuBLAS' in t:
            q=next(q for (sub,n),q in pgkey.items() if sub.endswith('/blackwell-tcgen05-gemm-from-scratch.md') and n==1);ad=q;why='导航复述具名旧教程标题；分母为该教程 cuBLAS，回实际 B200 对照。'
        if 'Why Decode Cannot Use Tensor Core' in t:ad=next(q for (sub,n),q in pgkey.items() if sub.endswith('gdn-decode-kernel-no-tensor-core.md') and n==1);why='原入口引用具名 decode 形状，不能据标题扩大硬件禁令。'
        if 'B200 benchmark results' in t:ad='hardware/nvidia/B300_hardware_datasheet.md#historic-limits-hardware-specs-b300';why='B200 的同名结果与 B300 的真实设备、精度及分母分别确认。'
        nav.append((p,bl,a,digest(t),r['source_role'],' | '.join(links),st,ad,why))
    assert len(nav)==881 and len(entries)==5429;save('r16_a2_navigation_final.tsv.gz','path blob line sha256 role linked_original_objects status primary interpretation',nav);print(len(entries),len(pgkey),len(nav))
if __name__=='__main__':run()
