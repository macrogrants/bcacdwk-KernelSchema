"""Recover the observed output object and concrete input; remove local test harness spelling."""
import re,html
from pathlib import PurePosixPath
from urllib.parse import urlsplit
from r17_b_contracts import c,contracts
contracts.extend([
c('checked-state',r'','运行调用的状态与输出分别怎样检查','固定测试若只比较返回状态，它验证的是这次调用满足所期望的状态条件。成功提交后还应在对应 stream 的完成点读回输出；失败测试应匹配该输入预期的错误。','把输入从空范围换为超出容量的范围，保存实际错误码。即使两个返回码相同，仍需用一个非零输出检查实际写回。','cuda-cpp/validation-predicates-and-expected-results'),
c('iterator-endpoint',r'','返回的结束迭代器如何验','用返回迭代器减去同一输出区间的 begin 得到逻辑写入数。discard_iterator 保留推进量而不存输出。要验证值，还须另外读取有效前缀和其后哨兵。','五元素输入筛出两项时预期 end−begin=2；若前两项写错，结束偏移仍可能正确。','cuda-cpp/validation-predicates-and-expected-results'),
c('host-device-result',r'','host 与 device 同结果验证到哪一步','同一输入与执行策略约束下分别取得 host/device 结果。把目标 stream 的设备输出拷回后，可比较整段、某个标量或返回的端点；这三种比较各自覆盖不同错误。','排序后同时核逐元素顺序、相等键的稳定性（仅对承诺稳定的算法）和输出长度。若测试只比较 host/device 数组，它只证明这组输入上的两者一致。','cuda-cpp/validation-predicates-and-expected-results'),
c('driver-result',r'','驱动返回 true 时该怎样解释','先核 TestAll、TestAllGemm、TestSmall 或其他实际驱动是否进入运算与验证；有的路径在不能实现或资源不足时跳过。保留固定模板和测试输入，另查真实编译与设备输出。','更换需要的 shared memory 后，先看驱动的 can_implement、skip 和返回路径，再将数值验证与一个已知可运行配置对照。','cuda-cpp/validation-predicates-and-expected-results'),
])
def fixture_setup(cell):
    terms=[]
    for raw in re.findall(r'<code>(.*?)</code>',cell):
        x=html.unescape(raw).strip(' ;')
        if x.endswith(('(','{',',')):continue
        if re.search(r'(?:\b\d+\b|0x[\da-fA-F]+|\b(?:true|false|less|greater|par_nosync)\b|__half|\b(?:float|double|int)\d*\b)',x) and x not in terms:terms.append(x)
    return '；'.join(terms)
def shorten_operand(x):
    x=x.replace('::cuda::std::','cuda::std::')
    return re.sub(r'\s*([<>,()])\s*',r'\1',x)
def qualify(r,z):
    if not z or z[0]!='row' or r.family!='expect':return z
    from r17_b_language import oracles
    from r17_b_compact import source_file
    _,_,who,expr,fx=z
    atoms=[html.unescape(x) for x in re.findall(r'<code>(.*?)</code>',r.cells[1])]
    setup=fixture_setup(r.cells[2]);u=r.origins[0][1] if r.origins else ''
    clause=' '.join(atoms);hint=oracles.get(r.anchor,'')
    target=source_file(r).split('.')[0]
    # Distinguish pure host types from CUDA resource, scope, memory and launch types.
    if re.search(r'(?:/test/(?:libcudacxx/)?std/|/test/support/|/thrust/testing/preprocessor\.cu)',u) and not re.search(r'(?:thrust::device|(?<!:)cuda::(?!std::)|__device__|__host__|__CUDA_ARCH__|system_tag|device_ptr|thread_scope|CUDART|__half|bfloat|float[48]|address_space)',clause+' '+setup):
        return ('source','原位置验证标准 C++ 类型/容器、预处理器或测试支持代码，未接入独立的 GPU 类型、地址空间、调度或数值验证')
    if 'std::is_same' in expr or '::is_same' in expr:
        pat=r'(?:std::)?is_same(?:_v)?<(.*)>'
        a=next((s for s in atoms if 'is_same' in s),'')
        if a:
            s=shorten_operand(a);lhs=re.search(r'(?:std::)?is_same(?:_v)?<',s)
            if lhs:
                st=lhs.end();i=st;depth=0;split=None;end=None;enclosed=[]
                while i<len(s):
                    ch=s[i]
                    if ch in '([{':enclosed.append(ch)
                    elif ch in ')]}':
                        if not enclosed or enclosed[-1]!={')':'(',']':'[','}':'{'}[ch]:break
                        enclosed.pop()
                    elif enclosed:pass
                    elif ch=='<':depth+=1
                    elif ch=='>':
                        if depth==0:end=i;break
                        depth-=1
                    elif ch==',' and depth==0 and split is None:split=i
                    i+=1
                if split and end:
                    aa=s[st:split].strip(' ');bb=s[split+1:end].strip(' ')
                    negative=bool('!' in s[:lhs.start()] or len(atoms)>1 and atoms[-1]=='false')
                    return ('row','checks',target+' · 类型',aa,('必须区别于 ' if negative else '应等于 ')+bb+('；输入 '+setup if setup else ''))
    if '固定实例的类型相等' in hint: return ('row','checks',target+' · 类型',shorten_operand(clause),setup)
    if '返回迭代器与给定端点' in hint or 'discard_iterator 推进' in hint:
        if re.search(r'\b\d+\b',clause+' '+setup) or re.search(r'(?:::first|\.first|\.second|\+|-|advance|distance)',clause):return ('row','checks',target+' · 返回端点',' = '.join(map(shorten_operand,atoms)),setup)
        return ('contract','iterator-endpoint')
    if '宿主侧和设备侧' in hint:
        if setup or re.search(r'\b\d+\b|\.first|\.second|front\(|back\(|\[|\.begin\(|\.end\(',clause):
            return ('row','checks',target+' · host/device',' = '.join(map(shorten_operand,atoms)),setup)
        return ('contract','host-device-result')
    if '比较提交或运行函数返回的状态' in hint and not re.search(r'(?:cudaError\w+|kError\w+|!=|false|\b\d+\b)',clause+' '+setup):
        return ('contract','checked-state')
    if '要求具体 Test 驱动返回真' in hint and not re.search(r'(?:\b\d+\b|false|epsilon|relative|abs)',clause+' '+setup,re.I):
        return ('contract','driver-result')
    if r.cs[0] in {'EXPECT_TRUE','ASSERT_TRUE','assert','static_assert'} and re.fullmatch(r'(?:true|\(?true\)?|1)',clause.strip()) and not setup:
        return ('source','字面恒真只确认测试表达式或宏能编译，未约束 GPU 变体')
    return ('row','checks',who,expr,setup)
