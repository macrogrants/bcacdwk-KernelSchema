"""R13 editorial addresses. These addresses are underneath the approved four hierarchies."""
import re
from pathlib import PurePosixPath
from r09_b_common import D, rows, dump

def pg(stack, topic): return f'programming/{stack}/{topic}.md'
def nc(arch, version, topic): return f'profile/nsight-compute/nvidia-{arch}/{version}/{topic}.md'
MX=pg('cuda-cpp','b300-mxfp4-gemm')
CPP=pg('cute-cpp','b300-blockscaled-gemm-layout')
DSL=pg('cute-dsl','b300-blockscaled-gemm')
ISA=pg('ptx','b300-blockscaled-mma')
SASS=pg('sass','b300-blockscaled-mma')
WRAP=pg('ptx','instruction-wrappers')
PTXC=pg('ptx','operand-and-synchronization-contracts')
CUTEOPS=pg('cute-cpp','layout-and-pipelines')
DSLOPS=pg('cute-dsl','layout-and-pipelines')
CUDA=pg('cuda-cpp','launch-and-data-movement')
OPT=pg('cuda-cpp','kernel-optimization')
KERN=pg('cuda-cpp','target-selection')
HIST={'cuda-cpp':pg('cuda-cpp','historical-techniques'),'ptx':pg('ptx','historical-techniques'),'cute-dsl':pg('cute-dsl','historical-techniques')}
PR=nc('sm103','2025.4.1.0','b300-mxfp4-gemm')
BF=nc('sm103','2025.4.0.0','b300-bf16-gemm')
CP=nc('sm103','2025.4.0.0','b300-async-copy')
H100=nc('sm90','2025.1.1.0','h100-pcie-throughput')
MIC='microbench/nvidia/B300/'
CARD='hardware/nvidia/B300_hardware_datasheet.md'
def a(page, frag): return page+'#'+frag
def oper(name,batch=''):
 if name=='mxfp4_gemm': return a(MX,'input-contract')
 if name in ('fa4_prefill','fa4_decode','qsa_prefill','gdn_prefill'):
  return a(pg('cute-dsl','operator-entry-points'),name.replace('_','-'))
 if 'moe' in name: topic='moe-routing-and-combine'
 elif name.startswith(('gdn','kda')): topic='recurrent-state-contracts'
 elif name.startswith(('fmha','mla','paged','dual_cache')):topic='attention-cache-contracts'
 else: topic='grouped-and-quantized-gemm'
 return a(pg('cuda-cpp',topic),name.replace('_','-'))

def technique(x):
 if x in ('mixed-precision','packed-math','specialized-units'): return 'precision'
 if x in ('async-exec','prefetch','mlp','reduce-sync','software-pipeline','warp-specialization'):return 'pipeline'
 if x in ('arithmetic-intensity','fusion','recompute','tiling','reg-blocking'):return 'reuse'
 if x in ('bank-conflict','cache-residency','coalescing','vectorize'):return 'memory'
 return 'parallelism'

