"""Group equivalent failure outcomes for one real caller without separating arguments that form an ordered predicate."""
from r16_b_common import *
from r16_b_python_gates import pg,by_path,repo,esc
import ast,html
def run():
    grouped=defaultdict(lambda:defaultdict(list))
    for r in records('r16_b_flashinfer_conditions.tsv.gz'):grouped[r['path']][r['caller']].append(r)
    outlines={
      'flashinfer/decode.py':'输入 cache 是 uint8 时先确认随块 scale、后端与返回的 LSE 约定；普通半精度 KV 的路径不提供这些信息。',
      'flashinfer/prefill.py':'分别确认 Q、K/V 是 packed tensor、分开的张量还是分页缓存。paged 路径还需要页表和最后一页长度等元数据；不要把 decode 的单 token 维度套在 prefill 上。',
      'flashinfer/mla/_core.py':'DSv4 sparse MLA 校验器要求 head_dim=512，头数在 8、16、32、64、128 内。稀疏索引为 int32，最后一维至少为 128 并能被 4 整除。因此宽 127 与 130 分别会因长度不足与非 4 对齐拒绝；宽 132 只说明这两项通过。',
      'flashinfer/gemm/gemm_base.py':'SM90 的 fp8_blockscale_gemm_sm90 要求 input、weight 二维且 K 对齐 BLOCK_SIZE。若 input 已是 FP8，缺 input_scale、scale 为 BF16 或不在输入设备会分别被拒绝。另一个 mm_mxfp8 验 A/B 为 E4M3，A/B 的 descale 是 uint8，两个接口对 scale 表示的要求不同。',
      'flashinfer/deep_gemm.py':'同一工程可能启用不同编译后端。先逐矩阵核 rank、输入布局、是否已量化和列式 scale 布局，再核该后端与当前设备的版本门禁。',
      'flashinfer/cute_dsl/attention/wrappers/batch_decode.py':'正常 run 调用需要 Q 与 plan 中的 dtype 一致，K 和 V 形状相同、类型匹配，cache 为 rank 4。NHD 视图的后 3 轴依次核所选 page_size、KV 头数、head_dim；交换其中两轴而保持总元素数不变仍会失败。',
      'flashinfer/cute_dsl/attention/wrappers/batch_mla.py':'区分 plan 的静态 head 数、缓存格式与 run 的真实张量。可选 LSE 输出仍须按其自身 dtype 和二维形状核对。',
      'flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py':'根据调用的 SM12x 分发函数核专家、scale、布局和所选 dtype 组合，条件不成立时先按相应入口选择正确的数据表示。'}
    root=['# FlashInfer 输入、布局和后端的拒绝条件','同一版 FlashInfer 的 plan、run 和内部校验器分别处理哪些条件，可从下列八组真实调用回查。每行对应一个调用者，展开后可看到该分支先决条件、同种失败的输入组合与最短源区间。各谓词以执行到该处为前提，任一成立即触发该项异常。assert 项则列调用者必须满足的条件。通过局部检查后仍需验证后端和设备结果。','[注意力和 GEMM 分发](attention-and-gemm-dispatch.md) · [Wiki 入口](../../README.md#by-problem)']
    for path,name in by_path.items():
        if path not in grouped:continue
        root+=['## '+name,outlines[path]]
        for caller,rs in sorted(grouped[path].items()):
            by=defaultdict(list)
            for r in sorted(rs,key=lambda x:int(x['start'])):
                outer=r['enclosing_branches'].split(' / ') if r['enclosing_branches'] else []
                if r['diagnostic']!='assert':outer=outer[:-1]
                by[tuple(outer),r['diagnostic']].append(r)
            parts=[]
            for (outer,diagnostic),rowsX in by.items():
                # Each row has its own anchor and original line even when its visible role is shared.
                flags=' 若 '+' 且 '.join(esc(v) for v in outer)+'，' if outer else ''
                label=('须分别满足' if diagnostic=='assert' else '以下任一条件会抛 '+esc(diagnostic));expr=[]
                for r in rowsX:
                    a=r['primary'].split('#')[-1];n=int(r['start']);u=url(repo,r['revision'],path,max(1,n-2),int(r['end']))
                    expr.append('<a id="'+a+'"></a>'+esc(r['predicate'])+' [原行 '+str(n)+']('+u+')')
                parts.append('- '+flags+label+'。'+'；'.join(expr)+'。')
            root+=['<details>\n<summary>'+html.escape(caller)+'</summary>\n','\n'.join(parts),'</details>']
    (W/pg).write_text('\n\n'.join(root)+'\n')
if __name__=='__main__':run()
