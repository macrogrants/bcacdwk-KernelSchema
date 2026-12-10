from pathlib import Path
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
def edit(rel, moves):
    p=P/rel
    t=p.read_text()
    for old,new in moves:
        assert t.count(old)==1,(rel,old)
        t=t.replace(old,new)
    p.write_text(t)
edit('examples/operators/fmha_contract.py', [('    for key, scale in', '''        for paired in (False, True):
            out = [math.nan]
            result = half_attention(out, None, rounding, return_lse=paired)
            if paired:
                assert result[0] is out and result[1] is None
            else:
                assert result is out
            label = "(out,None)" if paired else "out"
            print(f"{name} no_LSE_buffer returned={label} out={out[0]}")
    for key, scale in''')])
edit('examples/operators/moe_rounding.py', [('def route(score, *, round_fc1=True, late_score=False):','def route(score, *, round_fc1=True, late_score=False, round_hidden=True, round_fc2=True):'),('    weighted = bf16(fp32(activation * score))\n    return bf16(fp32(1.5 * weighted))','''    weighted = fp32(activation * score)
    if round_hidden:
        weighted = bf16(weighted)
    fc2 = fp32(1.5 * weighted)
    return bf16(fc2) if round_fc2 else fc2'''),('def write_token(y, scores):','def write_token(y, scores, **rounding):'),('total + route(score)','total + route(score, **rounding)'),('    print(f"routes={tuple(route(s) for s in scores)} BF16_y={y[0]} returned={result}")','''    print(f"routes={tuple(route(s) for s in scores)} BF16_y={y[0]} returned={result}")
    for scores, omitted in (((0.05, 0.30), "round_hidden"), ((0.05, 0.35), "round_fc2")):
        correct, control = [math.nan], [math.nan]
        write_token(correct, scores)
        write_token(control, scores, **{omitted: False})
        print(f"scores={scores} BF16_y={correct[0]} without_{omitted}={control[0]}")''')])
edit('examples/operators/mxfp4_writeback.py',[('    # Give the axes distinct values', '''    # Change only the low-nibble byte pair at k=32 of the last A row.
    # Its second K32 contribution is 52. Use an aliased C to check the tail epilogue.
    tail_bytes = a_bytes[:16] + bytes([0x62]) + a_bytes[17:]
    tail = decode_row(tail_bytes, [1, 2] + [1] * 6)
    products[-n:] = matrix_product([tail], [b] * n)
    d = [2.0] * (m * n)
    writeback(products, d, alpha=0.25, c=d)
    assert d[:-n] == [9.0] * ((m - 1) * n)
    assert d[-n:] == [15.0] * n
    print(f"tail payload control alpha=0.25 old_C=2 body={d[0]:g} tail={d[-1]:g} tail_elements={n}")

    # Give the axes distinct values'''.replace('low-nibble byte pair','packed byte'))])
edit('examples/operators/README.md',[('最后的坐标对照用','在同一合法形状，单独把 A 最后一行的第 17 个 packed 字节从 0x42 改为 0x62。该组贡献变为 4+48=52。令 alpha=0.25、旧 C=D=2，前 128 行的每个元素为 9，最后一行的 128 个元素全为 15。漏写尾行会留下 2，错误复用首行则会得到 9。\n\n最后的坐标对照用'),('这时只返回原 out。','这时只返回原 out。若根本没给 LSE 缓冲，return_lse=False 返回 out，True 返回 (out,None)，两种调用都写 out，不会自行分配可返回的 LSE。'),('返回 None。\n\n[源码](moe_rounding.py)','返回 None。\n\n两个额外对照保持激活、FC2 权重和写回类型不变。分数 (0.05,0.30) 的正确 y 为 0.384765625，单独略过第二次舍入得 0.3828125。分数 (0.05,0.35) 的正确 y 为 0.4375，单独略过第三次舍入得 0.439453125。最后一个控制用两路相加，使 FC2 后舍入的差异在最终 BF16 输出上可见。\n\n[源码](moe_rounding.py)')])
f=lambda id:next(P.rglob(id+'-*.md')).relative_to(P)
edit(f('E50002'),[('False 只返回 out。','False 只返回 out。若 lse=None，True 返回 (out,None)，False 仍返回 out。这个参考入口要求传入可写 out。'),('逐 token/head FP8 只提供 out','可观察的四种组合取决于两件事：是否提供缓冲决定能否写出 LSE，return_lse 决定返回单个对象或二元组。逐 token/head FP8 只提供 out')])
edit(f('E50004'),[('再回写 BF16。','再回写 BF16。在同一构造下，分数改成 (0.05,0.30)，两路的正确 y=0.384765625，单独省去加权激活后的 BF16 舍入则为 0.3828125。用 (0.05,0.35) 得 y=0.4375，若把 FC2 的未舍入值直接合并则为 0.439453125。')])
edit(f('E50001'),[('另外的 2×3 标量','同一形状的尾行对照只将 A[128] 的第 17 个字节换成 0x62，使末行点积从 28 变为 52。令 alpha=.25、C 与 D 别名且初值为 2，前 128 行的 16,384 个值应为 9，尾行的 128 个值应为 15。另设的 2×3 标量'),('例如 N=128 时 K=32 在此拒绝 |','''例如 N=128 时 K=32 在此拒绝 |
| K=64 可以用哪条路？ | N=128、K=64 可通过形状检查，K 不能被 256 整除，先将两侧解量化为 BF16 再做 GEMM。后备实现按 M≤16、≤32、≤64、>64 分别选 16×64、32×64、64×64、128×128 的 CTA tile |
| K=256 可以走 native 吗？ | 上述检查通过且设备主版本至少为 10 时，分派到 native block-scaled 路径。M=129 仍合法，最后一个不满 tile 的行必须写回。单条 Ultra MMA 的 K96 是指令几何 |''')])
