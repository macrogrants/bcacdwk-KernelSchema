from r15_b_common import *
from r15_b_profile import table
from r11_a_operators import fixed
import ast
K=D.parents[1]
def reading(name,src):
 if 'grouped_gemm_masked' in name:return '取两个 expert，令第一个有效行数为 0，第二个有效行数介于 0 与容量之间。在 D 预填哨兵，只对第二组有效前缀算 A 乘 B 转置；执行后既查结果又查所有无效行仍是哨兵。改变 expected_m 不改变参考的有效行数。'
 if 'grouped_gemm' in name:return '令相邻两个分段边界相等，构造空 expert，再给下一个 expert 与前一个明显不同的权重。逐行按真实段的 expert 与该组 B 收缩 K，核边界行。采用每行 group ID 的入口时须按原 ID 分组。'
 if 'gemm' in name:
  if 'bf16_nvfp4' in name:return '合成一行仅低半字节非零的权重并给相邻 K16 组不同 scale。该参考调用的 swizzled=False；先核两组解码，再比较写回 out 及返回的 out。'
  if 'fp8_scaled_gemm' in name:return '取跨 128 边界的 A 行和 B 权重块，令相邻 scale 为不同的二次幂。展开后以 FP32 规约；在最终转换前比较参考，能区分把 B 的二维缩放误用为每行缩放。'
  if name=='bf16_gemm':return '用两个彼此不同的 B 行与同一 A 行求点积。令 C 非零并保留调用前副本，分别测试 alpha 和无 C 两个分支；函数原位写 D，参考返回 None。'
  return '相邻 K32 scale 设为不同值，构造 A、B 的非零分量只在第二组相遇。先在 FP32 中按该组的两个 scale 还原点积，再按调用约定处理 alpha/C 和输出转换；交换 scale 顺序应当改变结果。'
 if name.endswith('fused_moe'):
  return '让两个 expert 都路由到同一个 token，并令两个路径的权重不同。分别算完第一次投影、激活、第二次投影后乘各自路由分数再求和。另给一个 expert 零 token，可检出把 index_add 累加写成覆盖以及空段越界。'
 if name.startswith('fmha_') or name.startswith('mla_'):
  if 'mxfp8_qkv' in name:return '分开给 Q、K、V 的 K32 scale，不共用 Q/K 与 V 的页表。固定 Q/K、只改变 V 的 scale 时应先检查输出随 V 改变；LSE 由 logits 决定。输出由传入的 tensor 接收。'
  if 'qkpv' in name:return '用两个相近 logits 和幅值不同的 V。参考在给定 pv_mode 下独立处理概率的转换与 PV；先比较 softmax 的归一化，再核最后写回的 out。'
  return '用一条请求含两个有效 KV、第二条只含一个的合成页表，给不同物理页的 V 不同值。逐请求按有效长度求 softmax，检查另一请求的页没有进入分母。'+('此参考在写 LSE 时除以 ln 2，输出对应 log2；验证需用相同底数。' if '/ math.log(2)' in src else '对可选 LSE，按该题调用时的输出约定复核对数底。')
 if name.startswith('dual_cache') or name.startswith('paged_'):
  return '固定一个有效索引，再给一个被屏蔽的索引；分别改变这两项对应的 cache 行，只有有效项应改变输出。带 sink 时把它的指数加入 softmax 分母，而该额外项不带 V。' if 'sink' in src else '固定一条请求的有效 KV 索引，改动另一页的值，再比较输出是否保持不变。另验 bmm1 与 bmm2 的缩放位置。'
 if 'postconv_mtp' in name:return '每段有效 token 数为 1–8，接受长度从 1 起，在原 slot 表按 accepted−1 选旧 state。构造含无效 slot 和正 slot 的输入，逐 token 核输出及正目标 slot 写回；保留一份原始 state 以发现误覆写。'
 if 'conv_mtp' in name:return '令 accepted=2，使卷积历史取 accepted−1 的偏移。逐步更新卷积缓存与 QKV，随后核每个 token 的 recurrent 输出和对应 state。通过交换两组历史槽可检出错误使用第 0 槽。'
 if 'gdn_decode' in name:return '在有两条有效 slot 的单步输入分别初始化不同 state，比较卷积历史、门控输出和更新后的 state。仅比较 out 会漏掉下一 token 才会暴露的状态错写。'
 if 'gdn_prefill' in name:return '令两条序列带不同 initial_state，按 cu_seqlens 逐条做递推。先比较所有 token，再比较 final_state；含尾块的输入尤其容易揭出 padding 改写了最后状态。'
 if 'kda' in name:return '比较 output 和被原位更新的 initial_state；打开 checkpoint_every_n_tokens 后另查每个 checkpoint。改变最后不足一个块的长度，有助于发现状态提前写回。'
 if name=='fa4_prefill':return '令两个 query head 共享一个 KV head，按页表重建 KV，并让同一序列前后两个 query 的因果边界不同。分别核两个输出头的可见位置。'
 if name=='fa4_decode':return '两条请求使用不同长度并交换页序，用原 bmm1/bmm2 scale 求参考，分别验证窗口外 token 被屏蔽以及各请求写到正确的 out。'
 if name=='qsa_prefill':return '给同一请求两条有效稀疏下标和一个无效下标，先 mask 再归一。重放 graph 前复位 ticket/tbase 并检验输出更新，保留 eager 测试的证据层级。'
 raise KeyError(name)
