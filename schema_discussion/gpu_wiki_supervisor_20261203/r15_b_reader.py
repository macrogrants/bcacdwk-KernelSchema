from r15_b_common import *
from r15_b_assert import url,source
from r03_b_source import valid_license
from r13_b_routes import excluded
from collections import defaultdict
def run():
 look={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')}
 jobs=defaultdict(dict)
 for i,r in rows('r13_b_questions.tsv.gz'):
  for ln in unpack(r['physical_underlying_starts']):jobs[r['underlying_table']][ln]=r
 out={}; groups=defaultdict(dict)
 for t in ('r11_a_cutlass_manual.tsv','r11_a_project_docs.tsv','r11_a_last_facts.tsv.gz','r11_a_generated_facts.tsv.gz'):
  for ln,r in rows(t):
   rr=jobs[t][ln];dest=rr['primary'];k=(t,ln);repo=r['repo'];p=r.get('path',r.get('document',''));bl=r.get('blob',r.get('doc_blob',''))
   if not dest:out[k]=('按审定范围排除',rr['disposition'],'');continue
   if not dest.startswith(('profile/','programming/')):out[k]=('原类交接',rr['disposition'],dest);continue
   if excluded(repo,p) or '/prs/' in p or not valid_license(look.get((repo,p),r.get('actual_file_license',''))):
    out[k]=('排除/受限','父来源、文件许可或第三方摘录不符合独立编程材料条件','');continue
   if t=='r11_a_cutlass_manual.tsv':
    s=r['reader_answer'];n=int(r['first_section'] or 1)
    if '入口/目录' in s or '文档入口' in s and r['table_rows']=='':out[k]=('排除导航','该页是章节入口，没有独立技术命题','');continue
    txt=s;topic='versioned-manuals'
   elif t=='r11_a_project_docs.tsv':
    txt=r['technical_reading'];n=int(r['section_line'] or 1);topic='library-contracts'
    if '项目导航、协作约定或第三方 PR' in txt:out[k]=('排除导航','项目或第三方协作定位','');continue
    if '示例或项目接口。以原文具名' in txt or '按实际章节与列出的类型' in txt or 'doc/API' in txt:
     if not r['source_api_with_lines'] and not r['version_with_lines']:out[k]=('待核','尚需独立判定该文其他可写语义或仅导航','');continue
     out[k]=('待核','接口/版本字样本身不能回答实际行为，需要进一步读原文','');continue
    if r['version_with_lines']:txt+=' 当时文档的版本标记为 '+code(r['version_with_lines'])+'。'
   elif t=='r11_a_generated_facts.tsv.gz':
    sid=r['html_line_ids'].split(',')[0].split('-')[0];n=None;topic='doxygen-historical-source';subj=r['subject'];txt=(code(subj)+'。'+r['reading'])
   else:
    n=int(r['line']);topic='library-api-shapes';subj=r['subject'];tag=r['kind'];line=source(repo,bl)[n-1]
    if tag=='结构化 API 参数':
     txt='接口字段 '+code(subj)+' '+r['scoped_fact'].replace('声明的 dtype/形状/类型','采用的 dtype、形状或元素类型为')+'。这是此接口声明的返回或输入表示。'
    elif tag=='实际调用的入口' and len(subj)<145:
     txt='入口 '+code(subj)+' '+r['scoped_fact']+'。静态转调只能确定调用链，不证明一次指定输入实际运行。'
    elif tag=='类型声明' and len(subj)<145:txt='在本实现 '+code(subj)+'。'+r['scoped_fact']+'。'
    elif tag=='返回对象合同' and not re.match(r'^该函数显式返回 (ret|self|out|result|True|False|None)$',r['scoped_fact']) and len(r['scoped_fact'])<165:txt=code(subj)+'：'+r['scoped_fact']+'。'
    else:out[k]=('待核','原提取仅给章内阈值、返回标记或类型名称，需核调用范围','');continue
   group=(dest,topic);sk=(bl,p,n if n is not None else sid,txt);groups[group].setdefault(sk,[]).append((t,ln,repo))
 for (dest,topic),gg in groups.items():
  base=dest.split('#')[0];stack=base.split('/')[1];pgbase=base.rpartition('/')[0]
  for j,batch in enumerate(chunks(sorted(gg.items(),key=lambda x:(x[0][1],str(x[0][2]),x[0][0])),85),1):
   pg=pgbase+'/'+topic+'-'+slug(dest.split('#')[1])+('-'+str(j) if len(gg)>85 else '')+'.md';o=[]
   for (bl,p,n,msg),lst in batch:
    a='source-'+sh(bl+p+str(n)+msg)[:14];repo=lst[0][2];linksrc=url(repo,p,n) if isinstance(n,int) else url(repo,p,1).split('#')[0]+'#'+n
    o.append(region(pg,a)+' '+msg+' ['+Path(p).name+'，'+str(n)+']('+linksrc+')')
    for t,ln,repo in lst:out[t,ln]=('正文或实证归并','独立原件与技术语义',pg+'#'+a)
   page(pg,{'versioned-manuals':'CUTLASS 固定手册中的运算合同','library-contracts':'按固定项目版本理解接口','library-api-shapes':'接口的参数、形状和实际转调','doxygen-historical-source':'归档 Doxygen 中的历史类型与约束'}[topic]+('（'+str(j)+'）' if len(gg)>85 else ''),'先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。','\n\n'.join(o),dest);sub(dest,link(dest,pg,real_title(pg))+'。')
 dump('r15_b_R11_specific.tsv.gz','table physical status reason primary',([*k,*v] for k,v in sorted(out.items())))
if __name__=='__main__':run()