PROFILE_TAG={'launch':a(PR,'launch'),'read':a(BF,'one-launch'),'hotspots':a(CP,'traffic-window'),'decision':a(BF,'classifier'),'traffic':a(BF,'gemm-hot'),'scheduler':a(BF,'scheduler'),'resources':a(BF,'occupancy'),'sol':a(BF,'metrics'),'window':a(BF,'replay-controls'),'old-h100':a(H100,'same-launch'),'old-amd':a(H100,'other-tools'),'old-timeline':a(H100,'other-tools'),'old-sm120':a(H100,'other-cards'),'other-h100':a(H100,'other-cards'),'history':a(H100,'other-cards')}
P8={1:a(CPP,'atom-selection'),2:a(CPP,'atom-selection'),3:a(CPP,'example-89'),4:a(ISA,'build-target'),5:a(DSL,'compiled-modules'),6:a(DSL,'compiled-modules'),7:a(DSL,'compiled-modules'),8:a(DSL,'compile-target'),9:a(DSL,'input-contract'),10:a(MX,'reference-check'),11:a(MX,'input-contract'),12:a(MX,'dispatch'),13:a(DSL,'input-contract'),14:a(ISA,'f8f6f4-accumulator'),15:a(ISA,'two-cta-lifecycle')}
aliases={}
def norm(old):
 if not old or not old.startswith(('programming/','profile/','hardware/','microbench/')): return ''
 page,_,frag=old.partition('#')
 dest=old
 if page.endswith('l20d-operator-contracts.md'): dest=oper(frag.replace('-','_')) if frag else ''
 elif frag.startswith('p8-') and page.startswith('programming/'):dest=P8[int(frag[3:])]
 elif page==MX:
  if frag.startswith('t-'):dest=a(OPT,technique(frag[2:]))
  elif frag=='example-89':dest=a(CPP,'example-89')
  elif frag in ('build-target','tensor-map'):dest=a(KERN,'target-evidence') if frag=='build-target' else a(CUDA,'copy')
  elif frag in ('inputs','nvfp4-library-comparison'):dest=a(MX,'input-contract')
 elif page==ISA:
  if frag.startswith('m-wf-') or frag=='m-technique-lever':dest=a(OPT,'diagnostic-selection')
  elif frag.startswith('m-instr-'):dest=a(SASS,'opcode-model')
  elif frag in ('target','architecture-selection'):dest=a(ISA,'build-target')
  elif frag in ('tmem-lifetime','tmem-lifecycle'):dest=a(ISA,'two-cta-lifecycle')
  elif frag in ('f8f6f4-readback','tmem-readback'):dest=a(ISA,'f8f6f4-accumulator')
  elif frag in ('q-code','formats','reference-notes'):dest=a(SASS,'opcode-model')
  elif frag in ('source-spellings','isa-rules','operand-forms','mma-i8'):dest=a(ISA,'operands')
 elif page==DSL:
  if frag in ('target','release-support','versioned-sources'):dest=a(DSL,'compile-target')
  elif frag in ('block-scale-format','source-contracts'):dest=a(DSL,'input-contract')
 elif page==CPP and frag=='scale':dest=a(CPP,'scale-layout')
 elif page.endswith('/kernel-configuration.md'):dest=a(CPP,'layout-and-partition')
 elif page.endswith('/correctness.md'):dest=a(CUDA,'validation')
 elif page==KERN:
  if frag=='kernel-resources':dest=a(CUDA,'resources')
  elif frag in ('versioned-sources','source-contracts'):dest=a(KERN,'target-evidence')
 elif page==SASS:
  if frag in ('opcode-table','mnemonics','measurement-model'):dest=a(SASS,'opcode-model')
  elif frag=='target':dest=a(SASS,'same-cubin')
 elif page==BF and frag=='dram':dest=a(BF,'gemm-hot')
 elif page.endswith('b300-reference.md'):dest=a(BF,'active-cycles') if frag!='capture' else a(BF,'other-captures')
 elif page.startswith('profile/') and page not in (PR,CP,BF,H100):dest=a(H100,'other-tools' if not page.startswith('profile/nsight-compute/') else 'other-cards')
 elif old==CARD+'#topology':dest=a(CARD,'interconnect')
 elif old==MIC+'memory.md#p2p-matrix':dest=a(MIC+'memory.md','p2p')
 if dest and dest!=old: aliases[old]=dest
 return dest

def spans(nums):
 nums=sorted(set(nums))
 out=[]
 for n in nums:
  if out and out[-1][1]+1==n:out[-1][1]=n
  else:out.append([n,n])
 return ','.join(str(l) if l==h else f'{l}-{h}' for l,h in out)
def unpack(s):
 for r in s.split(','):
  if not r:continue
  lo,_,hi=r.partition('-')
  yield from range(int(lo),int(hi or lo)+1)
def histkey(r):
 src=r['original_target'].split('/')
 stack='cute-dsl' if 'cutedsl' in src else 'ptx' if re.search(r'\b(?:tcgen\w*|tmem|ptx|sass|mma|wgmma)\b',r['problem_or_heading'],re.I) else 'cuda-cpp'
 t=r['problem_or_heading']+' '+r['selfwritten_reading'][:100]
 if re.search(r'tail|error|round|oracle|correct|reference|rounding|错误|误差|reference|对拍|尾块',t,re.I):group='correctness'
 elif re.search(r'load|store|stride|cache|align|copy|tma|bank|memory|scale|layout|访存|对齐|排布',t,re.I):group='memory'
 elif re.search(r'barrier|wait|sync|mbar|pipeline|warp|stage|并行|同步',t,re.I):group='scheduling'
 else:group='implementation'
 return a(HIST[stack],group)
