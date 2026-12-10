"""Verify all selected source spans, extract their normal callers and distinguish computation from presentation."""
import ast,html
from r16_a2_core import *
from r16_a2_footprints import Visitor
PAGE='programming/cuda-cpp/attention-measurement-windows.md'
Q='programming/cute-dsl/operator-entry-points.md'
N='profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-resource-and-rollup-checks.md'
facts={r['fact']:r['primary'] for r in rows('r16_a2_scope_facts.tsv')}
chapters={
'utils.py':(PAGE,'同一份 cuLA 工具中的相对误差与 event 毫秒怎样复算？','计时用同一 rep 的 begin/end event 计毫秒；setup_fn 在 begin 之前。空表返回 0，mean 对所有样本求均值，iqr_mean 在样本数大于 2 时先排序取 [n//4:3*n//4]。ncu 或 sanitizer 模式的通用助手将 warmup/rep 设为 1/1。误差先把 ref/out 转 FP32，按 diff 算 max、mean 和 RMS；relative RMS 除以 RMS(ref)+1e−8。relative max 通常除以 max(abs(ref))，带 rhs 的变体除以 max(abs(out))，分母≤0 时 _relative_max 返回 0。这是各 wrapper 选择的返回值，比较时保留元组顺序。'),
'bench_kda_decode.py':(PAGE,'KDA 解码怎样将 reset、state 布局和统计分开？','同一配置下分别建立 cuLA 的 v-last、k-last 和 FLA 的 v-last closure，setup 闭包复原各自状态，计时与输出/状态比较分开。k-last 的结果须重排到 v-last 再比；速比两列共用 FLA 分子。报告保存设备、Torch/CUDA、N/H/HV/K/V、warmup/rep，列里的均值是已算 speedup 的平均，不是两个平均时间的商。'),
'bench_intracard_cp.py':(PAGE,'预测 intracard CP 与原基准实际执行分别观察什么？','预测先用 seq_lens 的 exclusive cumsum、num_sms、H 和 BT 检查开关，未通过返回 (False,0)。通过后由最大序长、序列数计算子段长度并返回 split_info 与 total_subseqs。执行路径在同一输入开/关 CP，output_final_state=False；计时一对 CUDA event 包围 n_iters 次执行，再除以 n_iters。预测的子段数不证明实际时长。'),
'bench_checkpointing_ssu.py':(PAGE,'checkpointing SSU 的 graph、eager 和 CUPTI 三种微秒窗口如何区分？','graph 路径先 eager 触发 autotune，再把 warmup 和逐次 external event 对捕获到同一图，replay 一次；reset 与可选 L2 flush 在各自 begin 前。eager 每次同步后取 elapsed_time×1000。CUPTI 两个 callback 分别请求 8 MiB buffer、读取活动记录与 correlation ID；同一 run closure 的每次 launch 仍要按活动种类/关联窗口归并。median 用 statistics.median，P95/P99 为排序后索引 int(.95n)/int(.99n)。格式化、tee、文件输出沿已有样本，不增加采集。'),
'bench_ssu_sweep_mtp.py':(PAGE,'MTP 的 NCU 单次返回值能否当成零毫秒？','这里用保留 stride 的 state 副本、预分配 out 和公共 kwargs，分别适配 Triton/FlashInfer。ncu 分支只调用一次后同步并返回 0.0 占位；常规分支在 dry_run=100 ms 后测重复操作，返回样本 median（ms），RuntimeError 用 infinity 标记。中间状态槽位、cache_steps、Philox 与 disable_state_update 必须随这条路径传递。'),
'bench_ssu_sweep_sol.py':(PAGE,'SSU 的 SOL 分母如何随中间状态缓冲和 z 改变？','bytes 用 tensor 大小计读写。输出按 x 形状，带 intermediate buffer 时写被索引的中间状态，否则按读入状态大小计回写；这是算法流量模型。FLOPs 以 B×T×H×D 为外层，逐个 dstate 计状态更新 3 和归约 2，另计预处理 7、D*x 累加 2、存在 z 时另加 5。峰值按设备表的 SIMT FP32 和带宽分别折算。模型字节和等价 FLOPs 均不代表报告测得的 DRAM 字节或 tensor-core 指令。'),
'source_metrics.py':(N,'逐 PC、行和文件为何不能对同一列一律求和？','先固定 action 与匹配的 counter。placement 以 source_ref 判可归属，有 SASS 但无源码的留在 in_cubin_no_source，cubin 外的进入独立桶。相对地址仅在 base 已知且 pc≥base 时可算。按指令保留实例值，line/file 只累计可加指标，并记录不同地址覆盖；缺 counter 对应 None。文件汇总要与相应行和无归属项核对；排序、摘要或关联 ID 自身不产生采样。'),
'ncu_utils.py':(N,'从原 action 取实例、PC、launch 身份和规则时有哪些缺值？','safe/safe_many 取当前 action 的可用值或默认值；per_instance_values 与各类 per-PC 读取须核 metric 存在、实例数、相关 ID 和可转换的数值，不能用普通实例 ID 冒充 PC。cubin 基址、逐地址 SASS 和源码映射都允许缺失。加法先查 metric 枚举、失败再用名称与单位；百分比、平均或速率不能直接按文件相加。launch_identity 记录实际 action 的 launch 维度、kernel 与 ordinal；rule_speedups 来自已有 rule results。'),
'cross_entropy.py':(Q,'交叉熵的前后向各自消费哪些编译参数？','从公开 autograd 调用沿 forward/out、compile 与 kernel 核 logits/target 的 shape、dtype、ignore_index 与 reduction；反向用保存的 lse、target 与上游 dloss。reduce 的均值分母、输入/输出类型和线程/cluster 选择分别回原 wrapper 与构造。'),
'softmax.py':(Q,'Softmax 前向与反向如何在同一版本独立分派？','包装层分配输出并处理空张量，非空才进各自 compile。forward 使用行最大值与指数和；backward 还读取 Y 和 dY，按行归约后产生 dX。两个类各自计算 threads_per_row、cluster_n 与所需临时存储；切换 N 或设备后不能从 forward 的 cluster 推 backward。'),
'topk.py':(Q,'TopK 的前后向在什么层检验 k 与 N？','前向入口要求二维、支持浮点 dtype、0<k≤N；非空构造另断言 N/k 各为二次幂，k≤128、N≤4096。indices 是 Int32。后向构造核 k≤N 和 k≤32768，按 N 设线程数并检查选取的向量宽度整除；正常 backward 通过保存的 indices 将梯度写回 dx，softmax 路径还需 values。'),
'reduce.py':(Q,'行归约何时选择 warp、block 或 cluster？','满 warp 且满足类型/运算条件，Int32 的 add/max/min 可走 redux，SM100 family 的合格 Float32 max/min 另有路径，其余用 warp_reduction。block 的 lane 0 汇总各 warp，cluster 还依赖 mbarrier/phase 与远端值。row_reduce 和在线 softmax 只在给出 reduction_buffer 且多 warp/cluster 时走跨组，online 路径在更大公共 maximum 下重标各自分母；可选返回 exp_x。')}
def simple(n):return ' '.join(ast.unparse(n).split())
def kids(n):
    for x in ast.iter_child_nodes(n):
        if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):continue
        yield x;yield from kids(x)
