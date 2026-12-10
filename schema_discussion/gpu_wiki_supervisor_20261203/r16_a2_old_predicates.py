"""Translate bounded, explicit old engineering predicates into a decision matrix.
Each decision preserves its complete conditions and modal sign; unsupported or ambiguous sentences remain open.
"""
from r16_a2_core import *
from r16_a2_old_code import TOP
import html
term={
'global memory':'全局内存','shared memory':'共享内存','tensor memory':'Tensor Memory','local memory':'线程 local 空间','global load':'全局读取','global store':'全局写入','shared load':'共享读取','shared store':'共享写入','memory bandwidth':'内存带宽','memory traffic':'传输字节','memory access':'访存','execution time':'执行时间','wall time':'墙钟时间','working set':'工作集','memory transactions':'内存事务','bandwidth utilization':'带宽利用率','register pressure':'寄存器压力','register file':'寄存器文件','bank conflicts':'bank 冲突','bank conflict':'bank 冲突','register spilling':'寄存器 spill','instruction level parallelism':'指令级并行','instruction-level parallelism':'指令级并行','thread-level parallelism':'线程级并行','thread block':'线程块','warp group':'warpgroup','warp-level':'warp 级','thread-level':'线程级','block-level':'CTA 级','cluster-level':'cluster 级','output tensor':'输出张量','input tensor':'输入张量','accumulator':'累加器','registers':'寄存器','register':'寄存器','elements':'个元素','element':'元素','warps':'个 warp','warp':'warp','threads':'个线程','thread':'线程','blocks':'个 block','block':'block','stages':'个 stage','cycles':'cycles','operations':'次操作','instructions':'条指令','instruction':'指令','input':'输入','output':'输出','computation':'计算','data movement':'数据搬运','data transfer':'数据传输','transfers':'传输','tile size':'tile 大小','tile shape':'tile 形状','block size':'block 大小','cache line':'cache line','shared buffer':'共享缓冲区','persistent kernel':'persistent kernel','kernel launch':'kernel launch','kernel':'kernel','latency':'时延','throughput':'吞吐','bandwidth':'带宽','precision':'精度','occupancy':'occupancy','reduction':'归约','matrix multiplication':'矩阵乘','memory':'内存','parallelism':'并行度','synchronization':'同步','alignment':'对齐','overhead':'开销','maximum':'最大','minimum':'最小','hardware':'硬件','software':'软件','data type':'数据类型','support':'支持','forward':'前向','backward':'反向','load':'读取','store':'写入','tensors':'张量','tensor':'张量','driver':'驱动','host':'宿主','device':'设备','matrix':'矩阵','index':'索引','indices':'索引','value':'值','branch divergence':'分支分歧','layout':'布局','compiler':'编译器','async':'异步','asynchronous':'异步','synchronous':'同步','compile-time':'编译期','runtime':'运行时','memory-bound':'带宽受限','compute-bound':'计算受限','per thread':'每线程','per block':'每 CTA','per SM':'每 SM','per warp':'每 warp','per cycle':'每周期','on-chip':'片上','off-chip':'片外','continuous':'连续','contiguous':'连续','different':'不同','same':'相同','without':'不含','directly':'直接','approximately':'约','typically':'通常','usually':'通常','at least':'至少','at most':'至多','up to':'上至','rather than':'而非','instead of':'而非','for example':'例如','e.g.':'例如','only':'仅','not':'不','when':'当','before':'之前','after':'之后','between':'在…之间','during':'在…期间','across':'跨','into':'到','from':'从','and':'与','or':'或','each':'每个','both':'两者','more':'更多','fewer':'较少','higher':'较高','lower':'较低','larger':'较大','smaller':'较小','high':'高','low':'低','more than':'超过','less than':'低于','same as':'同'}
rxterms=re.compile(r'(?<![\w.])('+'|'.join(re.escape(x) for x in sorted(term,key=len,reverse=True))+r')(?![\w.])',re.I)
def transl(t):
    plain=t.strip().rstrip(' .。')
    s=re.sub(r'(?i)\b(?:the|a|an)\s+(?=[A-Za-z])','',plain)
    converted=rxterms.sub(lambda m:lowterm[m[0].lower()],s)
    # A technical name may remain English, but never print half-translated ordinary prose.
    residues=re.sub(r'`[^`]*`|\b[A-Z][A-Z0-9_.]{1,}\b|\b\w+[_:.]\w*|\b(?:cuda|kernel|warp|stage|layout|tensor|tile|block|bytes|cycle|ms|ns|group|uint\d*|float\d*|SM\d+)\b','',converted,flags=re.I)
    if re.search(r'[A-Za-z]{2,}',residues):return plain
    return re.sub(r'\s+',' ',converted).strip(' ,:-')

