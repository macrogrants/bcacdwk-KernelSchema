"""Facts tied to the public NVIDIA specimen, H1 authorized pointer, or self-written build. Public redistribution of H1 inputs is not assumed."""
from pathlib import Path
import subprocess
from r08_a_build import table,DISC,sha
repo=Path.home()/'atrex-kernel-agent/reference-projects/cutlass'
rev='e8ecfad75b44d1ad56264f5001d877e9e47fe080'
base='https://github.com/NVIDIA/cutlass/blob/'+rev+'/'
arch='include/cute/arch/mma_sm100_umma.hpp'
traits='include/cute/atom/mma_traits_sm100.hpp'
desc='include/cute/arch/mma_sm100_desc.hpp'
lic='LICENSE.txt'
dst=Path.home()/'gpu_wiki_collect_20261203/h3/nvidia/cutlass'/rev
dst.mkdir(parents=True,exist_ok=True)
def original(p):
    return subprocess.check_output(['git','-C',repo,'show',rev+':'+p])
(dst/lic).write_bytes(original(lic))
pieces=[]
for path,lo,hi in [(arch,1901,1969),(arch,1971,2037),(traits,4645,4690),(desc,441,467)]:
    raw=original(path); lines=raw.splitlines(keepends=True)
    end=next(i for i,l in enumerate(lines) if b'***/' in l)+1
    assert any(b'BSD-3-Clause' in x for x in lines[:end])
    name='excerpts/'+Path(path).stem+f'.L{lo}-L{hi}.hpp.txt'
    f=dst/name;f.parent.mkdir(exist_ok=True);data=b''.join(lines[:end])+b'\n'+b''.join(lines[lo-1:hi]);f.write_bytes(data)
    pieces.append([base+path+f'#L{lo}',f'{lo}-{hi}',name,sha(raw),sha(data),'BSD-3-Clause with original notice and license at '+base+lic])
