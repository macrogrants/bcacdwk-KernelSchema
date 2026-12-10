from r16_b_common import *
def run():
    states=Counter();objects=Counter();n=0
    for ordinal,r in enumerate(records('r16_b_h1.tsv.gz'),2):
        assert int(r['member'])==ordinal,(ordinal,r['member'])
        assert all(r[v] for v in ('input_table','physical','repo','source_revision','path','blob','object_kind','line','status','witness')),r['member']
        assert len(r['source_revision'])==40 and len(r['blob'])==40,r['member']
        if r['status']=='正文已有具名结论':assert r['reader_primary'],r['member']
        n+=1;states[r['status']]+=1;objects[r['object_kind']]+=1
    assert n==805644
    check=list(records('r16_b_balance.tsv'))[0];assert int(check['undecided'])==states['③ 证据未定']
    assert sum(objects.values())==805644 and objects['gitlink']==18
    dump('r16_b_full_coordinate_check.tsv','axis rows finding',[['H1 全量',n,'逐 member 编号、输入表与物理行、原项目、40 位父提交、文件或 gitlink、40 位目标对象、原行/区间/字段位置齐全'],['H1 gitlink 复记',objects['gitlink'],'18 处原位置实际引用父树 160000 commit，不给它们伪造源文件行号']])
    print(n,states,objects)
if __name__=='__main__':run()
