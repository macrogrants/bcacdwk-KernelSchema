"""Record the cuLA absolute time and comparison denominators at their actual release rows."""
import sqlite3
from r16_a_research import *
r='reference-projects/cuLA';rev[r]=locks[r]['sha'];remote[r]=locks[r]['url'].removeprefix('https://github.com/').removesuffix('.git')
lic=source(r,'LICENSE')[1];rights[r]='Apache-2.0' if 'Apache License' in ' '.join(lic[:5]) else 'MIT' if 'MIT License' in ' '.join(lic[:5]) else ''
assert rights[r]
def main():
    files=['BENCHMARK_GB200.md','BENCHMARK_GB200_CUDA_130.md','BENCHMARK_GB300.md','BENCHMARK_H200.md','BENCHMARK_KDA_DECODE_GB200.md','BENCHMARK_KDA_DECODE_H203E.md']
    body=['<a id="cula-comparison-denominators"></a>','','## 改变环境或 tensor layout 时如何核准 cuLA 对照的分母？','','只在给定环境内计算同一任务的 FLA/cuLA 比。T=1 的 Lightning Attention decode 采用 BF16、H=64、D=128。下表保留同一 kernel-only 窗的时间，wrapper 的计时见本页对应原卡段。GB200 的两份数据同时改变了 CUDA、PyTorch 构建和 FLA 版本，单凭差值无法归因于 CUDA。','']
    db=sqlite3.connect('file:/tmp/kernel-wiki-r16-b-1000.sqlite?mode=ro',uri=True);rs=[];pg='programming/cuda-cpp/attention-measurement-windows.md'
    for idx,p in enumerate(files):
        b,s=source(r,p);env='，'.join(re.sub(r'\*\*','',s[4].removeprefix('> ')).split('  |  '));ref=re.search('attention (v[0-9.]+)',s[6])
        if ref:env+='，FLA '+ref[1]
        if idx<=2:
            body+=['### '+env,'',*mdtable(['B','FLA ms','cuLA ms','作者比值'])]
        else:body+=['### '+env,'']
        for n in ([143,144,145,146,147,28,54,127] if idx<=2 else [53] if idx==3 else [11,12]):
            line=s[n-1];tag='cula-window-'+slug(p.removesuffix('.md'))+'-'+str(n)
            if n in range(143,148):
                v=[a.strip().replace('**','') for a in line.strip('|').split('|')]; assert len(v)==4
                body+=['| <a id="'+tag+'"></a>'+' | '.join(v)+' |']
                if n==147:body+=['',link(r,p,135,147,'同窗原表及计时合同'),'']
            else:
                z=re.search(r'avg=([\d.]+)x.*?min=([\d.]+)x.*?max=([\d.]+)x',line);assert z
                title={28:'KDA 固定长度，H=64、D=128、BF16，10 组',54:'KDA 变长，H=64、D=128、BF16，18 组',127:'Lightning Attention 均匀、偏斜和随机变长，126 组',53:'H200 全融合前向 prefill，作者汇总 28 组',11:'v-last 状态布局',12:'k-last 状态布局'}[n]
                if n==11:body+=['同为单 token（T=1）、K=V=128、H=8/32/64、HV=128、batch 为 1/4/8/16/32/64/128/256，layout 各自对照该运行的 FLA 实现。','']
                body+=['<a id="'+tag+'"></a>','','**'+title+'**：作者给出平均 '+z[1]+'×，最小 '+z[2]+'×、最大 '+z[3]+'×。'+link(r,p,n,n,'原汇总'),'']
            found=db.execute("select i,tab,pos from items where blob=? and n=? and repo=? and axis like '③%'",(b,n,r)).fetchall()
            for i,t,pos in found:rs.append((i,t,pos,r,rev[r],p,b,n,hashlib.sha256(line.encode()).hexdigest(),rights[r],pg+'#'+tag,'实名原机/版本及原例程对照'))
    (D/'r16_a_cula_section.md').write_text('\n'.join(body).strip()+'\n')
    assert len(rs)==29
    out('r16_a_cula_members.tsv','member table physical repo revision path blob original_line sha256 rights reader_primary disposition',rs)
if __name__=='__main__':main()
