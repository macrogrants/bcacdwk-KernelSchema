from r15_b_common import *
from r15_b_assert import url,source
def run():
 t=KERN.replace('target-selection','sm-specific-library-preconditions');par=KERN+'#libraries';out=[];body=[]
 def claim(ids,sid,title,reading,refs):
  body.append(region(t,sid)+'\n\n## '+title+'\n\n'+reading+' '+' · '.join('['+name+']('+src+')' for name,src in refs))
  out.extend((str(i),'实读原件逐条件转述',t+'#'+sid) for i in ids)
 def omit(ids,why):
  out.extend((str(i),'排除：'+why,'') for i in ids)
 ids=[2852,2853,2855,2856,2884,2885,22924,40997,61178,76134,93773,114494,133144,151667,173695,184032,184797,185675,192434,209895,209896,219366,254767,270294,769416,769517,769520,769522]
 src={int(r['member']):r for _,r in rows('r15_b_assertions.tsv.gz') if int(r['member']) in ids}
 def ref(i,n,end):
  r=src[i];return url(r['repo'],r['path'],n,end)
 claim([2852,2853,2855,2856,2884,2885],'vector-io','FlashMLA 的 SM80 和 SM100 向量读写各接收什么','SM80 的 KU_LDG_128 要求 global 地址与结果缓冲的类型分别是指针或数组，并将两个 64 位输出交给 v2.u64，合 16 B。SM100 的 KU_LDG_256 对两侧施加同样的类别检查，改由 v4.u64 产生四个 64 位结果，共 32 B；KU_STG_256 从源缓冲取四个 64 位值写 global，也同时检查源和目标类别。传一个普通 64 位标量会在宏展开处被拒。指针类型通过后还需满足实际地址对齐和可访问范围。',[('SM80 读',ref(2884,133,145)),('SM100 读',ref(2852,183,195)),('SM100 写',ref(2855,199,210))])
 ai=[22924,61178,76134,93773,114494,133144,151667,173695,219366,254767,270294]
 for i in ai:
  r=src[i];s=' '.join(source(r['repo'],r['blob'])[int(r['line'])-1:int(r['line'])+33])
  assert all('cutlass::'+x in s for x in ('type_erased_dynamic_float8_t','type_erased_dynamic_float6_t','type_erased_dynamic_float4_t','float_e2m1_t','float_e2m3_t','float_e3m2_t','float_e4m3_t','float_e5m2_t'))
 claim(ai,'mx-input-pair','MX 混合精度允许哪几种 A/B 配对','该 CUTLASS builder 的 MX_F4F6F8 分支用 UE8M0 作为 scale。A、B 可以同时使用运行时选择的 FP4/FP6/FP8 标签；也可以两者均取编译期类型，各自在 E2M1、E2M3、E3M2、E4M3、E5M2 中选。静态 E4M3 A 配动态 FP4 B 不符合这两组选择，静态 E4M3 × E2M1 满足此项，后面仍要核布局、scale vector 和 schedule。多个父锁中同一检查可能位于 sm1xx_common 或较早的 SM100 builder。',[('共用 builder 的两个分支',ref(22924,541,578)),('早期 SM100 builder 同一条件',ref(254767,202,234))])
 claim([40997],'activation','fpA/intB 分发为何拒绝 FP8 激活','在固定 FlashInfer 的 TensorRT-LLM 适配器中，半精度和 float 可通过此检查；ENABLE_BF16 打开时再允许 __nv_bfloat16，且此分支内同时定义 ENABLE_FP8 才列入 __nv_fp8_e4m3。仅开启 FP8 而 BF16 分支未启用时，实际编译走 half/float 的 else 分支。此处限制 activation，不能据此断言某个 weight 类型或当前设备已执行。',[('嵌套的两个编译开关',ref(40997,58,79))])
 claim([184032],'radix','自定义 radix 分解能返回空字段元组吗','CUB 的 for_each_member_impl 要求 tuple 至少有一个成员，即 sizeof...(Ts) 非零。digit extractor 随后以反向下标序列访问成员，从最低有效字段向最高有效字段处理；单字段可通过非空检查，空元组在实例化时拒绝。',[('CUB 聚合字段次序',ref(184032,164,175))])
 claim([185675],'async-memory','异步分配的资源属性需要什么','cuda::__uninitialized_async_buffer 的属性包必须至少含一个 execution-space property。该类把属性传给类型擦除的 memory resource，并保存 stream、元素数和 alignof(T)；仅从元素类型无法决定资源可在哪个空间访问。',[('资源属性与对象存储',ref(185675,75,93))])
 c='https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/'
 for i,ar,dt,n in [(769517,'70','FP16',73),(769520,'72','有符号 INT8',70),(769522,'72','无符号 INT8',150)]:
  claim([i],'wmma-'+ar+'-'+str(n),'旧 SM'+ar+' WMMA · '+dt+' 操作数','归档的 WMMA 模板在 '+dt+' 乘数这一特化只允许 M×N×K 为 16×16×16、8×32×16 或 32×8×16。取 8×32×16 合法；原错误消息把中间形状印为 8×328×16，实际比较使用 N=32。这是定版 Doxygen 内嵌头的形状谓词。',[('生成视图 l'+str(n).zfill(5),c+'wmma__sm'+ar+'_8h_source.html#l'+str(n).zfill(5))])
 omit([184797],'cudax CMake 头自测用宏内部发出编译失败诊断，表达式只属于该工程的诊断装配')
 omit([192434],'把 C++ 函数 int(float&, double&&) 拆成返回与形参类型列表的事例，无 GPU 专属合同')
 omit([209895,209896],'通用字面量测试的字符类型兜底：非 char/wchar_t/char8_t/char16_t/char32_t 时拒绝，未约束设备')
 omit([769416],'旧工具链为无 C++11 static_assert 的编译器模拟语言功能，负数组大小只实现通用编译诊断')
 page(t,'按真实特化定位库的少见编译错误','从报错中的模板或宏识别对应目标，按每个具体条件修改输入。各个例子给出一项会通过或会拒绝的控制，目标板计时与这些静态检查分开。','\n\n'.join(body),par);sub(par,link(par,t,'向量拷贝、MX 类型组合、资源属性与旧 WMMA 门禁')+'。')
 assert sorted(int(i) for i,*x in out)==sorted(ids)
 dump('r15_b_group8_final.tsv.gz','member disposition primary',out)
if __name__=='__main__':run()
