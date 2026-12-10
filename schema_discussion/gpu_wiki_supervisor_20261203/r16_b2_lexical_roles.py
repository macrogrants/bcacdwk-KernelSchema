"""Distinguish disabled code, strings, registrations, enums, include selection, and actual calls."""
from r16_b2_calls import *
from r16_b2_progress import settled
from r16_b2_guard import htmlcode
from r16_b2_templates import angle_fields
from r16_b2_targets import cpp_blocks,effects
from r16_b_duplicates import tree
from r09_b_common import rows as rrows
pg='programming/cuda-cpp/source-selectors-and-registrations.md'
def semantics(op):
    if 'NAMESPACE' in op:return '选择命名空间/符号限定。该宏的展开不等于执行其后所限定的函数。'
    if 'HEADER_INCLUDE' in op:return '在预处理时选择宿主或设备后端的 include，后端实现和实际调用仍须到被选头与消费者核。'
    if op.startswith('_CCCL_CUDA_COMPIL'):return '编译器或编译模式 gate；匹配 NVCC/NVHPC、版本或 device pass 不证明实机上已发射指令。'
    if op.startswith('NVBENCH'):return '原 benchmark 函数和类型/轴列入 NVBench 工厂。初始对象构造、state.exec 内计时区以及实际性能结果分开。'
    if 'TYPED_TEST' in op or op.startswith('CUTLASS_TEST'):return '测试类型/等级和 GTest 登记。启用该目标后，还要核实际测试体、资源跳过与执行结果。'
    return ''
