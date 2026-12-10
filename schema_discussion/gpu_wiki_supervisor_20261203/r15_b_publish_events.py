from r15_b_publish_core import *
from r15_b_assert import source
from r15_b_calls import cpp_call
from r03_b_source import valid_license
from collections import defaultdict
def run():
 p='programming/cuda-cpp/stream-event-and-validation.md'
 append(p,add(p,'launch-config','设置函数的动态 shared 上限，是否等于本次实际分配','cudaFuncSetAttribute(kernel, cudaFuncAttributeMaxDynamicSharedMemorySize, B) 以字节为指定函数设置动态 shared 的 opt-in 上限。真正请求的动态字节是本次 <<<grid,block,dynamic_bytes,stream>>> 的第三项；静态与 driver 预留另算。即使函数选择了足够大的上限，仍要受每 SM 总容量、每 CTA 线程/寄存器和分配粒度限制。PreferredSharedMemoryCarveout 是共享内存/L1 划分偏好，不能用来证明某次发射取得某个固定容量。cudaOccupancyMaxActiveBlocksPerMultiprocessor 的输入则是具体函数、线程数和动态 shared，返回理论可驻留块数而非实测 occupancy。'+link(p,BF.replace('b300-bf16-gemm','b300-resource-and-rollup-checks')+'#resources','真实 B300 的动态、预留和分配字节')))
 append(p,add(p,'copy-direction','拷贝 API 的方向、字节数与流分别决定什么','CUDA runtime 的普通一维 memcpy 接口依序接收 dst、src、字节数与 copy kind，Async 还带 stream。H2D、D2H 和 D2D 给出传输端点；Default 依地址属性判定，不能仅从变量名猜方向。复制 N 个 BF16 元素的逻辑载荷是 2N B，但不同流/引擎是否重叠、主机内存是否可以异步传输及实际总线用时不是这条调用能保证的。使用 CPU 端内存时核其注册/页锁定属性，消费/复用前对同流或跨流建立适当依赖。P2P 另要写清发起端与源/目的设备。'+link(p,'microbench/nvidia/B300/memory.md#p2p','按发起端、方向和不同范围读 P2P')))
 append(p,add(p,'warp-and-block','warp 内交换索引能否替代整个 CTA 的同步','__syncthreads() 让参与此 CTA 的线程会合并建立相应块内可见性。分支若不是整个 block 一致到达，就不能直接把它移入该分支。__syncwarp(mask) 的对象是该 warp 的指定成员，不能让其他 warp 的 producer 完成。__shfl_up_sync、__shfl_down_sync、__shfl_xor_sync 依次由较低 lane、较高 lane或异或索引取寄存器；传递数据的目标 lane 还必须活跃并参与同一交换。对部分 warp，应从真实活跃执行路径得到相容的成员掩码，而不是把满掩码当作固定输入。warp shuffle 交换寄存器，跨 warp 的 shared 汇总仍要块范围交接。'+link(p,'programming/cuda-cpp/vector-copy-tail.md','标量/四路 dot 的 warp 再到 shared 的实际步骤')))
 table={
 'cudaEventCreate':('events','创建事件句柄，不会发出 kernel 或产生区间长度'),
 'cudaEventRecord':('events','向实际流插入标记；单个 Record 原子没有完整起止区间或结果'),
 'cudaEventElapsedTime':('events','两已记录事件的毫秒差；此源码调用自身没有提供原机数值'),
 'cudaEventSynchronize':('events','host 等待对应事件；不等同于在别的流插入依赖'),
 'cudaEventCreateWithFlags':('events','建立带属性事件；禁用计时的事件不能用于有效 elapsed-time 对照'),
 'torch.cuda.Event':('events','PyTorch 事件构造，enable_timing 与实际 record 需要分别核'),
 'torch.cuda.synchronize':('events','host 等候指定或当前 device 先前工作；此位置单独不能给出计时窗'),
 'cudaDeviceSynchronize':('events','host 等待当前设备此前提交的工作；并非所有代码路径都实际执行'),
 'cudaStreamSynchronize':('events','host 等待指定流；其他流的工作必须先有依赖才包含'),
 'cudaGetDeviceProperties':('launch-config','读本实例的 device 属性；调用位置不是设备实录'),
 'cudaOccupancyMaxActiveBlocksPerMultiprocessor':('launch-config','算法的实际输入为函数、block 大小与动态 shared；任一原配置的输出需要真实返回'),
 'cudaMemcpy':('copy-direction','按 dst/src/B/kind 读端点与载荷；不能由这条源码直接得实测带宽'),
 'cudaMemcpyAsync':('copy-direction','指定端点/字节/stream 的提交，不等于任意跨流消费者完成'),
 'cudaMemset':('zero-fill','按字节重复填充；单独赋零的调用不是测量或数值转换'),
 'cudaMemsetAsync':('zero-fill','按字节的填充排入指定流；依赖和后继数据再看实际使用'),
 '__syncthreads':('warp-and-block','CTA 内会合；本记录未给出执行次数或 barrier 延迟'),
 '__syncwarp':('warp-and-block','给定成员掩码的 warp 同步；不替代其他 warp 等待'),
 '__shfl_up_sync':('warp-and-block','向低 lane 取值的 warp 内交换'),
 '__shfl_down_sync':('warp-and-block','向高 lane 取值的 warp 内交换'),
 '__shfl_xor_sync':('warp-and-block','按异或的 lane 索引交换')}
 rights={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};import ast
 files=defaultdict(list);out=[]
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['kind']not in ('CUDA timing','CUDA operation')or not r['primary']or not r['line'].isdigit()or not valid_license(rights.get((r['repo'],r['path']),''))or '/prs/'in r['path']:continue
  nm=r['normalized'].split('；')[0].removeprefix('验证/计时入口 ').removeprefix('调用 ')
  if nm not in table and nm!='cudaFuncSetAttribute':continue
  files[r['repo'],r['path'],r['blob']].append((r['member'],int(r['line']),nm))
 for (rp,path,bl),rs in files.items():
  ls=source(rp,bl);py=path.endswith('.py');tree={}
  if py:
   try:
    t=ast.parse('\n'.join(ls));tree=defaultdict(list)
    for obj in ast.walk(t):
     if isinstance(obj,ast.Call):tree[obj.lineno].append(obj)
   except SyntaxError:pass
  for i,n,nm in rs:
   if py:
    z=next((x for x in tree.get(n,[])if ast.unparse(x.func)==nm),None)
    if not z:continue
    args=[ast.unparse(a)for a in z.args]+[str(a.arg)+'='+ast.unparse(a.value)for a in z.keywords]
   else:
    if ls[n-1].lstrip().startswith(('//','/*','*','"',"'")):continue
    parsed=cpp_call(ls,n,nm)
    if parsed is None:continue
    args=parsed[0]
   # Retain a complete local source position without claiming its independent launch/counter/algorithm.
   if nm=='cudaFuncSetAttribute':
    if len(args)<3 or args[1].strip()not in ('cudaFuncAttributeMaxDynamicSharedMemorySize','cudaFuncAttributePreferredSharedMemoryCarveout'):continue
    tag,why='launch-config','参数枚举已与实际属性比对；上限/偏好与实际发射的 resource 分开'
   else:tag,why=table[nm]
   if nm.startswith('__shfl_') or nm=='__syncwarp':
    if any('0x' in a.lower() or re.fullmatch(r'\s*\d+\s*',a) for a in args):continue
   # Calls with a numerical source expression may encode a unique caller condition. Keep those open unless their exact case is separately authored.
   if nm.startswith(('cudaMemcpy','cudaMemset')) and len(args)>=3 and not re.fullmatch(r'[A-Za-z_]\w*(?:\.\w+)*',args[2].strip()):continue
   out.append((i,rp,path,bl,n,nm,' | '.join(args),p+'#'+tag,why))
 dump('r15_b_release_runtime_calls.tsv.gz','member repo path blob line primitive actual_operands primary source_role',out);print(len(out))
if __name__=='__main__':run()
