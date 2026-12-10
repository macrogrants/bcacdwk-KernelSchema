"""Retain the result as well as the population of the 220 formally named metric aggregates."""
from r06_a_discover import *
import shlex
def main():
    native=read('r04_b_aggregates');rows=[]
    for r,d in zip(native,batch(q,[shlex.split(x['query']) for x in native])):
        has='value'in d
        if has:assert int(r['numeric_cells'])==d['n_cells'] and int(r['family_matched'])==d['total_matched']
        rows.append([r['family'],r['metric'],r['query'],r['response'],js(d.get('value')) if has else '',d.get('n_cells',''),d.get('total_matched',d.get('count','')),d.get('showing',''),js([v['id']for v in d.get('cells',[])]),'有聚合值；只知道有效字段数及族总数，未给取极值的格' if has else '该字段未返回聚合；保留 fallback 的原样本和显示上限'])
    out('aggregates','family metric argv response value n_numeric_family total_matched bounded_showing fallback_visible_keys interpretation',rows)
if __name__=='__main__':main()
