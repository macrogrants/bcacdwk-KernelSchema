"""Read source ownership before the implementation-language tag. H1 lookups include inherited lock paths."""
import argparse
from collections import defaultdict
from r13_b_routes import *
BLIND={'other-format','asset','recursive-lock','no-technical-signal','license','link','工程协作/开发容器'}
def verdict(r):
 repo,p=r['repo'],r['path'];stage=r['R11_disposition']
 reason=blocked(repo,p,r['license'],stage)
 if reason:return '排除或仅定位',reason
 if stage in BLIND:return '工程定位',stage
 if stage=='hardware-A':return '按原卡转 A','本项为硬件载体'
 if stage=='migrated-record':return '从历史记录回源','用 r13_b_history 的原记录、旧区间及受众'
 if stage=='derived-doc':return '生成文档，回原版','同 blob/许可/适用域归并；与原头异文时保留本版'
 return '候选，按原命题判','已核来源位置；须有具名合同、单位或授权内解释才可成文'
def inventory():
 result=defaultdict(list)
 for i,r in rows('r11_a_source_files.tsv.gz'):
  result[r['repo'],r['rev'],*verdict(r)].append(i)
 dump('r13_b_h1_sources.tsv.gz','source_owner locked_rev source_eligibility disposition original_positions physical_r11_source_files',([*k,len(v),spans(v)] for k,v in result.items()))
if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('owner',nargs='?');ap.add_argument('path',nargs='?');ap.add_argument('--inventory',action='store_true');args=ap.parse_args()
 if args.inventory:inventory()
 else:
  if not args.owner or not args.path:ap.error('source owner and relative path are required')
  match=next(((i,r) for i,r in rows('r11_a_source_files.tsv.gz') if r['repo']==args.owner and r['path']==args.path),None)
  if match:
   i,r=match;state,reason=verdict(r)
   print('\t'.join([state,reason,r['repo'],r['rev'],r['path'],r['blob'],r['license'],f'r11_a_source_files.tsv.gz:{i}']))
  elif excluded(args.owner,args.path):print('排除来源或集成路径；实际使用 CuTe DSL 不改变该项来源')
  else:print('非此 H1 锁树坐标；按独立来源的固定原件、文件许可、受众与证据层另核')
