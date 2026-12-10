"""Write the Thrust guide as observable operations and a few changed inputs, instead of site/arity tables."""
import re
from collections import defaultdict
from r17_b_compact import idre,links,urlparts
groups=[
('复数与标量','z=3+4i 的 abs=5，norm=25，conj=3−4i；arg 返回相位角。不要把平方模按模的单位解释。',{
'abs':'复数返回模，实数重载取绝对值。','norm':'实部平方加虚部平方。','arg':'相位角 atan2(imag,real)。','conj':'保持实部，翻转虚部的符号。','complex':'构造带实部和虚部的复数；单实参按实际重载初始化虚部。','polar':'由模长和相角构造复数。','sin':'正弦。','cos':'余弦。','tan':'正切。','sinh':'双曲正弦。','cosh':'双曲余弦。','tanh':'双曲正切。','exp':'指数函数。','pow':'按 base 和 exponent 选重载。','sqrt':'主平方根。','square':'对一个输入做平方。'}),
('视图、策略与分派','从 5 开始的 counting_iterator 前进 3 后解引用为 8。将同一个输入包进 discard 输出后仍可用结束偏移核长度，但读不回元素。',{
'constant_iterator':'解引用始终返回所持常量，位置仍可推进。','make_constant_iterator':'用给定值构造常量迭代器。','counting_iterator':'以当前计数值作为元素，位置推进时改变数值。','make_counting_iterator':'以给定初值构造计数迭代器。','discard_iterator':'丢弃写入，保留逻辑位置。','make_discard_iterator':'按给定起点构造丢弃写入的输出迭代器。','permutation_iterator':'用索引区间访问元素区间。','make_permutation_iterator':'组合元素起点和索引起点；索引决定实际读写地址。','transform_iterator':'每次解引用对底层元素应用变换。','make_transform_iterator':'组合底层起点和一元变换，延迟到读取时求值。','make_transform_output_iterator':'写入时先变换值，再交给底层输出迭代器。','zip_iterator':'将多个区间的同一逻辑位置组合成元组。','make_zip_iterator':'从各输入迭代器组成的元组构造 zip 视图。','execution_policy':'显式策略参与实际后端/重载分派。','device_execution_policy':'设备策略基类使具体策略进入设备后端分派。','device_pointer_cast':'把裸指针包装为 device_ptr。','raw_pointer_cast':'提取底层指针，保留地址；调用端负责其空间和寿命。','retag':'改变迭代器的系统标签，可能改变重载或后端。','project1st':'二元调用选第一个输入。','project2nd':'二元调用选第二个输入。'}),
('产生、复制与筛选','输入 [4,1,6] 按偶数筛选，copy_if 写出 [4,6]，返回 out+2。换成 discard 输出仍推进两项；按 stencil 的重载改用 stencil 元素判断。',{
'copy':'依次复制整个输入区间，返回输出末端。','copy_n':'复制 n 项，返回输出末端。','copy_if':'按谓词或 stencil 压缩输出。','uninitialized_copy':'在未初始化的目标存储中构造复制的元素。','fill':'把指定值写入区间。','fill_n':'写入 n 项，返回写后位置。','generate':'对每个位置调用生成器并写入。','sequence':'从初值按步长生成序列。','tabulate':'将索引交给函数来产生对应位置的值。','transform':'按一元或二元操作逐项产生输出。','transform_if':'谓词成立才改写该项，按所选重载取 stencil 或输入。','for_each':'对每个输入执行函数对象。','gather':'out[i] 从 input[map[i]] 读取。','gather_if':'谓词为真时执行对应 gather。','scatter':'把 input[i] 写到 out[map[i]]，须核目标索引冲突。','remove':'原地压缩掉指定值，返回新的逻辑末端。','remove_if':'原地压缩掉满足谓词的项。','remove_copy':'将不等于给定值的项复制到目标。','remove_copy_if':'将不满足谓词的项复制到目标。','reverse':'原地反转区间顺序。'}),
('有序区间、分区和去重','[2,2,5] 的 equal_range(2) 是 [begin,begin+2)。降序区间须给相同的降序比较器。unique 只合并相邻重复项；[2,5,2] 中两个 2 不相邻。',{
'binary_search':'有序区间内判定某个值是否存在；批量重载写出各个查询结果。','lower_bound':'取按比较器排序后第一个不小于查询值的位置。','upper_bound':'取按比较器排序后第一个大于查询值的位置。','equal_range':'返回相等区间的首尾两个迭代器。','equal':'比较对应元素是否全部匹配。','mismatch':'返回首个不匹配位置的一对迭代器。','count':'返回等于指定值的元素个数。','find':'返回首个等值位置，缺失时为 end。','max_element':'返回最大元素所在位置。','is_partitioned':'判断谓词真值是否全部在假值之前。','partition_point':'已分区区间中返回真假两段的分界。','partition':'将两类元素分开并返回分界；组内顺序没有稳定承诺。','stable_partition':'分区并保持两组内部各自相对顺序。','partition_copy':'把两类写到不同输出，分别返回两段的尾。','stable_partition_copy':'两类分别写到不同输出并保持各自相对顺序。','is_sorted':'判断给定比较器下是否已排序。','is_sorted_until':'返回首个破坏有序前缀的位置。','sort':'按比较器排序。','sort_by_key':'排序键并对关联值施加相同排列。','stable_sort':'相等键的原相对顺序保留。','stable_sort_by_key':'键排序和关联值同步排列，等键值保持相对顺序。','merge':'按相同比较器归并两个有序区间。','merge_by_key':'归并两段有序键，同时输出对应的值。','unique':'原地合并相邻等值项，返回新尾端。','unique_by_key':'相邻等键只保留该组的第一项和关联值。','unique_by_key_copy':'将每个相邻等键段的首项与对应值写到目标，返回两段末端。'}),
('扫描与归约','keys=[0,0,1]，values=[2,3,4]。加法下 inclusive_scan_by_key 得 [2,5,4]，exclusive_scan_by_key 取 init=0 得 [0,2,0]，reduce_by_key 得键 [0,1]、值 [5,4]。',{
'adjacent_difference':'保留第一项，后续按相邻输入求差或给定操作。','exclusive_scan':'第 i 项包含 init 和此前各项，不包含本项。','inclusive_scan':'第 i 项的前缀结果包含本项。','exclusive_scan_by_key':'每个相邻等键段从 init 开始作 exclusive scan。','inclusive_scan_by_key':'每个相邻等键段独立作 inclusive scan。','reduce':'以指定初值和归约操作产生聚合值。','reduce_by_key':'对相邻等键段分别归约，返回两段输出末端。','inner_product':'先逐对组合两输入，再从 init 累积。','transform_reduce':'先对输入做一元变换，再按归约操作合并。'})]
def article(page,ls):
    aids=[];original={};sections=defaultdict(list);cur=''
    for i,line in enumerate(ls):
        if re.match(r'### thrust::',line):cur=line[4:].removeprefix('thrust::');aids.append(cur)
        if cur:sections[cur].append(line)
    written=set();output=['# Thrust 的执行策略、迭代器与结果','',
        '先决定算法返回的是值、分界还是输出末端，再选执行策略和迭代器。显式策略、带系统标签的迭代器与自定义重载都会影响选中的实现。CCCL 3.3.2 的调用可按下列输入对照。','',
        '[实际的 vector 构造与 FindIf](stream-event-and-validation.md#r16-vector-findif) · [按问题返回](../../README.md#by-problem)','']
    for title,example,d in groups:
        output+=['## '+title,'',example,'','| 接口 | 返回或效果 |','|---|---|'];refs=[]
        for name,body in d.items():
            if name not in sections:continue
            written.add(name);src=sections[name];url=next((url for l in src for _,url in urlparts(l)),None)
            if url:refs.append((name,url))
            output.append('| <a id="thrust-'+name.replace('_','-')+'"></a>`'+name+'` | '+body+' |')
        output+=['',' · '.join(f'[{n} 的声明或实现]({u})' for n,u in (refs[:1]+refs[-1:])),'']
    output+=['','## 同名调用的实参改变了哪一步','','| 调用的变化 | 如何验证会改变的结果 |','|---|---|',
    '| 显式传入执行策略，或交给迭代器标签推导 | 保留最前面的 exec 和绑定的 stream。自定义系统标签可选本地重载；用它写入的哨兵检验分派。实际设备结果在对应 stream 完成后读取。[retag 的固定检查](launch-and-data-movement.md#r16-thrust-retag) |',
    '| copy_if 的 stencil、谓词取反和 discard 输出 | 保持输入数据，单独改变 stencil，实际保留的项应随 stencil 改变。用 not_fn(pred) 会保留原谓词为假的项；discard 只支持从结束偏移恢复数量。 |',
    '| 成对返回与逐元素结果 | reduce_by_key、merge_by_key 的两个末端分别对应键和值。检查两个有效前缀，再核未写区域和稳定性要求；只比较返回的计数无法检出键值错配。 |']
    assert set(aids)==written,set(aids)-written
    return output
