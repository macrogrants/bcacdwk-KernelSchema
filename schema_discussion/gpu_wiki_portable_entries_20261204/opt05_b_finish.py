from pathlib import Path
import re
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
def pg(e):return next(P.rglob('E'+str(e)+'-*.md'))
def sub(e,old,new):
    p=pg(e);s=p.read_text();assert old in s,(e,old);p.write_text(s.replace(old,new))
for a in (50013,60003,70003):sub(a,'固该版本','该版本')
sub(50008,'原章按 Orin','作者按 Orin')
sub(60012,'跨父锁合并','跨 CUTLASS 修订使用')
sub(70008,'原章环境为','该版本的环境为')
sub(70001,'nvfp4_gemm_0.py 的四条 TMA 流','NVFP4 GEMM 的四条 TMA 流')
sub(70001,'另一份 “UMMA Pipeline Analysis” 若只有题名，不从其简介补造实现。原章“UMMA Pipeline Analysis”明确记原文章没有正文，所以该两行只作来源。技术依据来自完整 nvfp4_gemm_0.py 的四条数据路径。','当 SFA 或 SFB 的比例向量与 A/B 数据采用不同分组时，分别按各自布局核对该 stage 的字节数和消费位置。')
sub(70001,'它从逻辑参考张量取值。','默认比较将 c_tensor 回读为 FP32，BF16 检查取 atol=tolerance、rtol=0.01。')
sub(50007,'dense_gemm.py 约 1730','稠密 GEMM 教学实现约 1730')
sub(50007,'layout.py 的旧函数名是新版同一 alignment 查询的别名。','该修订为早期的 layout 对齐查询保留函数别名。')
sub(50024,'。排名/评测漏洞归测试边界','；正确性对照应使用实际 expert 分布')
sub(70001,'本次保存的 PTX 第 779 行是组 1 的首个 `scale_vec::2X`，','')
sub(50017,'NVIDIA/cutlass','NVIDIA/cutlass') if 'NVIDIA/cutlass' in pg(50017).read_text() else None
sub(50017,'示例编码给出 A/B/C/D、tile/cluster 和该函数取值域的大小。','示例编码给出 A/B/C/D、tile/cluster 和该函数取值域的大小。在 Toolkit 13.1.0 下同名 GenerateSM100_TensorOp_16b_UMMA_gemm，df18f5e4 接收 1,120 项、f3fde583 接收 2,240 项，两者筛除数都是 0。生成器成员与 tile/cluster 域随修订变化，不能跨版相加为同一菜单。')
sub(60005,'选择器先按累加类型及 A、B 的有序类型对选分支','表的普通/稀疏 SS 和 RS 条件以 e8ecfad7 为准，两版普通 INT8 的对照单列在上表文字附近。选择器先按累加类型及 A、B 的有序类型对选分支')
sub(60005,'两版普通 INT8 的对照单列在上表文字附近。','普通 INT8 另与 37f3a01e 对照。')
# Correct misleading generic leading shape on compact table entries where the runner constructs from params.
p=pg(40011);s=p.read_text();s=s.replace('| f16，DSL 实现=','| 登记 f16，DSL 实现=');p.write_text(s)
# Retain branch context in a separate field even when the original also named other implementations.
import csv
for p in (P/'programming').rglob('*-predicates.tsv'):
    with p.open() as f:
        rr=csv.DictReader(f,delimiter='\t');fields=rr.fieldnames;rs=list(rr)
    touched=False
    for r in rs:
        if r['rule']=='真 / 假的类型' and ' @ ' in r['outcome'] and 'implementation' in r:
            val,impl=r['outcome'].split(' @ ',1);r['outcome']=val;r['implementation']=impl;touched=True
    if touched:
        with p.open('w') as f:
            cw=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');cw.writeheader();cw.writerows(rs)