lowterm={k.lower():v for k,v in term.items()}
# Each verb has direction and modality. No rule drops a negative or a threshold.
preds=[
(r'cannot be|can not be|must not be','不能取作'),(r'does not require|do not require','不要求'),(r'is not supported (?:by|on)|are not supported (?:by|on)','缺乏支持的平台/实现'),(r'does not support|do not support','不支持'),(r'is not|are not','不是'),(r'can only be|may only be','仅可作为'),(r'must be|has to be|need(?:s)? to be','必须满足'),
(r'(?:is|are) required (?:for|to)','必要的使用条件/动作'),(r'require(?:s)?|must|need(?:s)? to','所需条件'),(r'depend(?:s)? on','取决于'),(r'correspond(?:s)? to|map(?:s)? to|translate(?:s)? to','对应'),(r'(?:is|are) mapped to','映射到'),(r'(?:is|are) used (?:for|to)','用于'),(r'(?:is|are) stored in','存放于'),(r'(?:is|are) provided by','来源'),(r'(?:is|are) limited by|(?:is|are) constrained by','受限于'),(r'(?:is|are) determined by','由以下决定'),(r'(?:is|are) allocated (?:in|by|to)','分配于'),(r'(?:is|are) computed (?:as|by|from)','计算关系'),(r'(?:is|are) equal to|equals?','等于'),(r'(?:is|are) defined as|means|represents?','含义'),(r'consists? of|contains?|has|have','组成/属性'),(r'provides?|exposes?','提供'),(r'uses?|utilizes?','使用'),(r'implements?|performs?','执行'),(r'allows?|enables?','可实现'),(r'prevents?|avoids?|eliminates?','避免/移去'),(r'causes?|results? in|leads? to|introduces?','引入/导致'),(r'reduces?|decreases?|lowers?','降低'),(r'increases?|raises?|improves?','提高或增加'),(r'(?:is|are) faster than','旧作者报告快于'),(r'(?:is|are) slower than','旧作者报告慢于'),(r'(?:is|are) greater than|exceeds?','大于'),(r'(?:is|are) less than','小于'),(r'supports?|accepts?','接受'),(r'returns?|outputs?','返回'),(r'can be|may be','可能为'),(r'is|are','性质/取值'),(r'can|may','可以'),(r'should','原作者建议')]
vpat=[(re.compile(r'^(.{1,124}?)\s+('+s+r')\s+(.+)$',re.I),cn) for s,cn in preds]
imp={'use':'采用','avoid':'避免','keep':'保留','reduce':'减少','increase':'增加','check':'检查','verify':'核对','compare':'对照','measure':'测量','profile':'采集','compute':'计算','calculate':'计算','load':'读取','store':'写入','move':'移动','place':'放置','choose':'选择','select':'选择','set':'设置','return':'返回','allocate':'分配','initialize':'初始化','repeat':'重复','ensure':'确保','replace':'替换','combine':'合并','split':'拆分','add':'加入','test':'验证','run':'运行','synchronize':'同步','prefetch':'预取','convert':'转换','adjust':'调整','apply':'应用','reuse':'复用','release':'释放','wait':'等待','write':'写入','read':'读取','count':'计数','assign':'赋值','construct':'构造','issue':'发射','launch':'启动','broadcast':'广播','accumulate':'累加','store':'写入','copy':'复制','prefer':'优先选择','build':'构建','limit':'限制','remove':'去除','map':'映射','track':'跟踪','search':'搜索'}
tech=re.compile(r'\b(?:replay|kernel|gemm|mma|tma|gdn|cta|sm|warp|cluster|tile|stages?|regs?|registers?|occupancy|memory|buffer|bits?|bytes?|sector|latency|bandwidth|throughput|cycles?|gpus?|cuda|synchroniz\w+|stream|thread|blocks?|atomic\w*|layout|tensor|stride|[fb]int\d+|fp\d+|bf\d+|int[0-9]+|dtype|PTX|SASS|NVTX|NCU|cache|instruction|shape|align\w*|accumu\w+|hardware|source|valida\w+|mbarr\w*|swizzle|matrix|softmax|parallel|scal\w*|dtype|loss|gradient|dispatch|graph|smem|gmem|tmem|epilogue|norm|stage|compile\w*)\b|[A-Za-z]+_[a-zA-Z]+|[0-9]+\s*[×x%]|\d\s*(?:KB|MiB|ns|ms|GB/s)',re.I)
unsupported=re.compile(r'\b(?:CVE-[0-9]|arbitrary code execution|privilege escalation|keylogger|shellcode|reverse shell|recover passwords)\b',re.I)
def stripmd(s):
    s=re.sub(r'!\[[^]]*\]\([^)]*\)','',s);s=re.sub(r'\[([^]]+)\]\([^)]*\)',r'\1',s);s=s.replace('**','');return re.sub(r'^\s*(?:(?:[-*•]|\d+[.)])\s+)+','',s).strip()
