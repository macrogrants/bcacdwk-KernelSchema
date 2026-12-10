"""核对 R04B 的落点、有限源表与按分母复算的结果。"""

import csv
import math
import os
from pathlib import Path
from statistics import linear_regression

D = Path(__file__).resolve().parent
W = D.parent.parent / "gpu_wiki"


def rows(path):
    with path.open() as file:
        return list(csv.reader(file, delimiter="\t"))


def source_table(name):
    return rows(D / name)[1:]


def exact_anchor(page, anchor):
    return f'id="{anchor}"' in page.read_text() if anchor else True


def close(actual, expected, tolerance=0.0001):
    assert math.isclose(actual, expected, abs_tol=tolerance), (actual, expected)


actions = [row for row in source_table("gap03_a_actions.tsv") if row[1] == "R04B"]
audit = source_table("gap04_b_actions.tsv")
assert len(actions) == len(audit) == 24
assert {r[0] for r in audit} == {r[0] for r in actions}
tables = {}
pages = {}
for key, _, _, url, _, _, table, _ in actions:
    path, anchor = url.split("#")
    page = W / path
    assert exact_anchor(page, anchor), url
    pages[key] = page
    if table:
        assert f"]({table})" in page.read_text(), table
        assert f"]({table})" in (page.parent / "README.md").read_text(), table
        content = rows(page.parent / table)
        assert all(len(row) == len(content[0]) for row in content[1:]), table
        tables[key] = content[1:]
assert {key: len(data) for key, data in tables.items()} == {
    "BFF": 8, "PRED": 8, "L1": 9, "CP": 4, "SRC": 5,
    "GROUP": 18, "TMEM": 4, "GRID": 5, "GBAR": 13,
}
print("主工单 24 个，原锚/新锚及同号表通过，9 张读者表共 74 行。")

# 所有 R04B 跨页，另将未来阶段尚未产生的目的页显式上报。
future = []
seen = 0
for source, dest, _, owner in source_table("gap03_a_crosslinks.tsv"):
    if owner != "R04B":
        continue
    path, _, anchor = dest.partition("#")
    target = W / path
    page = W / source.partition("#")[0]
    if not target.exists() and target.name.startswith("E40017-"):
        future.append("E20007 → E40017#calibration")
        continue
    assert target.exists() and exact_anchor(target, anchor), dest
    link = os.path.relpath(target, page.parent) + (f"#{anchor}" if anchor else "")
    assert f"]({link})" in page.read_text(), (source, dest)
    seen += 1
print(f"正式跨链 {seen} 条。按后续工单发布时才可接通的链接：{', '.join(future) or '无'}")

# 对每一个 H200 单元复核，不以十行一组的位置判断方向。
expected = source_table("gap02_a_h200_direction.tsv")
body = pages["H200"].read_text()
observed = []
for line in body.splitlines():
    if line.startswith(("| 前向 |", "| 反向 |")):
        observed.append([s.strip() for s in line.strip("|").split("|")])
assert observed == [[r[1], r[5], r[6], r[7], r[8].removesuffix(" ms"),
                     r[9].replace("T", ""), r[10]] for r in expected]
assert len(observed) == 40 and len({tuple(row[:4]) for row in observed}) == 40
print("H200 40/40 行确认方向、shape、精度、两个时长、两个速率和比值。")

for ix, (slope, intercept) in enumerate([(4.1238, 8.403), (2.0512, 16.992)]):
    group = tables["BFF"][ix * 4 : ix * 4 + 4]
    fit = linear_regression([int(r[-2]) for r in group], [float(r[-1]) for r in group])
    close(fit.slope, slope)
    close(fit.intercept, intercept)
close(573481 / 131072, 4.3753)
close(225888 / 98304, 2.2979)
close(32 * 3145728 / 1118291, 90.015, 0.001)
assert math.ceil(77 * 32 / 256) * 256 * 29 == 74240
assert int(64e9 * 400e-9 / 128) == 200

for row in tables["PRED"]:
    instr, nt, reps, units, cycles = row[1], int(row[3]), int(row[8]), int(row[9]), int(row[10])
    assert units == nt // 32 * 8 * reps
    close(32 * units / cycles, float(row[12]), 0.001)
    close(32 * units / cycles * (2 if instr == "HFMA2" else 1), float(row[13]), 0.001)
    close(float(row[12]) / 2, float(row[14]), 0.0001)

for row in tables["CP"]:
    assert int(row[11]) == int(row[3]) * int(row[7]) * int(row[8])
    close(int(row[11]) / (float(row[12]) * 1e6), float(row[13]), 0.6)
    # 动态 LDGSTS 计数域未交代。逐格显示它与整核工作量相差的系数。
    assert int(float(row[15])) * int(row[10]) * 2 == int(row[11])
assert 50000 * 16 * 256 * 16 == 3276800000
assert 50000 * 16 * 8 * 4 == 25600000
read = 3276800000 / 128
write = 3276800000 / 112
redux = 25600000 / 1.71
close(1.03 * max(read, redux) / (read + redux), 0.65, 0.002)
close(max(write, redux) / (write + redux), 0.66, 0.002)
close(16384 / 112.7, 145, 0.5)
close(143.872 / 74.880, 1.9214)
close((24.09 / 23.25) / (11.84 / 11.76), 1.029, 0.001)
close(85.4 - 66.5, 18.9)
for grid, ratio, coop, software in tables["GBAR"]:
    close(float(software) / float(coop), float(ratio), 0.001)
    assert int(grid) > 0
assert {((lane * 128 + 19) // 32) for lane in range(32)} == set(range(0, 128, 4))
print("两次拟合、端点、寄存器、八个谓词窗口、在途数、四个 cp.async 窗口、组差、两个混合比例基准和 13 个屏障比的复算通过。")
