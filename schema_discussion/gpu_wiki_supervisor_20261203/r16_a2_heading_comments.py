from r16_a2_core import *
def run():
    known={(r['path'],int(r['line'])) for r in rows('r16_a2_tree_headings.tsv.gz')}
    contents={160:'修改这段 FlyDSL 生成文本的 pipeline_fragments',205:'这里增加四个 v8bf16 loop-carried iter_args',254:'range_constexpr(128) 的完整展开扩大优化器输入',263:'用 scf.for_ 保留循环体以控制 IR 规模',281:'嵌套 scf.for_ 的各自 yield 与所在块的终结约束',304:'写死 MAX_NT 的上界',314:'用动态 NT 作为迭代边界'}
    out=[]
    for r in rows('r16_scope_max2_old_unindexed_lines.tsv.gz'):
        p=r['path'];n=int(r['original_line'])
        if '标题' not in r['source_role'] or (p,n) in known:continue
        bl,ls=original('@old',OLD,p);assert p.endswith('/flydsl/chunk-gdn-pitfalls.md') and n in contents and digest(ls[n-1])==r['raw_line_sha256'] and bl==r['old_blob']
        out.append((p,bl,n,r['raw_line_sha256'],ls[n-1],contents[n],r['previous_r13'],r['next_r13'],OUT,'FlyDSL/MLIR 教程代码注释归非指定实现前端；不是本轮 CuTe DSL/PTX 的 API 或 GPU 计时。',ref('@old',OLD,p,n-2,n+3)))
    assert {r[2] for r in out}==set(contents)
    save('r16_a2_seven_source_comments.tsv','path blob line sha256 comment local_operation preceding_r13 following_r13 status reason source_context',out)
if __name__=='__main__':run()
