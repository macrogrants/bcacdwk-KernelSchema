from r16_b_common import *
from r16_b_release import UNK
LABELS=r'(?:practical experience|results?|where|related|key (?:insights|features|rules|additions|techniques|optimizations?)|optimization techniques|execution flow|comparisons?|methods?|benefits|examples?|sources?|use cases?|implementation(?: details)?|advantages|disadvantages|notes?|caveats?|limitations|observations?|analysis|key points|definition|motivation|parameters?|symptoms?|diagnosis|solutions?|references|recommendations?|how it works|pseudocode|workflow|kernel launch|metrics to (?:check|inspect)|before \(hopper\)|after \(blackwell\)|algorithm|key differences|step-by-step|core (?:idea|concept|principle)|overview|outputs?|inputs?|design pattern|problem|diagnostic steps|why it works|tool selection|common nsys commands|nvtx markers)'
def main():
    ob=Objects(LIVE);cache={};out=[]
    originally_open={r['r13_line'] for r in records('r15_b_release_old_projection.tsv.gz') if r['status']==UNK}
    for r in records('r15_b_release_old_intervals.tsv.gz'):
        if r['r13_line'] not in originally_open:continue
        p=r['path'];lo=int(r['start']);hi=int(r['end'])
        if p not in cache:cache[p]=ob.read(old+':'+p).splitlines()
        xs=cache[p][lo-1:hi];raw='\n'.join(xs);txt=' '.join(l.strip() for l in xs).strip();plain=txt.replace('**','').strip().rstrip(':').strip().rstrip(':')
        if re.fullmatch(LABELS,plain,re.I):why='只有段落、枚举或算例的引导标签；独立参数、范围或判断由其后独立原区间承载'
        elif re.fullmatch(r'(?:\*?Source(?: File)?\*?|Implementations?|Location|Related File|Reference Implementation|File)\s*:\s*(?:`[^\n`]+`(?:,?\s*(?:and|·|/)?\s*)?)+\.?',txt.replace('**',''),re.I):
            why='只列实现或来源路径。文件内部条件和该章随后正文仍分别判读'
        elif re.fullmatch(r'(?:[-*]\s*)?(?:NVIDIA,?\s+)?["“]?(?:Parallel Thread Execution \(PTX ISA\)|CUDA C\+\+ Programming Guide|CUDA (?:C\+\+ )?Best Practices Guide|CUTLASS Programming Model|CUDA Binary Utilities|Nsight Compute (?:Profiling Guide|CLI)|NVIDIA PTX ISA)["”]?[.]?',txt,re.I):why='仅有一条手册名称，缺版本化技术陈述；规范的独立事实由具体章节承载'
        elif re.fullmatch(r'(?:\[[^]]+\]\([^)]+\)|https?://[^\s]+|<https?://[^>]+>)(?:\s*[,·–—-]\s*(?:\[[^]]+\]\([^)]+\)|https?://[^\s]+))*[.]?',txt):why='原段只列链接，所指原件依权属和具体事实另判'
        else:continue
        assert hash_text(raw)[:16]==r['digest']
        out.append((r['r13_line'],old,p,lo,hi,r['digest'],why))
    ob.close();dump('r16_b_old_roles.tsv.gz','r13_line origin_commit path start end digest reason',out);print('old structural',len(out))
if __name__=='__main__':main()
