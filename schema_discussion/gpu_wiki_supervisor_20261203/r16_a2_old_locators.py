from r16_a2_db import DB
from r16_a2_core import *
import sqlite3
def main():
    db=sqlite3.connect(DB);db.row_factory=sqlite3.Row
    sr=list(rows('r16_b_old_dispositions.tsv.gz'));nbs=defaultdict(list)
    for r in sr:nbs[r['path']].append((int(r['start']),int(r['end']),r['r13_line']))
    already={}
    for f in ['r16_a2_old_case_dispositions.tsv','r16_a2_old_profile_chapters.tsv']:
        already.update({int(r['r13_line']):r['primary'] for r in rows(f)})
    def locators(s):
        lines=[l.strip().lstrip('- ').strip() for l in s.splitlines() if l.strip()]
        for l in lines:
            t=re.sub(r'(?:!?)\[([^\]]*)\]\((?:[^()]|\([^()]*\))*\)','',l)
            t=re.sub(r'`[^ `]+(?:\.md|\.py|\. cu|\.cpp|\.cuh|\.h|\.json|\.csv|\.ncu-rep)(?::[0-9–-]+)?`','',t)
            t=re.sub(r'https?://[^\s)\]]+','',t)
            t=re.sub(r'\*|\s|[;:,.()\[\]→|—-]','',t).lower()
            if t and t not in {'see','seealso','reference','references','source','sources','original','documentation','related','read','originalsource','sourcelocation','furtherreading','example','sourcecode','referencekernels','relatedreferences'}:return False
            if not re.search(r'\]\(|https?://|\.(?:md|py|h|json|csv|ncu-rep)`',l):return False
        return bool(lines)
    pure_label=re.compile(r'^(?:(?:\d+[.)]\s*)?[-*#]*\s*)(?:(?:the |another |short |simplified |sample |worked |complete |typical |additional |equivalent |example |source |related |key |previous |observed |following |corresponding |fixed |original |generated |recommended |practical |compiled |actual )*(?:example|usage|syntax|pseudocode|pseudo-code|configuration|configurations|pseudocode example|implementation|implementation sketch|flow|source|sources|sample|references|documentation|usage example|output|result|results|input|inputs|outputs|parameters|interpretation|counterexample|pattern|link|links|structure|insight|formula|approach|design|details|comparison|algorithm|note|setup|correct usage|technique|version|characteristics|constraint|constraints|derivation|metrics|steps|key idea|template signature|cuTe dsl equivalent|code example|code sketch|python equivalent|layout|scope|issue|lesson|method|data flow|workflow))\s*[:：]?\s*$',re.I)
    arr=[]
    for r in db.execute('select * from old order by path,lo'):
        s=r['source_text'].strip();clean=s.replace('**','').strip()
        p=r['path'];i=r['i'];pairs=nbs[p]
        next_id=next((c for a,b,c in pairs if a>r['hi']),None);prev_id=next((c for a,b,c in reversed(pairs) if b<r['lo']),None)
        dst=next_id or prev_id
        if not dst:continue
        reason=''
        section=r['heading'].rsplit(' / ',1)[-1].lower()
        refs=re.search(r'(?:related document|related reference|related topic|further reading|see also|reading list|cross-reference|reference kernels?|^\d*[. ]*references?$)',section)
        outside=re.sub(r'\[[^\]]*\]\((?:[^()]|\([^()]*\))*\)','',clean)
        if refs and '](' in s and not re.search(r'(?:\b(?:must|only|unlike|cannot|uses?|requires?|faster|slower|not|because|when|if|equals?|supports?|limit|observed|reported)\b|[0-9]+\s*(?:%|ns|µs|ms|GB/s|cycles)|[=<>])',outside,re.I):
            reason='原文的相关阅读/参考区说明该链接会带去哪个技术主题；本行没有独立阈值、实测量、错误条件或 ISA 命题。'
        elif locators(s):reason='原句只给文档、文件、来源或已出现条目的定位；没有独立数值或准入谓词。'
        elif pure_label.fullmatch(clean):reason='纯章内标签 '+clean+'，作用是为下一条原证引入类型，无另一个运算或测量。'
        elif len(clean.split())<18 and len(clean.splitlines())==1 and clean.endswith(':') and re.search(r'^(?:The following |For (?:example|instance)|Example(?:\s+\d+)?\s*[:(]|(?:See|Shown|Listed|Illustrated|Measured) (?:below|next)|Consider (?:the following|this (?:table|example))|Corresponding .* wrapper|Results? (?:are|were|shown)|(?:There|Here) (?:are|is) (?:the|an?))',clean,re.I) and not re.search(r'\b[0-9]+\b|%|=>|\bmust\b',clean):
            reason='该句为后文的表/图/例引导，技术结果位于所恢复的后继原区间。'
        elif re.fullmatch(r'[.\s─━┏┓┗┛┌┐└┘┬┴┼│┤├╔╗╚╝═║╠╣╬+#|→←↓↑<>=_\-]*',clean) and len(clean)>1:
            reason='原字符串只有图框线或分隔符，没有文字、单位、数值或能独立解释的方向端点。'
        elif r['shape']=='代码围栏内分片' and re.fullmatch(r'[\s,;(){}\[\]]+',s):
            reason='完整源围栏内仅有闭合括号/分隔符；不改变运行条件，其真正调用在前一个语句。';dst=prev_id or dst
        if not reason:continue
        arr.append((i,p,r['blob'],r['lo'],r['hi'],r['digest'],ROLE,already.get(int(dst),''),reason+' 同章相邻 R13 #'+str(dst),dst))
    save('r16_a2_old_locators.tsv.gz','r13_line path blob lo hi sha256 status primary reason original_neighbor',arr);print('structural rows',len(arr))
if __name__=='__main__':main()
