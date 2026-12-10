from r18_fix_b_base import *
from r18_fix_b_cycles import run as cycles
from r18_fix_b_selectors import update as selectors
def main():
 base=archive();changes=cycles(base);changes[PROGRAM[1]]=selectors(base[PROGRAM[1]])
 old='59b61c606fe7aa4d33e60d3e6352cbfde98361c3';cur='e8ecfad75b44d1ad56264f5001d877e9e47fe080';ex='examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu'
 gh='https://github.com/NVIDIA/cutlass/blob/'
 oldf=next((HOME/'gpu_wiki_collect_20261203/h3/nvidia/cutlass'/old).rglob('89_sm103_fp4_ultra_gemm.cu'));curr=subprocess.check_output(['git','-C',str(HOME/'atrex-kernel-agent/reference-projects/cutlass'),'show',cur+':'+ex]);oldv=oldf.read_bytes()
 srcproof=[]
 for rev,data,spans in [(old,oldv,[(84,111)]),(cur,curr,[(84,112),(224,230),(255,262),(426,432)])]:
  ls=data.decode().splitlines()
  for a,b in spans:srcproof.append((rev,ex,a,b,sha('\n'.join(ls[a-1:b]).encode())))
 assert 'Shape<cute::_2, cute::_4, cute::_1>' in oldv.decode() and 'Shape<int, int, cute::_1>' in curr.decode()
 text=base[PROGRAM[0]].replace('它定义了主循环 tile `(128,256,768)` 和 `(256,256,768)` 两种实现。', '这一修订的 1SM/2SM 主循环 tile 分别为 `(128,256,768)`、`(256,256,768)`。cluster 类型为 `Shape<int,int,_1>`，前两轴在运行时给定，Z 固定为 1；preferred 与 fallback 默认均为 (2,1,1)，各自可从命令行覆盖并传给 hw_info。[tile 和动态 cluster](%s%s/%s#L109-L112) · [两套默认值](%s%s/%s#L224-L230) · [命令行](%s%s/%s#L255-L262) · [传入 launch 参数](%s%s/%s#L426-L432) 。' % tuple([gh,cur,ex]*4))
 text=text.replace('id="source-nv-cpp-p23"></a>默认','id="source-nv-cpp-p23"></a>**旧修订 `59b61c60` 的固定配置。** 默认').replace('tile 128×128×768、cluster 2×4×1。','tile 128×128×768、编译期固定 cluster 2×4×1。以旧版参数重建时用这个类型；前文新修订的两种 tile 和运行时 cluster 属于另一套实现。')
 text=text.replace('[固定原来源 L84]('+gh+old+'/'+ex+'#L84)','[旧版类型、tile 和 cluster L84–111]('+gh+old+'/'+ex+'#L84-L111)')
 changes[PROGRAM[0]]=text
 f=next((HOME/'gpu_wiki_collect_20261203/h3/junyimei/FlashKDA').rglob('cfbi-decode-decision-record.json'));raw=f.read_bytes();doc=json.loads(raw);kda='https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json'
 items=doc['budget_table']['api_instances']['b300'];assert [(v['threads'],v['registers'],v['ctas_per_sm'],v['static_smem'],v['dynamic_smem']) for v in items]==[(256,128,2,8192,0),(256,40,6,8192,0)]
 lookup=list(entries(D/'r08_b_flash_missing.tsv'))
 for q in lookup:
  a=int(q['pointer'].split('/')[-1]);rec=doc['inputs']['ncu'][a];assert rec['sha256']==q['publisher_sha256'] and rec['name']==q['publisher_filename']
 assert len(lookup)==6 and len(doc['inputs']['ncu'])==12
 section='''FlashKDA 的 MIT 决策记录给出 B300 上两个具体函数的 occupancy API 结果。两者均为 256 线程/CTA，静态 shared 8,192 B、动态 shared 0 B。主实现 cfbi::rows_kernel 用 128 regs/thread，API 给 2 CTA/SM；参考 cfbi::ref::rows_kernel 用 40 regs/thread，给 6 CTA/SM。按 65,536 个 32-bit 寄存器/SM 粗算寄存器上限，分别是 floor(65,536/(256×128))=2、floor(65,536/(256×40))=6。用这两行检查调整寄存器后**理论驻留能否改变**；要判断活跃 CTA、瓶颈或时延，再对相同函数、输入和冷热窗采集对应 action。作者记录保留的改动顺序是 trims、staged E tile、once-per-row A fragments。[两函数的 API 原行](KDA#L24-L43) · [设备预算和 B300 各实例](../../../../microbench/nvidia/B300/device-query.md#v-990fa547707c) · [参考函数](../../../../microbench/nvidia/B300/device-query.md#api-6075a444b1e3) · [作者的决策依据](KDA#L1451-L1465)

同一 JSON 的 inputs.ncu 列出 12 个文件名及 SHA，其中 B300 六项为 n=1、128 各自的 pos49 cold/warm、pos63 cold。三个固定树均未找到这六个同名原 JSON；可以核对作者留下的名称、哈希和 API 汇总，冷/热计数和逐 PC 指标须等同哈希原件或新采集。公开 BF16 报告及 CycleScope 的计数属于另外的工作负载。[六个 B300 定位](KDA#L1355-L1379)'''.replace('KDA#',kda+'#')
 oldsection=base[BF].split('## 只有作者摘要或路径时怎样保留事实\n\n')[1].split('\n\n[返回 GPU Wiki 目录]')[0]
 changes[BF]=base[BF].replace(oldsection,section)
 changes[DEVICE]=base[DEVICE].rstrip()+'\n\n[由 FlashKDA 两个函数的理论驻留返回报告条件与缺失的冷热窗](../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#other-captures)\n'
 write('example89_origins.tsv','revision source first last interval_sha256',srcproof)
 write('flashkda_sources.tsv','decision_json_sha256 pointer publisher_file_or_value publisher_sha_or_role',[(sha(raw),'/budget_table/api_instances/b300/'+str(i),json.dumps(v,sort_keys=True),'API resource at captured function') for i,v in enumerate(items)]+[(sha(raw),q['pointer'],q['publisher_filename'],q['publisher_sha256']) for q in lookup])
 prev={r['path']:r['after_R18_sha256'] for r in entries(D/'r18_fix_b_pages.tsv')} if (D/'r18_fix_b_pages.tsv').exists() else {}
 out=[]
 for p,s in changes.items():
  assert (W/p).read_text() in (base[p],s) or sha((W/p).read_bytes())==prev.get(p),(p,'changed concurrently')
  assert p!=DEVICE or s.startswith(base[p].rstrip()),p
  if s==base[p]:continue
  (W/p).write_text(s);out.append((p,sha(base[p].encode()),sha(s.encode()),len(base[p].splitlines()),len(s.splitlines())))
 write('pages.tsv','path before_R17_sha256 after_R18_sha256 before_lines after_lines',sorted(out))
 print('changed',len(out))
if __name__=='__main__':main()
