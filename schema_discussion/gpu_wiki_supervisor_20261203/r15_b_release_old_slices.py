from r15_b_publish_core import *
from r15_b_release_triage import OPEN,ROLE,UNSURE,READ,SCOPE,content_lines,is_navigation
from r03_b_source import Objects,LIVE
from collections import Counter,defaultdict
def run():
    registered=dict(rows('r03_b_old_sections.tsv'));legacy={r['r13_line']:r for r in allrows('r15_b_history_intervals.tsv.gz')};objs=Objects(LIVE);cache={};status={r['r13_line']:r for r in allrows('r15_b_release_old_review.tsv')};ct=Counter();ex={};meta=[]
    for n,r in rows('r13_b_sections.tsv.gz'):
        a=registered[int(r['r11_section_line'])];p=a['path'];blob=a['blob'];lo=int(r['start']);hi=int(r['end'])
        if blob not in cache:cache[blob]=objs.read(blob).splitlines()
        text_=cache[blob][lo-1:hi];flat=' '.join(l.strip() for l in text_);assert sh('\n'.join(text_))[:16]==r['fingerprint']
        feature=a['kind'];step='';n0=str(n)
        if not r['admissible_parents']:st=SCOPE;step=r['disposition']
        elif n0 in status:
            st=status[n0]['status'];step=status[n0]['decision']
        elif is_navigation(text_):
            st=ROLE;step='逐原行只有标题、链接或分隔，链接目标与正文分别判断'
            status[n0]={'r13_line':n0,'status':ROLE,'decision':step,'next_check':'','primary':''}
        elif legacy[n0]['state']=='有据排除/语法归并':
            step=legacy[n0]['basis'];st=SCOPE if '非目标前端' in step else ROLE
        else:
            st=UNSURE
            if feature=='表行定位':step='恢复完整列名、原单位及表前的设备/基线；可读的数字尚须核与现有主行的条件。'
            elif feature=='代码块定位':step='区分原代码、示意和可运行工件；核当前固定头/输入的实际类型、调用方向和可观察结果。'
            elif re.search(r'\b(?:TFLOPS|GB/s|TB/s|latency|wall\s*time|speedup|faster|slower)\b|μs',flat,re.I):feature+='／测量或比较';step='确认原卡、负载、比较基线和计时边界；无原报告时仅保留作者自述。'
            elif re.search(r'\b(?:SM_?\d{2,3}|tf32|FP[468]|nvfp4|bfloat16|ue8m0|mbarrier|wgmma|tcgen05)\b',flat,re.I):feature+='／型别、目标或指令';step='用版本化头、实际输入与最短产物核特化、dtype、数值或完成协议。'
            else:step='按固定旧章和本区间重建上下文，检查是否有一条现有主行尚未涵盖的适用条件。'
        key=(st,a['old_tree'],p,blob,feature,step);ct[key]+=1;ex.setdefault(key,(n,lo,hi))
        meta.append((n,st,feature,step))
    objs.close();dump('r15_b_release_old_review.tsv','r13_line status decision next_check primary',([r[k] for k in ('r13_line','status','decision','next_check','primary')]for r in status.values()))
    dump('r15_b_release_old_slices.tsv.gz','editorial_state commit path blob feature decision_or_next_check old_intervals first_r13_line start end',([*k,n,*ex[k]]for k,n in sorted(ct.items())))
    dump('r15_b_release_old_projection.tsv.gz','r13_line status feature next_check',meta)
if __name__=='__main__':run()
