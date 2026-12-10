"""把候选复核时的主题式“并入”落至实际事实，区分示例、实现约束及异源参照。"""
import re
from r10_a_common import *
def apply(rows):
    byid={r[0]:r for r in rows}
    def join(r,target):
        t=byid[target];r[12]='合并至原行';r[13]=t[13];r[11]=t[11]
    facts={}
    def facet(r,slug,sentence,anchor):
        if slug in facts:join(r,facts[slug]);return
        facts[slug]=r[0];r[6]=sentence;r[10]=sentence;r[11]=anchor;r[12]='方法／条件可写';r[13]=r[0]
    for r in rows:
        eid=r[0];i=int(eid.split('-')[1]) if eid.startswith(('HIT-','CONST-')) else 0
        if eid.startswith('CONST-') and r[10]=='r03_a_target_models.tsv' and r[13]==eid:
            z=read('r03_a_implicit_constants.tsv')[i-1][1];l=int(z['line']);src=blob(ROOT/z['repository'],z['commit'],z['path']).splitlines()
            if 'ADDING_NEW_GPU' in z['path']:
                r[12]='排除示范注册片段';r[10]='文档演示如何新增 gfx1100 的目标；实际注册值以 arch_specs.json 的目标字段为准。';continue
            if z['path'].endswith('arch_specs.json'):
                target=next(re.search(r'"(gfx\w+)":\s*\{',s)[1] for s in reversed(src[:l]) if re.search(r'"(gfx\w+)":\s*\{',s))
                f=re.search(r'"(\w+)"\s*:',src[l-1])[1]
                dest=next(rr[0] for rr in rows if rr[0].startswith('MODEL-') and rr[3]==target and rr[5]==f)
                join(r,dest);continue
            if l in (29,44):
                facet(r,'tvm-warp-'+str(l),'TVM 的 '+('Jetson' if l==44 else '通用 GPU')+' 注册函数为 thread_warp_size 填 32；单项 tag 的值另列。',route('A100-SXM-80GB','software-target-presets'));continue
        if eid.startswith('HIT-'):
            z=read('r03_a_candidate_review.tsv')[i-1][1];orig=z['disposition'];p=z['path'];l=int(z['line']);src=blob(ROOT/z['repository'],z['commit'],p).splitlines()[l-1].strip()
            if orig=='并入已核架构行':
                join(r,'DEV-131' if 'gfx950' in src and 'gfx942' not in src else 'DEV-122');r[10]+='；两架构同列时对照 DEV-122 与 DEV-131。';continue
            if orig.startswith('合并·RTX 5090'):
                tgt='DEV-118' if 'TMEM' in src else 'DEV-117' if 'multicast' in src.lower() else 'DEV-116' if 'ldmatrix' in src else 'DEV-111'
                join(r,tgt);continue
            if orig.startswith('合并·作者访存模型'):
                facet(r,'halfline','H100 的 requested 与 DRAM 事务字节不同；half-line 是作者对该工作集的模型，DRAM 计数权限不足。store 与 load 的预测须分开。','microbench/nvidia/H100/memory.md#coalescing');continue
            if orig.startswith('合并·作者测法'):
                if l>=137:
                    if l in (144,147,151,201,226,228,229):r[12]='转 R11 构建／工具命令';r[11]='';r[13]=eid;r[10]='源行保留具体编译、运行或反汇编用法；参数本身不计卡侧事实。';continue
                    facet(r,'quack-target','作者比较 SM90 REDUX、B300 的架构特定 CREDUX 和 generic sm_103 拒绝 f32 的构建结果，按实际目标和精确助记符核。','programming/sass/b300-blockscaled-mma.md#target');continue
                if l in (8,16,22,25,28,29,36):tgt='DEV-7' if l in (28,29) else 'DEV-3' if l in (22,25) else 'DEV-1'
                elif l<88 or l in (126,127):tgt='DEV-8'
                elif l<104 or l in (128,129,130):tgt='DEV-13'
                else:tgt='DEV-18'
                join(r,tgt);continue
            if orig=='合并·LDS 访存概念/程序示例':
                a=route('MI300X','lds-bank-groups')
                if src.startswith((':keywords',':description','- :ref',':ref','Usage:', 'name:', 'Cooperative Loading with LDS','LDS Usage','LDS and Bank Conflicts','Understanding AMD','Optimize LDS','GPU kernels.','LDS operations','Diagnose and fix','After applying','By understanding')) and not re.search(r'asynchronous|不同',src):
                    r[12]='排除目录、导航或工作流';r[10]='原行是标题、索引、工具调用或验收提示，无额外硬件量。';r[11]='';r[13]=eid;continue
                if '1280-byte' in src:join(r,'DEV-138');continue
                if 'multiples of 32' in src:join(r,'DEV-125');continue
                if 'multiples of 64' in src:join(r,'DEV-135');continue
                if '64 banks' in src:join(r,'DEV-132');continue
                if 'bank conflict' in src.lower() or 'same bank' in src.lower() or 'phase' in src.lower():
                    facet(r,'lds-conflicts','不同 lane 在同一服务组访问同 bank 的不同地址会串行。检查具体读写宽度、bank 映射和 LDS 指令的 lane 分组，并区分广播。',a);continue
                if re.search(r'padding|swizzle|xor',src,re.I):
                    facet(r,'lds-layout','行填充改变 stride 并占用额外 LDS；XOR swizzle 改变 bank 映射，要让读写双方采用同一地址置换。',a);continue
                if re.search(r's_waitcnt|stall|barrier|asynchronous|completes in background|latency|write result',src,re.I):
                    facet(r,'lds-wait','区分 LDS 指令本身的 bank 冲突与等待其完成的 lgkmcnt/屏障停顿。独立指令可填写读间距，依赖消费者仍需正确同步。',a);continue
                if re.search(r'transpos|aligned to the data size|MFMA operand preparation',src,re.I):
                    facet(r,'lds-transpose','gfx950 的相应 LDS→VGPR 转置式读可用于 MFMA，元素格式与对齐受具体指令限制。',route('MI355X','lds-bank-groups'));continue
                if re.search(r'Tile|Matrix|Global Memory|LDS to|capacity|register|low latency|stage|cooperat|16×16|A Matrix',src,re.I):
                    facet(r,'lds-tiles','CK 示例以协作加载重用 tile；以元素宽度、tile 数与缓冲级数核 LDS 占用，并与寄存器压力和流水重叠一起判断。',a);continue
                r[12]='实现示例或检查步骤';r[13]=eid;r[11]='';r[10]='含 LDS 操作或优化流程描述；作为原程序注释/步骤，没有独立卡资源数。';continue
            if r[12]=='原卡／条件已知才引用':
                if 'FlyDSL' in z['repository'] or 'composable_kernel' in z['repository']:
                    r[3]=z['explicit_context'] or '作者 AMD 示例（板型未给）';r[11]=route('MI355X' if 'gfx950' in z['explicit_context'] else 'MI300X','lds-bank-groups');r[12]='作者示例／条件可写'
                else:r[12]='转 R11 实现资源条件';r[10]+='；在该文件和函数实参下有意义，未取得同型板卡属性。'
        elif eid.startswith('CONST-') and r[12]=='原卡／条件已知才引用':
            r[12]='排除作卡资源；实现假设单列';r[10]+='；程序生成器／fallback 选的数不能确定设备启用数。'
    for r in rows:
        if r[12]=='合并至原行':
            visited={r[0]};target=r[13]
            while target in byid and byid[target][13]!=target:
                assert target not in visited;visited.add(target);target=byid[target][13]
            r[13]=target
    return rows
