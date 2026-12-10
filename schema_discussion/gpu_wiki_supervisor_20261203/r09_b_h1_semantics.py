"""独立复核旧规格的源格与板型、建立硬件/编程知识、证据分片索引。"""
import re
import subprocess
from collections import Counter,defaultdict
from r09_b_common import C,D,rows,dump
from r09_b_h1 import ROOT

CARDS=[('RTX PRO 6000 Blackwell Max-Q','RTX-PRO-6000-Blackwell-Max-Q'),('RTX PRO 6000 Blackwell Workstation','RTX-PRO-6000-Blackwell-Workstation'),('RTX PRO 5000','RTX-PRO-5000-Blackwell'),('RTX 5090','RTX-5090'),('A100 SXM 80','A100-SXM-80GB'),('A100 80GB SXM','A100-SXM-80GB'),('H100 PCIe','H100-PCIe'),('H100 SXM','H100-SXM'),('MI300X','MI300X'),('MI308X','MI308X'),('MI355X','MI355X'),('H200','H200'),('H20','H20'),('B300','B300'),('B200','B200')]
def cards(s):
    return [name for pat,name in CARDS if re.search(r'(?<![a-z0-9])'+re.escape(pat)+r'(?![0-9])',s,re.I)]
def primary(card,section,key):
    k=(section+' '+key).lower()
    anchor=('roofline' if 'ridge' in k or 'roofline' in k else 'memory' if any(w in k for w in ('memory','hbm','cache','带宽','l2','lds')) else 'execution-limits' if 'compute units' in k or 'warp' in k else 'compute')
    return 'hardware/'+('amd/' if card.startswith('MI') else 'nvidia/')+card+'_hardware_datasheet.md#'+anchor
def clean(v):return v.replace('**','').replace('`','').strip()
def main():
    wires=[];srcs={};cells=Counter()
    for line,r in rows('r03_a_hardware_source_cells.tsv'):
        k=r['commit']+':'+r['path']
        if k not in srcs:
            ref=subprocess.check_output(['git','-C',ROOT,'rev-parse',k]).decode().strip()
            assert ref==r['blob'];srcs[k]=subprocess.check_output(['git','-C',ROOT,'show',k]).decode().splitlines()
        v=srcs[k][int(r['line'])-1].strip().strip('|').split('|')[int(r['column'])-1].strip()
        assert clean(v)==clean(r['value']),(line,repr(v),r['value'])
        col=r['original_column'];sect=r['section'];seen=cards(col);strategy='表列明示'
        if not seen and (' vs ' in sect or 'Comparison' in sect or 'Key Differences' in sect):
            seen=[];strategy='比较行或不具名架构；按双方/架构条件再判'
        elif not seen:
            # Family-level and unnamed roofline sections retain their exact context.
            seen=cards(sect);strategy='固定原章节明示' if seen else '仅家族、通用或无显式型号章节；保留原章节复核'
        card=seen[0] if len(seen)==1 else ''
        target=primary(card,sect,r['row_key']) if card else ''
        use=r['disposition']+'；'+('H4 归原标签，R12 核作者推导/部署和发布权' if card else '待核具体型号/比较主行后挂锚')
        ref=f'r03_a_hardware_source_cells.tsv:{line}'
        wires.append([ref,k,r['line']+'/'+r['column'],sect,col,r['row_key'],strategy,' | '.join(seen),target,use,r['rights']])
        cells['单卡列或单卡章节' if card else '架构或比较待判']+=1
    dump('r09_b_h1_board_cells.tsv','source_evidence fixed_original physical_row_col board_or_arch_section parsed_column field subject_rule named_cards proposed_anchor decision rights',wires)
    print('board cells',dict(cells))
    # Preserve the source's own conditions without duplicating original numeric tables.
    listed=[('r03_a_hardware_records.tsv','original_subject','field','pointer','disposition','destination','rights','R10A'),
            ('r03_a_device_and_microbench.tsv','original_device','item','line','disposition','destination','license','R10B'),
            ('r03_a_supplement.tsv','original_subject','field','line','disposition','destination','rights','R10A/R10B'),
            ('r03_a_implicit_constants.tsv','repository','matched_key_prefix','line','disposition','destination','rights','R10A/R11A'),
            ('r03_a_target_models.tsv','original_target','field','locator','disposition','canonical','license','R10A/R11A'),
            ('r03_a_paper_cells.tsv','original_devices','column_or_rowkey','element','disposition','destination','license','R10A/R10B'),
            ('r03_a_paper_paragraphs.tsv','version','section','paragraph','disposition','locator','license','R10B'),
            ('r03_a_candidate_review.tsv','repository','topic','line','disposition','canonical_or_reason',None,'R10A/R11A'),
            ('r03_a_design_archive_cells.tsv','member','section','line','disposition','destination',None,'R10A'),
            ('r03_a_case0_device_fields.tsv','capture_lines','key','column','disposition','destination',None,'R10A/R11B')]
    facts=[]
    for tab,board,item,coord,state,anchor,right,owner in listed:
        for i,r in rows(tab):
            route=r[anchor];final=route if re.fullmatch('[A-Za-z0-9./_-]+[.]md#[a-z0-9-]+',route) else ''
            if not final and tab=='r03_a_device_and_microbench.tsv' and route.startswith('hardware/nvidia/'):
                board_names=cards(r[board])
                if len(board_names)==1:final=primary(board_names[0],'',r[item])
            if not final and tab=='r03_a_hardware_records.tsv' and route.endswith('_hardware_datasheet.md'):
                final=route+'#'+('identity' if r['pointer'].startswith('/identity') else 'source-fields')
            if tab=='r03_a_case0_device_fields.tsv':
                final='hardware/nvidia/B300_hardware_datasheet.md#instance-query'
            facts.append([tab+':'+str(i),r[board],r[item],r[coord],r[state],final,route,
                          r.get(right,'') if right else '见逐项原来源与受众限制；旧卡和内部报告只定位',owner])
    dump('r09_b_h1_knowledge.tsv.gz','evidence original_subject field_or_question source_coordinate recorded_disposition specific_proposed_anchor original_route_or_pending concrete_rights_or_limit H4_owner',facts)
if __name__=='__main__':main()
