from r16_b_common import *
from r16_b_release import READ
from r16_b_history import P
import ast,dataclasses
Q='reference-projects/quack';F='reference-projects/flash-attention';DT='programming/cute-dsl/layout-and-pipelines.md';FS='programming/cute-dsl/operator-entry-points.md'
def run():
    c=connect();revs=roots();out=[];trials=[];rf='AI/register_spilling_sm100.md';nf='docs/sm120_ncu_profiling.md'
    for fn in [rf,nf]:
        objs={r['blob'] for r in c.execute('select blob from items where repo=? and path=?',(Q,fn))};assert len(objs)==1
        ls=lines(Q,objs.pop())
        if fn==rf:
            assert '11264 > 10752' in ls[50];assert 48*96+48*128==10752 and 88*128==11264
            tag='gather-register-release';dest=DT;rows=[(9,11),(49,51)]
            append(DT,tag,'不带 C 的 SM100 gather GEMM 为什么卡在 setmaxregister_increase','QuACK 的 gemm_dgated 同时开 colvec_reduce 和 gather_A 时，3 个 warpgroup、12 个 warp、384 个线程共享寄存器预算。作者报告静态机器码出现 90 条 STL/LDL，关掉 colvec_reduce 的对照为零；这是静态指令数。gather_A 关闭时原 kernel 只用 2 个 warpgroup。三组路径给 epilogue 增到 256，另外两组各降到 120，按每线程额度相加为 496，在作者该三组预算 504 以内。实际释放还取决于每个 warp 是否执行到 decrease。C 为空时，若 epi_load warp 把 decrease 放在读取 C 的编译分支内，两个供给组合计只释放 48×96+48×128=10,752 个寄存器，而 epilogue 需要 88×128=11,264 个，仍缺 512。将 decrease 移出可选 C 的分支，再分别验 C 为空与非空两条路径。[原调查、资源分配与缺失的 warp]('+url(Q,revs[Q],rf,5,55)+')')
        else:
            tag='rtx5060-rms-pingpong';dest=P;rows=[(104,107),(193,199)]
            assert '3.441 ms' in ls[103] and '3.348 ms' in ls[106]
            append(P,tag,'RTX 5060 的 RMS epilogue 计时支持改 pingpong 默认值吗','QuACK 用 RTX 5060 8 GB、BF16、4096³、cluster=(1,1)、dynamic persistence。预热 500 ms，每次调用再 warmup 2，七次 CUDA event 取第二小；独立做三次调用，再从三个代表值取最好和次好，单位 ms。\n\n| MMA tile | pingpong 关：最好 / 次好 | pingpong 开：最好 / 次好 |\n|---|---|---|\n| 128×64 | 3.441 / 3.444 | 3.338 / 3.339 |\n| 64×128 | 3.461 / 3.469 | 3.348 / 3.348 |\n\n要归因，保持同一输入、tile、swap_ab、预热与 persistence，用 ncu --profile-from-start off 配合原脚本 --profile 分开捕获配置。先比每线程寄存器、每 CTA shared 与实占用、活跃 warp/CTA，再核 tensor/memory pipe 与 barrier stall，区分资源压力与 epilogue 串行。原作者把 pingpong=False 更快列作待调查问题，以上四个计时行在该方阵上实际为 True 更快。原记录未给这四行的生产 NCU 版本与可复导报告。[该次测法和四个原行]('+url(Q,revs[Q],nf,88,113)+') · [采集命令与诊断]('+url(Q,revs[Q],nf,143,216)+')')
        for r in c.execute("select * from items where axis like '③%' and repo=? and path=?",(Q,fn)):
            if isinstance(r['n'],int) and any(a<=r['n']<=r['e']<=b for a,b in rows):out.append((r['i'],dest+'#'+tag,READ,Q,revs[Q],fn,r['blob'],r['n'],r['e'],r['phrase']))
    main='flash_attn/cute/interface.py';impl='flash_attn/cute/flash_bwd_sm90.py';test=[];geo={}
    bl=subprocess.check_output(['git','-C',str(POOL/F),'rev-parse',revs[F]+':'+main],text=True).strip();src='\n'.join(lines(F,bl));tree=ast.parse(src)
    selected=next(t for t in tree.body if isinstance(t,ast.FunctionDef) and t.name=='_tile_size_bwd_sm90');klass=next(t for t in tree.body if isinstance(t,ast.ClassDef) and t.name=='BwdConfig')
    methods={c.func.id for c in ast.walk(selected) if isinstance(c,ast.Call) and isinstance(c.func,ast.Name)};assert methods=={'BwdConfig'}
    class Body:
        def __init__(self,**kw):self.__dict__.update({'num_wg':2,'dQ_single_wg':False},**kw)
    ns={'BwdConfig':lambda **kw:{'num_wg':2,'dQ_single_wg':False,**kw}};exec(compile(ast.Module([selected],type_ignores=[]),'fixed-selector','exec'),ns)
    cases=[(64,64,False,False,None),(96,96,False,False,None),(128,128,False,False,None),(128,128,True,False,None),(128,128,False,True,None),(128,128,False,False,128),(128,128,False,False,160),(192,128,False,False,None),(192,192,False,False,None),(256,256,False,False,None)]
    table=['| QK / V head dim | causal / local；sparse Q block | M×N | Q/dO/PdS stages | SdP/dKV/dQ swap | AtomLayout M/N/M | MMA WG；单 WG dQ |','|---|---|---|---|---|---|---|']
    for vals in cases:
        o=ns[selected.name](*vals);d,dv,ca,lo,sp=vals;m,n=o['m_block_size'],o['n_block_size'];stage=[o['num_stages_'+i] for i in ['Q','dO','PdS']];sw=[int(o[k+'_swapAB']) for k in ('SdP','dKV','dQ')];layouts=[o[k] for k in ('AtomLayoutMSdP','AtomLayoutNdKV','AtomLayoutMdQ')]
        table.append(f'| {d} / {dv} | {int(ca)}/{int(lo)}；{sp or "无"} | {m}×{n} | '+ '/'.join(map(str,stage))+' | '+ '/'.join(map(str,sw))+' | '+ '/'.join(map(str,layouts))+f' | {o["num_wg"]}；{int(o["dQ_single_wg"])} |')
        trials.append((revs[F],bl,str(vals),str(o)))
    append(FS,'sm90-backward-shapes','SM90 backward 换 head_dim、窗口或 sparse Q block 后会选哪个 tile','在 FlashAttention 固定入口的 SM90 分支，调用 _tile_size_bwd_sm90 并将返回的 m/n、stage、交换标志和 atom 布局传给 kernel。下表在主机对原选择函数代入实参，0/1 表示关/开。从 96 增至 128 且无 mask 时 M 从 64 变成 80；causal/local 或不能被 80 整除的 sparse Q block 改回 64。sparse Q=160 则保留 80。到 192 时分别核 V 维度以决定 dO stage。线程数为 (MMA WG+1)×128，cluster_size=1，use_2cta_instrs=False。\n\n'+'\n'.join(table)+'\n\n[返回结构和选择分支]('+url(F,revs[F],main,158,237)+') · [正常调用]('+url(F,revs[F],main,1389,1413)+')')
    append(FS,'sm90-backward-grad-dtype','GQA backward 为什么 dK/dV 要用 FP32 暂存','同一 SM90 CuTe DSL 实现检查 Q/K/V/dO 都为相同 FP16 或 BF16；LSE、dPsum 与 dQaccum 为 FP32。每 KV head 只有一个 Q head 时，dK/dV 的类型须等于 Q；共享 KV 的多个 Q heads 共同贡献梯度时，传入的 dKaccum、dVaccum 须为 FP32。相同 shape 的 BF16 缓冲不能代替后者。检查最后还核 Q 与实例构造时的 dtype 一致。[原类型分支]('+url(F,revs[F],impl,170,199)+')')
    for name,a,b,tag in [(main,selected.lineno,selected.end_lineno,'sm90-backward-shapes'),(main,1389,1411,'sm90-backward-shapes'),(impl,183,199,'sm90-backward-grad-dtype')]:
        for r in c.execute("select * from items where axis like '③%' and repo=? and path=?",(F,name)):
            if isinstance(r['n'],int) and isinstance(r['e'],int) and a<=r['n']<=r['e']<=b:out.append((r['i'],FS+'#'+tag,READ,F,revs[F],name,r['blob'],r['n'],r['e'],r['phrase']))
    dump('r16_b_selector_replay.tsv','commit source_blob inputs actual_config',trials);dump('r16_b_extra_facts.tsv.gz','member primary status repo rev path blob start end reason',out);print('additional',len(out))
if __name__=='__main__':run()
