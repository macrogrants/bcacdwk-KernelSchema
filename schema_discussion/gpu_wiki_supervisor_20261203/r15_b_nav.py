from r15_b_common import *
def run():
 s=(SAMPLE/'README.md').read_text().replace('# GPU Wiki · B300 样章','# GPU Wiki').replace('这组页面从','B300 专题从');o=(OLD/'README.md').read_text();s+='\n'+o[o.index('## 按实际算子查合同'):o.index('按工具或旧卡查报告时')]
 cards=defaultdict(list)
 for r in allrows('r13_a_pages.tsv'):
  p=r['page'];vendor=p.split('/')[1]
  if p.startswith('hardware/'):cards[vendor].append(link('README.md',p,Path(p).stem.replace('_hardware_datasheet','')))
  else:cards['microbench'].append(link('README.md',p,' / '.join(p.split('/')[2:]).replace('.md','')))
 s+='\n## 查现有型号与测法\n\n'
 for k,v in cards.items():s+='**'+({'microbench':'按卡和测量问题','nvidia':'NVIDIA 卡档','amd':'AMD 卡档'}.get(k,k))+'**　'+' · '.join(v)+'\n\n'
 s+='## 按采集器和权限回源\n\n'+link('README.md',H100+'#same-launch','H100 PCIe，NCU 2025.1.1.0 的 roofline 范围')+'。'+link('README.md',BF+'#active-cycles','B300，NCU 2026.1.1.0 作者登记的七个 suite 与 500 个 active.max 参考窗')+'。'+link('README.md',BF+'#classifier','用字段、分母和缺值复核瓶颈标签')+'。\n\n公开资料保留项目、提交、技术行或厂商原章节。ATH 内容按原授权以正式 UID 回证。历史算子页中的验证结论、文件标识和冻结版本供已有原包访问权的读者复查，原输入与时长保留在原系统。CUDA C++、CuTe C++、CuTe DSL、PTX、SASS 分别记接口、源码或实际构建层的证据。报告的采集器在路径上，本机复导的版本列在正文。\n'
 put('README.md',s)
if __name__=='__main__':run()
