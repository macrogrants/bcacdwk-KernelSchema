"""Repair final source URLs and write the formal readers' denominator and crosslinks."""
from r16_a_measurements import *
def main():
    ref='https://github.com/'+remote[L]+'/blob/'+LE+'/kernels/flash-attn/README.md?plain=1#L17-L24'
    pg='microbench/nvidia/RTX-3080-Laptop/attention.md'
    inject('microbench/nvidia/L20/attention.md','相同的 GPU 对照表还可查看 [RTX 3080 Laptop](../RTX-3080-Laptop/attention.md#leet-attention-shapes) 与 [RTX 4090](../RTX-4090/attention.md#leet-attention-shapes) 的原卡读数。','../RTX-3080-Laptop/attention.md')
    ins='microbench/nvidia/B300/instructions.md'
    inject(ins,'<a id="reading-ath-uid"></a>\n\n## 怎样解释 ATH 查不到的 B300 条目？\n\n固定版本 `4b36474c3b9525e96d13427d5a241792c306bb60` 的正式 `bash b300kb/tools/query.sh verify --group anchors` 通过三项检查。原生对象含 6,177 个探针带及 42 个 pending-review，共 6,219 个。已由正式 verb 返回 4,902 个不同 UID；尚有 1,317 个身份未定。差额分属 chip/page 1、chip/quantity 11、compute/cell 587、compute/component 1、compute/quantity 224、sync/cell 415、sync/quantity 77、formats/quantity 1。已知对象含用户上报、导航、推导、原测和静态资料，应继续区分来源与用途。返回上限、同义折叠和节选使“搜索未命中”不足以判定未经测量；后续以具体工程问题、正式分页或获准导出补充。原授权读者可查单条 `get <UID>`。','id="reading-ath-uid"')
    changed=[(r['page'],int(r['replacements']),r['correction']) for r in rows('r16_a_link_edits.tsv')] if (D/'r16_a_link_edits.tsv').exists() else []
    for top in ('hardware','microbench'):
        for p in (W/top).rglob('*.md'):
            before=p.read_text();s=before
            for pattern,new,label in [
                (r'/5cb28f6c9056389d6d32d98541618f5fd515d836/claude/skills/','/5cb28f6c9056389d6d32d98541618f5fd515d836/.claude/skills/','固定 FlyDSL 对象的隐藏目录'),
                (r'github.com/NVIDIA/cutlass//blob/','github.com/NVIDIA/cutlass/blob/','固定 CUTLASS blob 路径'),
                (r'(https://github\.com/[^\s)\]]+?\.md)#L(\d+)',r'\1?plain=1#L\2','Markdown 来源的逐行视图')]:
                s,n=re.subn(pattern,new,s)
                if n:changed.append((p.relative_to(W).as_posix(),n,label))
            if before!=s:p.write_text(s)
    totals=Counter()
    for pp,count,label in changed:totals[pp,label]+=count
    out('r16_a_link_edits.tsv','page replacements correction',[(pp,count,label) for (pp,label),count in sorted(totals.items())])
if __name__=='__main__':main()