def main():
    c=sql();done=settled();out=[];groups=defaultdict(list);wanted_macro=defaultdict(set);controls=[];labels=Counter()
    for r in c.execute("select c.*,s.statement,s.before,s.control,s.lexical_guard,u.a ua,u.b ub from corpus c join sites s on s.i=c.i left join units u on u.uid=s.uid order by c.blob,c.i"):
        if r['i'] in done:continue
        repo,bl,p=r['repo'],r['blob'],r['path'];ss,buf,cl,mask,br,starts=fdata(repo,bl);a=n0(r['lo']);e=n0(r['hi']) or (int(str(r['lo']).split('-')[-1]) if '-' in str(r['lo']) else a)
        if not 0<a<=e<=len(ss) or p.endswith(('.md','.rst','.py','.html')):continue
        raw=' '.join(ss[a-1:e]);cleaned=data(cl[starts[a-1]:starts[e] if e<len(starts) else len(cl)]);realtok=data(mask[starts[a-1]:starts[e] if e<len(starts) else len(mask)]).strip()
        initial=r['phrase'].split(' ← ')[0].split(' → ')[0].split('；')[0].strip()
        op=initial.split('::')[-1].split('<')[0].strip();head=initial.split('::')[0];role='';result='';primary='';source=flat(raw);delta=READ;ctx=r['before'] or r['scope']
        if r['kind']=='CUDA launch' and '<<<' in raw and '<<<' not in realtok:
            delta=ROLE;role='打印的 launch 拼写';result='<<<...>>> 在日志字符串/注释中；追真实 launcher 才能取得 grid、block、shared 和 stream。'
        elif not realtok and cleaned.strip()=='' and raw.strip():
            delta=ROLE;role='被注释的候选';result='整个物理语句被同一源文件的注释分隔符排除，不能作为该修订启用的模板或运行调用。'
            if 'KernelWarpSpecializedSchedule' in raw:
                live=[(n,ss[n-1].strip()) for n in range(e+1,min(len(ss),e+23)+1) if 'using KernelWarpSpecializedSchedule =' in ss[n-1] and 'using KernelWarpSpecializedSchedule' in data(mask[starts[n-1]:starts[n] if n<len(starts) else len(mask)])]
                if live:result+=' 同一源中实际生效的是 '+live[0][1];primary=pg+'#inactive-builder'
        elif r['kind']=='PTX spelling' and op in raw and op not in realtok:
            delta=ROLE;role='字符串中的操作名';result='这里是源码字符串/注释的出现位置。实际 asm 或编译目标不由该文字证明。'
            if re.search(r'\basm\b',r['statement'] or realtok):continue
        elif op and re.fullmatch(r'[A-Za-z_]\w*',op) and op in raw and not re.search(r'(?<!\w)'+re.escape(op)+r'(?!\w)',realtok):
            delta=ROLE;role='非执行词元';result='选中的符号只出现于这一源行的注释或字符串；真正的计算/校验由同一冻结源的执行表达式承担。'
        elif re.search(r'(^| && )(?:0(?:[uUlL]+)?|false)(?:$| && )',r['lexical_guard'] or ''):
            delta=ROLE;role='固定关闭的分支';result='由 #if 0/false 的静态分支包住；该版本默认翻译时不会从这里生成可执行操作。'
        elif p.endswith('.h') and re.match(r'\s*#\s*include\b',realtok):
            delta=ROLE;role='头文件选择';result='预处理 include 选择实际头或由宏形成路径；它本身未调用运行时函数。'
        elif re.match(r'\s*#\s*(?:if|ifdef|elif|ifndef|define|undef)\b',realtok) and (semantics(op) or semantics(head) or re.search(r'_CCCL_[A-Z].*\(',realtok)):
            role='编译宏';result=semantics(op) or semantics(head) or '该宏决定当前翻译的源路径，读取原条件/定义；不由函数式拼法推出运行调用。'
        elif re.search(r'\bNVBENCH_(?:BENCH_TYPES|TYPE_AXES|BENCH|BENCH_DEFINE|AXIS)\s*\(',realtok) and (initial.startswith('NVBENCH') or 'NVBENCH_' in r['statement']):
            delta=ROLE;role='NVBench 类型和基准登记';result='把原 benchmark 函数与所给类型/轴登记到基准集合。这里没有一次 state.exec 的 GPU 时间。';primary=pg+'#benchmark-registration'
        elif re.search(r'^\s*(?:TYPED_TEST(?:_P)?|CUTLASS_TEST_L\d|TEST_F|TEST_P)\s*\(',realtok) and r['kind']=='测试/运行检验片段':
            delta=ROLE;role='实际测试登记';result='这行注册固定的测试名与 typed fixture。单个返回/数值核查仍由该测试体的消费者承担。';primary=pg+'#test-registration'
        elif re.search(r'\b_CC(C|CL)|THRUST_[A-Z_]+',realtok) and semantics(initial):
            delta=ROLE;role='编译器/命名空间/头选择';result=semantics(initial)
        elif r['kind']=='' and r['tab']=='r03_b_final_units.tsv.gz':
            m=re.search(r'\benum(?:\s+class|\s+struct)?\s+(\w+)\s*(?::[^{}]+)?\s*\{(.*?)\}',realtok,re.S)
            if m:
                role='枚举条目';op=m[1];source=', '.join(angle_fields(m[2]));result='该固定 enum 声明提供这些状态/选择值。某枚举存在不意味着所有组合均有可发射的实现。'
        if not role:continue
        if result and not primary and delta==READ:
            key=(role,op or head,source,result);primary=pg+'#option-'+hash_text(repr(key))[:13];groups[key].append((repo,r['revision'],p,a,e))
        if delta==ROLE and not primary and role in ('头文件选择','编译器/命名空间/头选择','编译宏'):primary=pg+'#preprocessor'
        out.append((r['i'],delta,primary,repo,r['revision'],p,bl,a,e,r['kind'],role,initial,raw[:1900],realtok[:1900],r['lexical_guard'],result));labels[role]+=1
    b=['[返回架构与工具目标](target-selection.md) · [GPU Wiki](../../README.md#by-problem)','<a id="preprocessor"></a>','## 宏的函数式拼写是不是一次运行时调用','例如 CCCL 的 _CCCL_CUDA_COMPILER(NVHPC) 检查编译器，Thrust 的 host/device detail-header 宏在 include 位置选择实现。命名空间前缀、宏实参和实际后端运行的证据要分开。[CCCL 架构/工具门禁](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L188-L209)','<a id="test-registration"></a>','## CUTLASS_TEST_L0/L1/L2 的登记意味着什么','固定测试头根据 CUTLASS_TEST_LEVEL 将不同级别的宏映到启用或空形式，启用后仍需正常实例化与执行测试。TYPED_TEST 的元素类型与 fixture 体实际消费的模板参数分别核。[原宏定义与三个级别](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/common/cutlass_unit_test.h#L64-L86)','<a id="benchmark-registration"></a>','## 类型轴和计时区为什么要分开判断','NVBENCH_BENCH_TYPES 和 NVBENCH_TYPE_AXES 给出基准函数及类型组合。某一次计时是否包括初始化、存储查询或填充，要看实际 state.exec lambda 和 stream。仅注册某个 block 或 dtype 不证明测得速率。[CUB FindIf 的独立输入与计时区](stream-event-and-validation.md#r16-vector-findif)','<a id="inactive-builder"></a>','## 为什么同名 schedule 出现两次却只有一条生效','在有此旧注释的 SM90 builder 中，M==64 时选 PingPong、其余选 Cooperative 的 conditional_t 位于已被注释的备选实现。核对应修订注释结束后的实际 KernelWarpSpecializedSchedule 别名，不能把注释内两个分支作为已启用目标。']
    # A precise source for the disabled branch, selected from the actual positions rather than a broad repository URL.
    inactive=[r for r in out if r[2].endswith('#inactive-builder')]
    if inactive:
        s=inactive[0];b[-1]+=' [被注释的选择和随后生效的别名]('+url(s[3],s[4],s[5],max(1,s[7]-5),s[8]+7)+')'
    for (role,op,src,msg),vs in sorted(groups.items()):
        rp,rv,p,a,e=vs[0];tag='option-'+hash_text(repr((role,op,src,msg)))[:13];b.extend(['<a id="'+tag+'"></a>','**'+html.escape(op or role)+'**　'+htmlcode(src)+ '。'+msg+' [原件]('+url(rp,rv,p,a,e)+')'])
    outpage(pg,'区分编译宏、未启用的备选、测试注册与真实执行','先看所选名字被预处理器、类型系统、基准注册器，还是设备执行语句消费。诊断文字可以完整打印一个形似 kernel<<<...>>> 的串，也不会据此在 GPU 上提交该 launch。','\n\n'.join(b))
    patch('programming/cuda-cpp/target-selection.md',[('r16-macro-role','### 目标名究竟来自宏、注册项还是实际代码\n\n[按源词元、宏分支和注册器区分](source-selectors-and-registrations.md)')])
    dump('r16_b2_lexical_members.tsv.gz','member status primary repo revision path blob first last source_kind role selected_subject actual_source code_with_literals_and_comments_removed active_guard reason',out);print(len(out),labels)
def n0(x):m=re.match(r'\d+',str(x));return int(m[0]) if m else 0
if __name__=='__main__':main()
