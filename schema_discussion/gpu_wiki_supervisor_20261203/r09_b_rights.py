"""复核程序包软件、示例、数据原件以及现场 NCU 许可分别由谁控制。"""
import base64
import csv
import hashlib
from concurrent.futures import ThreadPoolExecutor
from email.parser import BytesParser
from pathlib import Path
from r09_b_common import D,C,rows,dump
from r09_b_sources import sha,get,urljson
from bs4 import BeautifulSoup

def main():
    out=[]
    base=C/'h3'
    checks=[
        ('Moral 发布和实测采集修订','Antoniomv7/gb300-microbench/*/LICENSE','BSD 3-Clause；README 124 / data/README 授予范围按研究仓自身材料，第三方软件依原条款'),
        ('napkin 作者运行和方法','gpu004/napkin-math-gpu/*/LICENSE','MIT；项目根发布的作者数据，未见数据专条；nvbandwidth 工具另查'),
        ('CycleScope 作者模型与登记','CycleScope-project/CycleScope/*/LICENSE','MIT；模型坐标/私有 $A 原测引文身份分开'),
        ('CycleScope 第三方材料','CycleScope-project/CycleScope/*/THIRD_PARTY_NOTICES.md','依派生组件；CUTLASS BSD3；其他软件按其列示条款'),
        ('FlashKDA 项目及自写 decision record','junyimei/FlashKDA/*/LICENSE','MIT；未发布的六个目标 NCU 文件无原件或数据授权'),
        ('CUTLASS 三个固定提交','nvidia/cutlass/*/LICENSE.txt','BSD-3-Clause；python/CuTeDSL 另列 EULA，示例与具体文件头单核')]
    for name,pat,scope in checks:
        for p in sorted(base.glob(pat)):
            b=p.read_bytes()
            assert len(b)>256 and ('LICENSE' in p.name or 'NOTICE' in p.name)
            if 'cutlass/' in str(p):
                assert b'python/CuTeDSL' in b and b'EULA' in b
            out.append([name,str(p),sha(b),len(b),scope,'同版原件在采集区'])
    p=Path('/opt/nvidia/nsight-compute/2025.4.1/LICENSE');b=p.read_bytes()
    assert b'NVIDIA Software License Agreement' in b
    out.append(['NCU 2025.4.1 软件许可',str(p),sha(b),len(b),'安装/使用软件；研究者原报告数据依各发布者。此处只记自写操作方法、原字段、同报告定位','软件留既有安装'])
    for _,r in rows('r08_a_dsl_distribution.tsv'):
        j=urljson(r['official_metadata']);wh=next(x for x in j['urls'] if x['filename']==r['wheel'])
        assert wh['digests']['sha256']==r['verified_official_sha256']
        url=wh['url']+'.metadata';b=get(url);m=BytesParser().parsebytes(b)
        assert m.get_all('License-File')==['LICENSE'] and any('Proprietary' in c for c in m.get_all('Classifier',[]))
        out.append([r['package']+'==4.4.0',url,sha(b),len(b),'核心元数据 Other/Proprietary、License-File: LICENSE；'+j['info']['project_urls']['License'],'固定 wheel 以 R8 SHA256 定位；元数据本轮内存读'])
    spec='82fc4e8c6afa0babb8687793678f615b3b8d793e'
    def nv(p):
        u='https://api.github.com/repos/NVIDIA/nvbandwidth/contents/'+p+'?ref='+spec
        j=urljson(u);b=base64.b64decode(j['content'])
        assert b'Apache' in b if p!='Licenses.txt' else b'MIT' in b
        return ['nvbandwidth 0.10.0 '+p,u,sha(b),len(b),'顶层 Apache-2.0；Licenses.txt 单列外部组件；testcase.cpp 文件头 Apache-2.0','源码未镜像，引用同版方法与坐标']
    with ThreadPoolExecutor() as ex:out.extend(ex.map(nv,['LICENSE','Licenses.txt','testcase.cpp']))
    dump('r09_b_rights.tsv','asset fixed_license_or_metadata_locator sha256 bytes data_and_code_scope retention',out)
    names={'cc','bblog','hgx'};gets={r['source_id']:BeautifulSoup(get(r['url']),'html.parser') for _,r in rows('r07_a_sources.tsv') if r['source_id'] in names}
    anchors=[]
    for l,r in rows('r07_a_locators.tsv'):
        k=r['source_id']
        if k not in gets:continue
        a=r['link'].rsplit('#',1)[1]; tag=gets[k].find(id=a)
        if tag is None:tag=gets[k].find(attrs={'name':a})
        if tag is None:
            anchors.append([k,r['fact_id'],r['link'],r['parsed_section_sha256_or_source_sha256'],'','锚点未命中，按冻结证据复核',l]);continue
        if tag.name in ('a','span') and not tag.get_text(' ',strip=True):tag=tag.parent
        h=sha(' '.join(tag.get_text(' ',strip=True).split()).encode())
        anchors.append([k,r['fact_id'],r['link'],r['parsed_section_sha256_or_source_sha256'],h,'相同' if h==r['parsed_section_sha256_or_source_sha256'] else '摘要不同/解析边界待查',l])
    dump('r09_b_dynamic.tsv','source_id fact original_anchor R7_digest R9_normalized_digest reproducibility R7_locator_line',anchors)
if __name__=='__main__':main()