def run():
 ps={(r['batch'],r['operator']):r for r in allrows('r11_a_operator_paths.tsv')}; proof=[]
 for i,r in rows('r11_a_operators.tsv'):
  key=r['operator'];b=r['batch'];dest=oper(key,b);p=ps[b,key];root=K/r['root'];path=root/('problem/reference.py' if b=='20261030' else 'reference.py')
  src=fixed(path).decode();t=ast.parse(src);fc=next(n for c in t.body if isinstance(c,ast.ClassDef) and c.name=='Model' for n in c.body if isinstance(n,ast.FunctionDef) and n.name=='forward')
  calls=', '.join(n.arg for n in fc.args.args if n.arg!='self'); assert calls.replace(' ','')==r['forward_operands']
  returns=sorted({ast.unparse(n.value) if n.value else 'None' for n in ast.walk(fc) if isinstance(n,ast.Return)})
  ret='原位写缓冲区，返回 None' if returns==['None'] else '返回 '+code(', '.join(returns)) if all(len(s)<70 for s in returns) and not any('self.' in s for s in returns) else '按该 forward 的分支返回结果，验收同时检查原位输出和状态'
  back=p['bound_callable'] or p['actual_forward_calls'];shas=hashlib.sha256(src.encode()).hexdigest();tag='acceptance-'+slug(key)
  material=[region(dest,tag)+'\n\n**输入和输出控制。** '+reading(key,src), '此题参考 '+ret+'。传参顺序为 '+code(calls)+'。固定原包 '+code(r['root'])+'，参考 `'+path.name+'` 第 '+str(fc.lineno)+'–'+str(fc.end_lineno)+' 行，SHA-256 '+code(shas)+'。','候选正常入口 '+code(p['source_file'].split(r['root']+'/')[-1])+':'+p['source_forward_line']+'，连接到 '+code(back)+'。'+('构建入口 '+code(p['build_entrance'])+'。' if p['build_entrance'] else '')+'验收为 '+r['acceptance']+'。'+('采集 2025.4.1.0 的同树历史窗可按 case 核对。'+link(dest,PR.rpartition('/')[0]+'/l20d-capture-accounting.md#'+slug(key),'本题每窗 launch 与 CSV 行') if r['collector'] else '这个入口的执行证据限于该批原验收。') ]
  sub(dest,'\n\n'.join(material));proof.append([i,b,key,r['root'],str(path.relative_to(K)),shas,fc.lineno,fc.end_lineno,dest.split('#')[0]+'#'+tag])
 dump('r15_b_operator_contracts.tsv','source_line batch operator candidate_root reference_path reference_sha256 start end primary',proof)
if __name__=='__main__':run()
