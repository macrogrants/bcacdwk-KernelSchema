"""只复核既有 B300 具名来源。网络材料仅在内存中读到散列、目录与许可定位。"""
import hashlib
import json
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from r09_b_common import D,C,rows,dump

def sha(b):return hashlib.sha256(b).hexdigest()
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'gpu-wiki-evidence-audit','Accept-Encoding':'identity'})
    with urllib.request.urlopen(req,timeout=18) as resp:return resp.read()
def urljson(u):return json.loads(get(u))
def redist(version):return urljson('https://developer.download.nvidia.com/compute/cuda/redist/redistrib_'+version+'.json')

def official(entry):
    num,r=entry; k,u=r['source_id'],r['url']; expected=r['sha256']; flag='本轮复取同一资源'; pointer=u
    try:
        if k in ('cpp','dsl'):
            p=next(x['local_path'] for _,x in rows('r07_a_archives.tsv') if x['permalink']==u);data=Path(p).read_bytes();pointer=p
        elif k in ('cut420','cut440'):
            version={'cut420':'v4.2.0','cut440':'v4.4.0'}[k]
            pointer='https://api.github.com/repos/NVIDIA/cutlass/releases/tags/'+version
            data=get(pointer);j=json.loads(data);assert 'SM103' in j['body'] or 'GB300' in j['body'];flag='独立复读 R7 同一 release JSON 字节与发布项'
        elif k.startswith('nvcc') or k=='cudart':
            v={'nvcc1290':'12.9.0','nvcc1291':'12.9.1','nvcc1320':'13.2.0','cudart':'13.1.1'}[k]
            pointer='https://developer.download.nvidia.com/compute/cuda/redist/redistrib_'+v+'.json'
            pkg='cuda_cudart' if k=='cudart' else 'cuda_nvcc'
            j=redist(v)[pkg]['linux-x86_64']
            assert u.endswith(j['relative_path']) and j['sha256']==expected
            return [k,'发行 manifest 对同名归档 SHA256 相符',pointer,expected,expected,f'r07_a_sources.tsv:{num}']
        else:
            data=get(u) if u.startswith('https:') else Path(u).read_bytes()
        actual=sha(data)
        return [k,flag+('，相符' if expected==actual else '，字节指纹不同，沿用冻结版定位'),pointer,expected,actual,f'r07_a_sources.tsv:{num}']
    except Exception as exc:
        return [k,'本次复取失败 '+str(exc),pointer,expected,'',f'r07_a_sources.tsv:{num}']

def collaborator(entry):
    i,r=entry;u=r['fixed_source_or_issue_snapshot'];name=r['candidate']
    prefix='https://github.com/'
    if not u.startswith(prefix):return [name,'已由版本化 NCU 工具/文档实读',u,'','','']
    seg=u.removeprefix(prefix).split('/');repo='/'.join(seg[:2]);act=seg[2];api='https://api.github.com/repos/'+repo
    try:
        if act in ('issues','pull'):
            endpoint='issues' if act=='issues' else 'pulls';pointer=api+'/'+endpoint+'/'+seg[3];j=urljson(pointer)
            return [name,'争议/建议正文定位；数据附件权利独立',pointer,j['updated_at'],j.get('head',{}).get('sha',''),sha(j.get('body','').encode())]
        rev=seg[3];pointer=api+'/git/trees/'+rev+'?recursive=1';j=urljson(pointer);assert not j['truncated']
        paths={x['path']:x for x in j['tree'] if x['type']=='blob'}
        licenses=sorted(k for k in paths if re.search(r'(^|/)([^/]*LICEN[SC]E[^/]*|COPYING(?:\.[^/]*)?|THIRD_PARTY_NOTICES?[^/]*)$',k,re.I))
        target='/'.join(seg[4:]);scope='同树顶层许可/第三方声明 '+','.join(k for k in licenses if '/' not in k)
        if not any('/' not in k for k in licenses):scope='顶层无明示许可；'+str(len(licenses))+' 个内层许可'
        if target:
            assert target in paths or any(k.startswith(target+'/') for k in paths),(rev,target)
        return [name,scope,pointer,rev,' | '.join(licenses[:20]),str(len(paths))+' files; exact target '+target]
    except Exception as exc:return [name,'本轮端点未复得 '+str(exc),u,'','','']

def main():
    with ThreadPoolExecutor(max_workers=8) as ex:
        off=list(ex.map(official,rows('r07_a_sources.tsv')))
        col=list(ex.map(collaborator,rows('r07_b_candidates.tsv')))
    dump('r09_b_official_recheck.tsv','source_id independently_observed locator frozen_sha256 current_sha256 original',off)
    dump('r09_b_external_recheck.tsv','source independently_observed checked_fixed_endpoint version_or_updated_at scoped_license_locators_or_PR_head count_or_body_hash',col)
    print('official sources',len(off),'candidate endpoints',len(col))
if __name__=='__main__':main()