def parse(s):
    v=stripmd(s);s=v.strip(' .。');marker=''
    ma=re.match(r'^(Trap|Result|Lesson|Why|Fix|Cause|Solution|Key Insight|Measured Data|Performance Data|Benefit|Constraint|Note|Pitfall|Symptom)\s*:\s*(.*)',s,re.I)
    if ma:marker=ma[1].lower();s=ma[2].strip()
    if not 6<=len(s)<=440 or unsupported.search(s) or not tech.search(s):return None
    if re.search(r'\b(?:this|these|it|they|that|those)\b',s[:20],re.I) and re.match(r'^(this|these|it|they|that|those)\b',s,re.I):return None
    if re.search(r'[.!?]\s+[A-Z][a-z]{1,}|\.{3,}|[{}]|\bTODO\b',s):return None
    if re.search(r'\b(?:but|however|whereas|therefore|while|yet|which|so that|rather than)\b|[;；]',s,re.I):return None
    if s.startswith(('#','|','```','//','~~')):return None
    cond=''
    m=re.match(r'^(When|If|For|On|With|Without|Under|Since)\s+(.{1,154}?),\s+(.+)',s,re.I)
    if m:
        cond={'when':'当','if':'如果','for':'对于','on':'目标/对象','with':'给定','without':'缺少','under':'条件','since':'原文前提'}[m[1].lower()]+' '+transl(m[2]);s=m[3]
    if re.match(r'^(do not|never|don.t)\s+',s,re.I):
        m=re.match(r'^(?:do not|never|don.t)\s+(\w+)\s+(.+)$',s,re.I)
        if m and m[1].lower() in imp:return cond,'原文明确不应'+imp[m[1].lower()],transl(m[2]),marker
    for patt,meaning in vpat:
        m=patt.match(s)
        if m:
            lhs,rhs=transl(m[1]),transl(m[3])
            if not lhs or not rhs or len(m[1].split())>17:return None
            return cond,lhs+' · '+meaning,rhs,marker
    m=re.match(r'^(\w+)\s+(.+)$',s)
    if m and m[1].lower() in imp:return cond,'原例动作 · '+imp[m[1].lower()],transl(m[2]),marker
    return None
def scope(path,heading,txt):
    if '/profil' in path or re.search(r'\b(?:ncu|nsys|rocprof|pmc|counter|stall|[a-z]+__\w+\.sum)\b',txt,re.I):return TOP['profile']
    if re.search(r'\b(?:PTX|SASS|opcode|wgmma|tcgen05|MMA|ldmatrix|mbarrier|data type encoding)\b',txt,re.I):return TOP['isa']
    if re.search(r'\b(?:warpgroup|producer|consumer|barrier|commit|wait|stage|pipeline|prefetch|async)\b',txt,re.I):return TOP['pipeline']
    if re.search(r'\b(?:coalesc\w*|bank|stride|layout|tile|lane|coordinate|alignment)\b',txt,re.I):return TOP['layout']
    if re.search(r'\b(?:memory|cache|global|shared|register|store|load|byte|HBM|L2|L1)\b',txt,re.I):return TOP['memory']
    if re.search(r'\b(?:sum|matrix|flop\w*|reduction|compute|softmax|dtype|scal\w*|multipli\w+|FMA|precision)\b',txt,re.I):return TOP['math']
    return TOP['launch']
