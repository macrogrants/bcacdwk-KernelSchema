"""Reopen collections from the fixed public repositories and retain conditions in the evidence ledger."""
from r15_b_publish_reader_conditions import place
from r15_b_publish_core import *
from r15_b_release_triage import OPEN,ROLE,UNSURE,READ,SCOPE
from r03_b_source import g,POOL
from decimal import Decimal as N
import io,shlex,json
page_name='programming/cuda-cpp/attention-measurement-windows.md'
def run():
    fi='reference-projects/flashinfer';leet='reference-projects/LeetCUDA'
    commits={r['repo']:r['rev'] for r in allrows('r09_b_h1_locks.tsv')}
    t='benchmarks/samples/sample_testlist_output.txt';c=t[:-3]+'csv'
    def read(repo,p):return g(POOL/repo,'show',commits[repo]+':'+p).decode()
    def oid(repo,p):return g(POOL/repo,'rev-parse',commits[repo]+':'+p).decode().strip()
    csvrows=list(csv.DictReader(io.StringIO(read(fi,c))));lines=read(fi,t).splitlines()
    cs=oid(fi,c);ts=oid(fi,t);check=[]
    def add(tb,key,repo,p,blob,n,state,d,why,action,conditions=''):
        check.append((tb,key,repo,commits[repo],p,blob,n,state,d,why,action,conditions))
    records=allrows('r03_b_flashinfer_b200_join.tsv');runs=allrows('r03_b_flashinfer_b200_runs.tsv')
    assert len(csvrows)==len(records)==111
    for i,(z,r)in enumerate(zip(records,csvrows),2):
        n=int(z['stdout_perf_line']);header=int(z['run_header_line']);argv=lines[int(z['argv_line'])-1];assert '--routine '+r['routine'] in argv and z['backend']==r['backend'] and z['gpu']=='NVIDIA_B200'
        text=lines[n-1];em=re.search(r'^\[PERF\]\s+(\S+?)\s*::\s*median time ([\d.eE+-]+) ms; std ([\d.eE+-]+) ms; achieved tflops ([\d.eE+-]+) TFLOPs/sec; achieved tb_per_sec ([\d.eE+-]+) TB/sec',text)
        assert em and r['backend'].startswith(em[1])
        for actual,rounded in zip(('median_time','std_time','tflops','tb_per_sec'),em.groups()[1:]):
            true=N(r[actual]);display=N(rounded);assert abs(true-display)<=N('0.5')*N(10)**display.as_tuple().exponent
        tag='b200-fp4-tuning' if header in (143,155) else 'b200-prefill-length' if header in (3,29) else 'b200-graph-fallback' if header in (52,76,722,735,748,761,775) else ''
        state=READ if tag else OPEN
        why=r['routine']+' / '+r['backend']+' / '+(r['case_tag'] or '无 tag')+'；作者固定 B200 原窗 median '+r['median_time']+' ms，std '+r['std_time']+' ms'
        options={k:v for k,v in r.items() if k not in ('repro_command','median_time','std_time','tflops','tb_per_sec','backend')and v not in ('','None')}
        add('r03_b_flashinfer_b200_join.tsv',i,fi,c,cs,i,state,page_name+'#'+tag if tag else '',why,'按同一 run/输出合同在有关例程页解释该观察；单次记录不外推其他卡或独立收益',json.dumps(options,sort_keys=True)+' | stdout '+ts+':'+str(n)+' | argv '+str(z['argv_line']))
    for i,r in enumerate(runs,2):
        n=int(r['run_header_line']);args=lines[int(r['argv_line'])-1];assert r['gpu']=='NVIDIA_B200'
        if r['perf_rows']=='0':
            errors=[lines[int(x)-1] for x in r['error_lines'].split(',')];assert 'routing_logits must be bfloat16' in ' '.join(errors) or 'cos_sin_cache should be float32' in ' '.join(errors)
            state=READ;d=page_name+'#b200-rejected';why='没有 PERF；原运行的 dtype 拒绝单独可判'
        elif r['warning_lines']:
            warnings=' | '.join(lines[int(x)-1].removeprefix('[WARNING] ') for x in r['warning_lines'].split(','))
            state=READ;d=page_name+('#b200-prefill-length' if n in (3,29) else '#b200-graph-fallback');why='本次 run 实际给出警告 '+warnings
        else:state=ROLE;d='';why='此运行登记仅另索引相应已打印的 PERF，每个原窗口已逐 CSV 行独立登记，run 没有单独错误或告警。'
        add('r03_b_flashinfer_b200_runs.tsv',i,fi,t,ts,n,state,d,why,'查原参数和真实 backend，不把 run 头计为第二次测量',args[args.find('--routine'):])
    a=orig(fi,t,143,166,'同形状及两次真实运行')+' · '+orig(fi,c,20,25,'完整精度的六行')
    place(page_name,'b200-fp4-tuning','B200 样例中开启 autotune，三个 FP4 后端是否都变快？',
          'FlashInfer 0.6.2 在 NVIDIA_B200 上的两条命令只切换 autotune。两者 M/N/K=512/1024/7168，NVFP4、128×4 SF layout、BF16 输出，A、B 的 uint8 末维均为 3584。CSV 中位数从 ms 换成 µs 后，cuDNN 为 9.152→9.1355，CUTLASS 为 10.176→9.936，TRT-LLM 为 11.840→14.048。这个形状的最后一项增加约 18.65%。样例 stdout 的三位小数会让前两条 cuDNN 时间都显示 0.009 ms，须用同行 CSV 计算。原 std 描述各自样本波动，细小的中位数差还需要独立重复；TB/s 是 benchmark 算量，DRAM 硬件计数另取同次报告。'+a+'。')
    place(page_name,'b200-prefill-length','同标称 1024 的 paged 与 ragged prefill，可以用同一个有效长度吗？',
          'B200 的 Llama paged 例为 B=1、Q/KV heads=64/8、D=128、BF16 causal、page size=16。随机实际长度为 103，KV 有 7 个有效页索引。fa2、cuDNN、trtllm-gen 各得 11.616、20.448、10.416 µs；fa3 被版本对 CC 10.0 的检查跳过。ragged 的 DeepSeek 例是 B=16、Q/KV heads=128/128、QK/VO 维度=192/128，平均实际长度 327，fa2/CUTLASS/cuDNN 得 507.7125/515.7455/291.505 µs。它们的工作量不同。原命令允许 refcheck 的结果不匹配后继续运行；先核具体样本的输出，再用这些窗口比较后端。该版还把旧名 trtllm-gen-native 重定向到 trtllm-native。'+orig(fi,t,3,27,'paged 的 shape、索引和警告')+' · '+orig(fi,t,29,51,'ragged 的请求条件')+'。')
    place(page_name,'b200-graph-fallback','请求了 graph 或给了旧后端名，这份 B200 样例实际走了哪条路？',
          'NVFP4 量化在 BF16、M=1024、K=4096、global_scale=1 下，128×4、8×4、128×4+PDL 的中位分别为 7.9835、8.000、8.031 µs。启用 shuffle 得 3708.8235 µs：CSV 的 no_cuda_graph 仍为 False，但 stdout 明示这条路径禁用 graph。该差值同时含路径和计时方式变化，不能当成 shuffle 的单指令开销。M=2048、K=8192 的 128×4 另得 13.8085 µs。'+orig(fi,t,722,785,'每次命令、shape 与实际回退')+'。\n\n同一套件的 paged decode 是 B=16、平均有效 KV 长度 501，五个后端 fa2/fa2_tc/cuDNN/trtllm-gen/trtllm-native 的中位数分别为 50.480/21.8245/15.152/13.504/13.488 µs。旧别名在运行中提示将改名。MLA 的 Q 则拆为 512 个 NoPE 与 64 个 RoPE 分量，page size=32。fa3 因 CC 10.0 被跳过，只得到 native 与 fa2 的 24.3205/39.1525 µs。两种 wrapper 的参数和可用后端要分别核。'+orig(fi,t,52,100,'两个 decode 的参数、告警与有效后端')+'。')
    place(page_name,'b200-rejected','运行命令后没有 PERF，是零时长还是参数被拒绝？',
          'B200 样例有三次输入合同错误。一个 MoE 路径给了 FP32 routing_logits，而后端要求 BF16；两次 RoPE 的 cos_sin_cache 需要 FP32，其中一次使用 interleave，输入 Q/K 用 BF16，另一组用 FP16。修复应针对报错的那一项；只有新运行确实给出 PERF 才能比较时长。'+orig(fi,t,224,238,'MoE 类型错误')+' · '+orig(fi,t,1116,1140,'两份 RoPE 错误')+'。')
    leets=allrows('r03_b_leetcuda.tsv');src={}
    counts=Counter()
    for i,r in enumerate(leets,2):
        p=r['readme'];bl=r['doc_blob'];n=int(r['source_line'])
        if bl not in src:src[bl]=read(leet,p).splitlines();assert oid(leet,p)==bl
        old=src[bl];line=old[n-1];entry=r['technical_identifier'];state=UNSURE;d='';why='原 README 时间行未独立对上该次板型、控制组或完整验数';step='从同一个日志块恢复输入和真实卡名、测窗、baseline 与正确性检验。';cfg=''
        if r['kind']=='作者已勾选的实现':
            assert re.search(r'\[[xX]\]',line);state=ROLE;why='作者勾选实现的源码目录；当前原子没有运行结果，代码及实测各自另有原位。';step='独立签名、对齐、真实调用和正确性按源码/测窗另判。'
        elif p=='kernels/mat-transpose/README.md' and 'validate False' in line:
            assert 'out_original' in line;state=READ;d=page_name+'#wrong-transpose';why='转置对照中原矩阵本身被标记 validate False，不能用于选择合格转置。'
        elif p=='kernels/flash-attn/README.md':
            header=next(l for l in reversed(old[:n]) if 'Warmup:' in l);cmd=next(l for l in reversed(old[:n]) if l.startswith('python3'));cfg=header.strip('-')+' | '+cmd
            assert 'time:' in line
            if n in (145,146,147,148,162,163,164,165,175,176):
                state=READ;d=page_name+'#laptop-stages';why='原形状与同族 stage 对照。'
            else:state=OPEN;why='作者 attention 原件 '+cfg.split('|')[0]+'；'+line.split(':')[0].strip()+'，'+line.split('time:')[-1].strip();step='按同一设备、输入、组织与 stage 写进受控比较；显示几个值不等于完整输出正确。'
        elif p=='kernels/gelu/README.md' and n in (33,34,35,36,37):
            state=READ;d=page_name+'#wrong-transpose';why='同输入观测到的 FP16 极小输出差，速度表只印少数元素。'
        add('r03_b_leetcuda.tsv',i,leet,p,bl,n,state,d,why,step,cfg)
    lf='kernels/flash-attn/README.md';att=read(leet,lf).splitlines()
    # Preserve stage-specific values for every example designated as read above.
    data=[]
    for n in (145,147,162,164,175):
        block=next(v for v in reversed(att[:n])if 'Warmup:'in v).strip('-')
        pre=att[n-1].split(':')[0].strip().replace('stage1','stage1/2');extract=lambda v:re.search(r'time:\s*([\d.]+)ms',v)[1]
        data.append([block.split(', Warmup')[0],pre,extract(att[n-1]),extract(att[n]),orig(leet,lf,n,n+1,'同窗')])
    place(page_name,'laptop-stages','同一份 attention 的第二个 stage 会改变哪一种 split 的时间？',
          'RTX 3080 Laptop 的这些作者命令均热身 1 次、计 10 次。普通 split-Q 和让 Q/K/V 共用 shared 的 split-Q，在 D=64 下改变 stage 后的方向可以不同。D=512 的标题写 H=48，实际命令和打印配置都为 H=8，表里取后两者。要检验误差需从 reference 比对全张量。\n\n'+table(['实际配置','实现','一级 ms','二级 ms','原证'],data))
    place(page_name,'wrong-transpose','实现打印了时长，如何先排除数值错误？',
          'LeetCUDA 转置示例的 16 个 out_original 时间行都打印 validate False：它们保留的是原矩阵，不能当成验证通过的转置。非方阵可用 A[i,j]=i×N+j 检查 B[j,i]，同时核输出尺寸与所有哨兵。在另一份 GELU 例，S=2048、K=4096 的首个 FP16 输出，标量/x2 与 torch 是 −0.08197021，而 x8 及 pack 是 −0.08251953。作者只展示部分元素；若只据时间选实现会漏掉这个差异。'+orig(leet,'kernels/mat-transpose/README.md',40,53,'转置的负对照')+' · '+orig(leet,'kernels/gelu/README.md',23,37,'GELU 的实际输出')+'。')
    dump('r15_b_release_benchmark_review.tsv.gz','input_table physical repo commit path blob line editorial_state reader_primary proposition next_step conditions',check)
    print(Counter((z[0],z[7])for z in check))
if __name__=='__main__':run()
