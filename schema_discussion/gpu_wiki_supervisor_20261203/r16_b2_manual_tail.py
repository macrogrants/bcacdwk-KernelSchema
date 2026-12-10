from r16_b2_calls import *
from r16_b2_guard import htmlcode
from r16_b2_progress import settled
from r09_b_common import rows as pp
from r16_b2_release_helpers import tree
import html
page='programming/cute-cpp/source-controlled-specializations.md'
def build():
    c=sql();done=settled();table={t:dict(pp(t)) for t in ('r03_b_tail_evidence.tsv.gz','r03_b_behaviour.tsv.gz','r03_b_final_units.tsv.gz')};out=[];groups=defaultdict(list);skip=Counter()
    for r in c.execute("select c.*,s.statement,s.before,s.control,s.lexical_guard,u.a ua,u.b ub from corpus c join sites s on c.i=s.i left join units u on u.uid=s.uid"):
        if r['i'] in done:continue
        p=r['path'];repo=r['repo'];bl=r['blob'];n=n0(r['lo']);e=n0(r['hi']) or max(n,n0(str(r['lo']).split('-')[-1]));scope=r['before'] or r['scope'];kind=r['kind'];stmt=r['statement'];state=READ;form=ans=example='';vals=()
        if not n:continue
        ls=lines(repo,bl);orig=flat(' '.join(ls[n-1:e]))
        if kind=='逐原件核过的含义' and r['tab']=='r03_b_tail_evidence.tsv.gz':
            src=table[r['tab']][int(r['pos'])];assert src['blob']==bl
            form=src['subject'];ans=src['value'];example=orig;family='原文件中有独立含义的局部机制'
        elif kind=='显式特化参数' and 'run_gemm' in orig and 'DoTime' in orig:
            form='run_gemm<DoTime>';ans='例 53 把控制计时的模板布尔值传给真正的 GEMM 调用。置真才启停 timer 并返回 elapsed_millis，其他路径不能当作一次已测延迟。';example=orig;family='计时开关';bb=[i for i,s in enumerate(ls,1) if 'if constexpr (DoTime)' in s];e=max(e,max(bb,default=e));n=min(n,min(bb,default=n))
        elif kind=='文档量纲线索（需语义核）' and p.endswith('blackwell_functionality.md') and re.search(r'16 or 32.*32 or 64.*2x',orig):
            form='BlockScaled GEMM 的 K 分组';ans='该 SM100 原章在稠密形式每连续 16 或 32 个 K 元素给一个 scale；稀疏形式沿 K 压缩 2 倍，原逻辑 K 上的分组相应是 32 或 64 个。这里的 2× 指 K 压缩，不能当作硬件实测加速。';example='同一 128 个原 K 元素，dense 分组 16/32 时有 8/4 个 scale group，sparse 对应原逻辑分组 32/64 时有 4/2 个。';family='稀疏与缩放';n=max(1,n-2)
        elif kind=='CUDA operation' and 'cudaLaunchCooperativeKernel' in orig:
            form='cudaLaunchCooperativeKernel';ans='这个例子传特定的 cooperative kernel 实例、grid、block、参数数组并检查 CUDA 返回状态。能编译/cooperative 标志或一个源提交均不能证明任意 grid 可同时常驻或已经执行。';family='协同启动';example=orig
        elif kind in ('具名类型关系','编译期类型绑定','编译期类型门类'):
            m=re.search(r'\busing\s+(\w+)\s*=\s*([^;]+);',stmt) or re.search(r'\busing\s+(\w+)\s*=\s*([^;]+);',flat(' '.join(ls[n-1:min(len(ls),max(e+1,n+16))])))
            if m:
                form=m[1];ans='该原作用域把 '+m[1]+' 定为 '+m[2]+'。原类型的输入和可选 specialization 仍按同一实例读取。';example=scope;family='关联类型'
            else:continue
        elif kind=='API 参数声明':
            src=table[r['tab']].get(int(r['pos']),{});orig=flat(' '.join(ls[n-1:e]));sig=stmt or orig
            form=src.get('scope') or scope or Path(p).stem
            if re.search(r'\b(?:CUresult|cudaError_t|void|Status|bool|pair|iterator|size_t|typename|int|float)\b',sig) and '(' in sig and ')' in sig:
                ans='该固定声明的有序参数与返回类型为 '+sig+'。相同个数不证明同一重载；尤其区分输出指针、暂存字节引用和 stream。';example=orig;family='声明的真实参数'
            elif '(' in orig:
                ans='原位置绑定对象的实际初始化输入 '+orig+'。该行不独立发起 kernel，前后状态与构造函数另核。';example=scope;family='成员初始化';state=ROLE
            else:continue
        elif kind=='' and r['tab']=='r03_b_final_units.tsv.gz':
            z=table[r['tab']][int(r['pos'])];assert z['blob']==bl
            if p.startswith(('ci/','.github/')) and re.search(r'git|cmake|test|bisect|target',orig,re.I):
                out.append((r['i'],ROLE,'',repo,r['revision'],p,bl,n,e,z['type'],z['subject'],orig,'原 CI 命令/目标登记，未给独立设备条件或工作窗。'));continue
            if z['type'] in ('预处理分支生效的宏','预处理条件的具体效果','目标或版本门禁') or re.search(r'^\s*#\s*(?:define|if|undef)',orig):
                form=z['subject'];ans='在该固定原条件下的预处理产物/宏为 '+z['technical_operands']+'。这约束当前编译环境，不表示目标设备运行结果。';example=orig;family='工具链/开关'
            elif z['type'] in ('作者段落中声明的关系','版本/类型/数量的条件原句') and len(orig)<1250:
                form=z['subject'];ans='固定原段记述 '+orig+'。按该修订的作用域解释，不把测试/声明升级成实际测量。';example=z['technical_operands'];family='项目文档限定'
            else:continue
        elif kind=='测试/运行检验片段':
            name=r['phrase'].split('；')[0].strip();found=direct(repo,bl,n,name)
            if not found:continue
            # Single-argument truth and two-argument GTest predicates are recovered from the exact original macro invocation.
            arg=found[0][3];form=name
            if not arg:continue
            if name in ('EXPECT_TRUE','ASSERT_TRUE','CUTE_STATIC_ASSERT','CUTE_STATIC_ASSERT_V'):ans='该检查要求完整谓词 '+arg+' 为真；换符号或边界值会改变本次预期。'
            elif name in ('EXPECT_EQ','ASSERT_EQ','EXPECT_NEAR'):ans='原测试的有序实际比较项为 '+arg+'。相等和近似容差按对应宏区分。'
            else:continue
            family='用例的预期';example=scope
        elif kind=='C++ 调用的实参' and r['phrase'].split(' ← ')[0] in ('assert','ASSERT_EQUAL','_CCCL_ASSERT','__syncthreads'):
            name=r['phrase'].split(' ← ')[0];found=direct(repo,bl,n,name)
            if not found:continue
            arg=found[0][3];form=name
            if name=='__syncthreads':
                ans='这里在 CTA 内同步。参与线程必须以合法的 CTA 控制流到达；不同 CTA 不能据此交换已经完成的保证。';example=scope+'，控制 '+(r['control'] or '以原调用为准');family='参与者同步'
            else:ans='该检查实际消费 '+arg+'；按输入和宏生效条件核谓词/预期。附加错误字符串不是新的运行条件。';example=scope+' '+r['control'];family='用例的预期'
        else:continue
        key=family,form,ans,example;tag='rule-'+hash_text(repr(key))[:13];dest=page+'#'+tag;groups[key].append((repo,r['revision'],p,bl,n,e))
        out.append((r['i'],state,dest,repo,r['revision'],p,bl,n,e,kind,form,orig,'该声明/源合同按原上下文及已核的控制读取；真实编译与设备结果分别签。'))
    body=['[返回实现选择](selecting-a-collective.md) · [Wiki 入口](../../README.md#by-problem)'];sections=defaultdict(list)
    for (fam,f,ans,ex),vs in sorted(groups.items()):
        rp,rv,p,bl,a,b=vs[0];tag='rule-'+hash_text(repr((fam,f,ans,ex)))[:13];sections[fam].append('| <a id="'+tag+'"></a>'+htmlcode(f)+' | '+html.escape(ans).replace('|','&#124;')+' | '+htmlcode(ex)+' | [原件]('+url(rp,rv,p,a,b).replace('.md#','.md?plain=1#')+') |')
    for fam,rs in sections.items():body+=['## '+fam,'| 对象 | 实际约束/结果 | 输入或对照 | 证据 |\n|---|---|---|---|\n'+'\n'.join(rs)]
    outpage(page,'从具体源条件区分缺省、备选与实际生效的特化','同一源码中的注册、被选模板与硬件执行可以给出不同答案。以下以固定作用域、输入/声明及可观察的原判词为依据。','\n\n'.join(body));patch('programming/cute-cpp/selecting-a-collective.md',[('r16-variant-conditions','### 补查局部选择、可选计时和特殊参考条件\n\n[逐原文件核真正生效的分支与类型](source-controlled-specializations.md)')])
    dump('r16_b2_hand_tail_members.tsv.gz','member status primary repo revision path blob first last kind original_role raw_expression reason',out);print('tail facts',len(out),len(groups))
def n0(x):
 m=re.match(r'\d+',str(x));return int(m[0]) if m else 0
if __name__=='__main__':build()