def run():
    from r16_a2_old_code import TOP as tt
    global TOP;TOP=tt
    seen={r['r13_line'] for r in rows('r16_a2_old_signed.tsv.gz') if r['witness']!='r16_a2_old_predicate_dispositions.tsv.gz'};skip=delegated_old();claims=defaultdict(list);witness=[]
    for r in rows('r16_scope_max2_old_tasks.tsv.gz'):
        if r['r13_id'] in seen or int(r['r13_id']) in skip or r['input_shape']!='段落或列表':continue
        p=r['path'];_,ls=original('@old',OLD,p);a=int(r['start']);b=int(r['end']);orig=' '.join(l.strip() for l in ls[a-1:b]);pp=parse(orig)
        if not pp:continue
        cond,left,right,mk=pp
        # Never expose unverified benchmark claims in an aggregate third-party performance survey.
        head=' '.join(ls[:15]);external=re.search('Zhihu|community articles|community.*optimization|synthesized from|compiled from .*sources',head,re.I)
        if external and (mk in ('result','performance data','measured data') or re.search(r'(?:\d+(?:\.\d+)?\s?(?:GB/s|TB/s|TFLOPS|GFLOPS|[µμ]s|ms)|\b\d+\s?[×x]\s+faster)',orig,re.I)):continue
        # The controlled restatement preserves every number, source identifier, relation direction and source modality.
        expected=re.findall(r'(?<![A-Za-z])\d+(?:\.\d+)?',stripmd(orig));observed=re.findall(r'(?<![A-Za-z])\d+(?:\.\d+)?',cond+' '+left+' '+right)
        if Counter(expected)!=Counter(observed):continue
        h=r['heading_path'].rsplit(' / ',1)[-1];pg,topic,ex=scope(p,h,orig);qual={'trap':'原作者标为错误做法，勿按本行假设实施','result':'旧作者观察','why':'原作者给出的原因','lesson':'原案例经验','fix':'原作者修正','cause':'作者归因','solution':'原案例解法','key insight':'作者分析','benefit':'原作者所列益处','constraint':'适用条件','note':'说明','pitfall':'原案例风险','symptom':'观察现象'}.get(mk,'源位置的技术关系')
        if mk=='trap':continue  # Unsafe to close a trap without the correction and the result in the same finite source decision.
        # Technical nomenclature is preserved; avoid emitting translated fragments that are essentially long unedited English passages.
        if max((len(x.split()) for x in re.findall(r'(?:\b[A-Za-z]+[ ,;/]+){2,}[A-Za-z]+',left+' '+right)),default=0)>9:continue
        if any(len(re.findall(r'\b[A-Za-z]{2,}\b',re.sub(r'`[^`]*`','',txt)))>12 for txt in (cond,left,right)):continue
        key=(pg,Path(p).stem,h,cond,left,right,qual);claims[key].append(r);witness.append((r['r13_id'],p,r['blob'],a,b,r['source_sha256'],mk,cond,left,right))
    units=defaultdict(lambda:defaultdict(list));out=[]
    for k,rs in sorted(claims.items(),key=lambda z:repr(z[0])):
        pg,doc,h,cond,lhs,rhs,qual=k;proof=rs[0];p=proof['path'];tg='legacy-rule-'+digest(repr(k))[:14];ad=pg+'#'+tg
        cell=lambda t:html.escape(t).replace('|','&#124;').replace('`','')
        units[pg][doc,h].append('| <a id="'+tg+'"></a>'+cell(cond or h)+' | '+cell(lhs)+' | '+cell(rhs)+' | '+qual+' [原文]('+ref('@old',OLD,p,int(proof['start']),int(proof['end']))+') |')
        for r in rs:out.append((r['r13_id'],p,r['blob'],r['start'],r['end'],r['source_sha256'],READ,ad,'逐原完整句恢复主体、模态、关系方向与值；数据/建议按原证据等级使用。',ref('@old',OLD,p,int(r['start']),int(r['end']))))
    for pg,ls in units.items():
        s='从原问题找到实际条件与后果。关系中的“可以”“必须”“原作者建议”分别保留可能性、门禁与经验；原稿推测或示意不作为运行回执。只按同一段明示的对象与输入复用，不跨架构补规格。'
        for (doc,h),data in ls.items():
            s+='\n\n<details>\n<summary>'+html.escape(doc+' · '+h)+'</summary>\n\n| 条件/问题 | 主体与动作 | 具体结果、值或所需条件 | 身份与原件 |\n|---|---|---|---|\n'+'\n'.join(data)+'\n\n</details>'
        withdraw_own_section(pg,'legacy-operation-conditions')
    save('r16_a2_old_predicate_review_candidates.tsv.gz','r13_line path blob lo hi sha256 status primary reason source_url',out);save('r16_a2_old_predicate_witnesses.tsv.gz','r13_line path blob lo hi sha256 original_role condition subject_relation result',witness);print(len(out),'complete historical statement predicates')
if __name__=='__main__':run()