table(DISC/'r08_a_excerpt_licenses.tsv',['fixed_url','source_line_range','relative_to_h3_nvidia_cutlass_revision','full_file_sha256','excerpt_sha256','rights'],pieces)
ptx='https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#'
dsl='https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L'
h1='../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/'
facts=[]
def add(id,stack,what,cond,locator,proof,limit):facts.append([id,stack,what,cond,locator,proof,limit])
add('P8-01','CuTe C++','Ultra 1CTA 的底层 atom 仅 M=128；N 在 16..256 且为 16 的倍数。VS32 的该 static_assert 只检查 a_type 与 sf_type。','具体实例 E2M1,E2M1,F32,UE8M0；B 与 descriptor 仍由调用约束。',base+arch+'#L1906','r08_a_cute_builds.tsv#vs32','静态模板与本轮 cubin')
add('P8-02','CuTe C++','2CTA Ultra atom 可取 M128 或 M256，N 同一范围；traits 将单次 MMA 的 K 固定 96。','本轮 group2 M256N128，VS32，SS；group1 M128N128。',base+arch+'#L1975'+' | '+base+traits+'#L4659','r08_a_cute_builds.tsv#vs32_pair','K96 特征与 H1 kind::mxf4 区分')
add('P8-03','CuTe C++ / SASS','VS16→block16→UTCOMMA.BLOCK16；VS32→block32→UTCOMMA；VS32 在双 CTA 得 UTCOMMA.2CTA。','nvcc/ptxas/nvdisasm 13.1.115，静态三个入口、sm_103f 与 103a 各自 0xa0。',base+arch+'#L1921','r08_a_cute_builds.tsv','显式形参传入 A/B descriptor、D、SFA/B 地址；没有设备初始化或执行')
add('P8-04','CUDA C++','同一模块 generic compute_103 的 nvcc PTX 后端验证分别拒绝三处 Ultra MMA；103f 与 103a 生成 cubin。','同源、同编译选项，唯一变量是 -arch。自写 packed_add 在两成功对象 0x60 是 FADD2，独立 PTX add.f32x2 的 generic 正控也通过。','r08_a_cute.cu | r08_a_cute_build.py','r08_a_cute_builds.tsv | r08_a_builds.tsv#add.f32x2','generic 模块内 packed_add 没有独立 cubin，单 PTX 正控分开')
add('P8-05','CuTe DSL Python','sm103 helper 固定 K96，VS32 选 SM103MmaMXF4Op；实际 PTX 是 kind::mxf4nvf4 的 scale_vec::2X，SASS 为 UTCOMMA。','4.4.0+cu13 编译；合成描述符 M128N128K768、L1，A/B K-major，BF16 输出，max_active_clusters=1 作为编译参数。',dsl+'1835','r08_a_dsl.tsv#sm_103a,32,128','函数内首个静态 PC 0x2370；没有 runtime 校验')
add('P8-06','CuTe DSL Python','VS16 选择 SM103MmaMXF4NVF4Op，发出 scale_vec::4X，首个 UTCOMMA.BLOCK16 在 0x2670。','同 M/N/K，UE4M3 scale；group1。',dsl+'1841','r08_a_dsl.tsv#sm_103a,16,128','机器码名称与编译体绑定')
add('P8-07','CuTe DSL Python','M256、cluster (2,1)、UE8M0/32 选 group::2，首个 UTCOMMA.2CTA 在 0x28d0。','同版发行包，N128 K768 L1；max_active_clusters=1。',dsl+'715','r08_a_dsl.tsv#sm_103a,32,256','无 launch')
add('P8-08','CuTe DSL Python','同一 M128 VS32 输入在三个请求目标均先通过 can_implement；随后 4.4.0 的 SM103MmaMXF4Op 对 103f 与 generic 103 抛 OpError。','当前发行包给出的 arch 白名单包含 sm_100a 与 sm_103a，已在 103a 得到同一次编译的 PTX 与 cubin。','r08_a_dsl_probe.py | wheel nvidia-cutlass-dsl-libs-cu13==4.4.0 cutlass/cute/nvgpu/tcgen05/mma.py:321','r08_a_dsl.tsv','该包的前端门禁；PTX 本身及 C++ 的 family 证据独立')
add('P8-09','CuTe DSL Python','CPU 实调同版 can_implement：禁止 E4M3/VS32，不对齐 K、M256 配奇数 cluster M、FP4 A 取 M-major 均返回 false。','五组编译均调用相同四个负控；正常 VS16/32 对应正控通过。',dsl+'2472','r08_a_dsl.tsv#example_gates','只执行参数门禁；没有输入数据')
add('P8-10','CuTe DSL Python / H1','固定 H1 case 0 的 K 满足 /32 与 /256、未整除 96；N 满足 /128，M 有 128 行尾块。DSL 4.4.0 在 AB=K-major/C=N-major、UE8M0/32、BF16 的参数门禁接受这组尺寸。','1CTA M128/cluster1 与 2CTA M256/cluster2；具体维度、输入、输出仅按授权回原库查。',h1+'problem/shape_cases.json#0 | '+dsl+'2472','r08_a_case0_gates.tsv','本轮未以私有 case 对第三方示例编译或复跑；几何尾块与数值正确性不同')
add('P8-11','CUDA C++ / H1','原输入产生 byte-packed E2M1（低 nibble 在前）与每 32 元素一组的 scale；ABI 把量化时的 UE8M0 exponent 转为 FP32 powers of two。','A(M,K),B(N,K)；reference 按 LUT、重复的 scales、A@B.T、可选 alpha/C、最终 dtype 转换。',h1+'problem/input.py#L75 | '+h1+'problem/reference.py#L5','r03_b_case.md','H1 仅定位；不把 FP32 scale ABI 称为 DSL 的原生 FP8 factor buffer')
add('P8-12','CUDA C++ / H1','匹配原 case0 正确性证书、NCU 具名 mxf4_gemm_kernel 与可走的 native dispatch；该源的单/双 CTA 两条内联均写 kind::mxf4.block_scale.block32。','内建条件 cc major>=10、K%256、N%128；调用者还校验 ABI。历史环境 nvcc 13.1.115、编译目标 10.3a，设备原报 NVIDIA L20D CC10.3。',h1+'candidate/kernel.cu#L327 | '+h1+'candidate/tcgen05_kernels.cuh#L52 | '+h1+'candidate/tcgen05_kernels.cuh#L138','r03_b_case.md | r02_b.md','原报告无原模块 cubin/PC，不能把本轮 DSL 的 UTCOMMA PC 指给历史 launch')
add('P8-13','CuTe DSL Python / H1','scale 的逻辑参考 shape 为 (L,M或N,ceil(K/VS))；示例将物理 scale 转为 32×4 行、4 组 K 的块，并按 (3,4,1,5,2,0) 置换，参考结果独立 expand 后截到 K。','4.4.0 create_scale_factor_tensor；高层 API 在 __call__ 中按实际 A/B shape 给 scale pointer 重建 layout。',dsl+'2734'+' | '+dsl+'462','r08_a_dsl_probe.py','测试用足量虚拟指针仅供编译；H1 scale 布局与该物理布局不可直接互换')
add('P8-14','PTX / SASS','M128N128K32 E4M3/E4M3 的 SS 非 blockscaled .kind::f8f6f4，D 从 F16 改为 F32，descriptor 常量由 0x08200000 到 0x08200010。两份 cubin 的 0xa0 都是 UTCQMMA。','ISA 9.1 table 42 位 4–5；A/B type 0，M>>4,N>>3。readback 独立组以 0x30 的 LDTM、LDTM.PACK16BIT 对照。',ptx+'tcgen05-instuction-desc-kind-tf32-f16-f8f6f4','r08_a_builds.tsv#mma-f8f6f4-D-f16 / tmem-load-pack','形状、类型受 descriptor 控制；opcode 名称本身不能证明内部累加精度')
add('P8-15','PTX / SASS','双 CTA 资源生命周期各 peer 用一整 warp 参与；同版 §9.7.16.5 表 47 给出释放前两侧 cluster barrier 后退出。表 48 一侧把 barrier 放在 dealloc 后，可出现非确定挂起。','成对 rank 仅最低位不同；两边相同 .cta_group；本轮 alloc-protocol-2 无在飞 TMEM 写。',ptx+'tcgen05-issue-granularity','r08_a_builds.tsv#alloc-protocol-2','ptxas 成功无法判定 runtime 两侧参与；H2 leader-only 5/5 保留原条件')
table(DISC/'r08_a_programming.tsv',['fact_id','stack','fact','applicable_conditions','source_coordinate','proof_key','boundary'],facts)