def role_for(name):
    return name.split('.')[-1] in {'print_report','write_markdown_report','summary','default_report_path','build_parser','print_section','_print_row','_parse_args','_sort_rows','_val','_tie','_digest','_enum_name_map','_resolve','_kernel_demangled','_Tee','write','flush','close','get_env_info','get_gpu_name','_has_ncu_report','_locate_ncu_report','_import_ncu_report','normalize_gpu_type'} or name.startswith('_Tee.')
def run():
    ents=list(rows('r16_scope_max2_source_entities.tsv.gz'));files=defaultdict(list);out=[]
    assert len(ents)==229 and sum(r['H1_overlapping']=='0' for r in ents)==161
    for r in ents:files[r['repo'],r['commit'],r['path'],r['blob']].append(r)
    assert len(files)==15
    for (repo,rev,p,expected),items in files.items():
        bl,ls=original(repo,rev,p);assert bl==expected;raw='\n'.join(ls);base=Path(p).name
        if base not in chapters:
            for r in items:
                a,b=int(r['first']),int(r['last']);s='\n'.join(ls[a-1:b]);assert digest(s)==r['source_sha256']
                key='C-conv-roles' if 'convnd' in base else 'C-swizzle' if 'swizzle' in base else 'P-LDSM';why='按编译原件和三种方向的宿主探针核 A/B/C 参数' if key=='C-conv-roles' else '按真实 shared 写入/lane 读出或宿主分派核条件与边界'
                out.append((repo,rev,p,bl,a,b,r['source_sha256'],r['named_entity'],r['H1_overlapping'],READ,facts[key],why,'',s[:350],'',ref(repo,rev,p,a,b)))
            continue
        tree=ast.parse(raw);vis=Visitor();vis.visit(tree);funcs=[z for z in ast.walk(tree) if isinstance(z,(ast.FunctionDef,ast.AsyncFunctionDef))]
        pg,title,intro=chapters[base];tagbase='native-method-'+tag(Path(base).stem);table=[]
        for r in items:
            a,b=int(r['first']),int(r['last']);assert digest('\n'.join(ls[a-1:b]))==r['source_sha256'];name=r['named_entity'];matches=[z for z in funcs if z.lineno==a and z.end_lineno==b and '.'.join(t.name for t in vis.scopes[z])==name];assert len(matches)==1,(p,a,b,name)
            f=matches[0];sub=list(kids(f));calls=[z for z in sub if isinstance(z,ast.Call)];returns=[simple(z.value) if z.value else 'None' for z in sub if isinstance(z,ast.Return)];conditions=[simple(z.test) for z in sub if isinstance(z,(ast.If,ast.Assert))];callees=list(dict.fromkeys(simple(z.func) for z in calls))
            parents=[];short=f.name;scope=vis.scopes[f][:-1]
            for z in ast.walk(tree):
                if not ((isinstance(z,ast.Name) and z.id==short and isinstance(z.ctx,ast.Load)) or (isinstance(z,ast.Attribute) and z.attr==short and isinstance(z.ctx,ast.Load))):continue
                ctx=vis.scopes[z];parent=vis.parents.get(z)
                if isinstance(z,ast.Attribute):
                    rec=simple(z.value)
                    if scope and isinstance(scope[-1],ast.ClassDef) and rec not in ('self','cls',scope[-1].name) and not short in ('reset','write','flush','close'):continue
                    if rec in ('self','cls') and not any(q in ctx for q in scope):continue
                if isinstance(z,ast.Name) and scope and isinstance(scope[-1],ast.FunctionDef) and scope[-1] not in ctx:continue
                if isinstance(parent,ast.Call) and parent.func is z:use='call'
                elif isinstance(parent,ast.Return):use='returned callable'
                else:use='callback/value'
                parents.append(('.'.join(t.name for t in ctx) or '<module>',z.lineno,use))
            if not parents and short in ('forward','backward') and scope and isinstance(scope[-1],ast.ClassDef):
                for z in ast.walk(tree):
                    if isinstance(z,ast.Call) and simple(z.func)==scope[-1].name+'.apply':parents.append(('torch.autograd.Function.apply',z.lineno,'autograd callback'))
            if not parents and short=='__init__' and scope:
                for z in ast.walk(tree):
                    if isinstance(z,ast.Call) and simple(z.func)==scope[-1].name:parents.append(('.'.join(t.name for t in vis.scopes[z]) or '<module>',z.lineno,'constructor'))
            if not parents and scope and isinstance(scope[-1],ast.FunctionDef):parents=[(scope[-1].name,scope[-1].lineno,'enclosing callback factory')]
            public=not parents
            read=ROLE if role_for(name) else READ;anc=tagbase+'-'+str(a);ad=pg+'#'+anc
            result='、'.join(callees[:6]) if callees else '无调用'
            ovs=[x for x in returns if len(x)<=155 and 'print(' not in x]
            shows=next((x for x in ovs if x not in ('None','True','False')),ovs[0] if ovs else '')
            if not shows:
                if any(x.endswith(('.store','store')) for x in callees):shows='写入输出 storage'
                else:shows='按原作用域执行'
            ctrl=[s for s in conditions if len(s)<=150]
            caller='；'.join(dict.fromkeys(q[0]+' L'+str(q[1]) for q in parents[:5])) or ('模块导出 '+name if not scope else '本类型的入口 '+name)
            doc=(ast.get_docstring(f) or '').split('\n')[0];desc='该版本实际读 '+result+'；返回/动作 '+shows
            table.append('| <a id="'+anc+'"></a><code>'+html.escape(name)+'</code> | '+html.escape(caller).replace('|','&#124;')+' | <code>'+html.escape((' / '.join(ctrl[:2])+' → ' if ctrl else '')+shows).replace('|','&#124;')+'</code> | ['+str(a)+'–'+str(b)+']('+ref(repo,rev,p,a,b)+') |')
            out.append((repo,rev,p,bl,a,b,r['source_sha256'],name,r['H1_overlapping'],read,ad,desc,json.dumps(parents,ensure_ascii=False),json.dumps([returns,conditions,callees],ensure_ascii=False),('本模块无直接调用；保存模块导出/框架入口，未声称该实体运行过。' if public else ''),ref(repo,rev,p,a,b)))
        wiki_section(pg,tagbase,title,intro+'\n\n<details>\n<summary>原函数、直接消费与分支</summary>\n\n| 原函数 | 同文件调用/框架入口 | 选取的条件与返回 | 固定原文 |\n|---|---|---|---|\n'+'\n'.join(table)+'\n\n</details>')
    assert len(out)==229
    save('r16_a2_entity_229_dispositions.tsv.gz','repo revision path blob first last source_sha256 named_entity H1_overlapping status primary method native_consumers returns_conditions_calls limitation source_url',out)
    print(len(out),Counter(q[9] for q in out))
if __name__=='__main__':run()
