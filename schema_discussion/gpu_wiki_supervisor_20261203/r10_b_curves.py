"""单项正式 get 回查 64 个已实名时间错位扫描。仅取坐标、数值、来源与复核指纹。"""
import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from r05_b_cells import extract, get

D = Path(__file__).resolve().parent


def fetch(row):
    key = row['id']
    data = get(key)
    obj, carrier = extract(data)
    points = obj['curve']
    assert len(points) == int(row['number_of_points'])
    assert min(p['probe_cyc'] for p in points) == float(row['min_probe_cyc'])
    assert max(p['probe_cyc'] for p in points) == float(row['max_probe_cyc'])
    return [(key, data['citation'], carrier, i, pt['dch'], pt['delta_cyc'], pt['probe_cyc'])
            for i, pt in enumerate(points)]


if __name__ == '__main__':
    with (D/'r05_b_occupancy_sweep.tsv').open() as src:
        cases = list(csv.DictReader(src, delimiter='\t'))
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = [pt for case in pool.map(fetch, cases) for pt in case]
    with (D/'r10_b_sweep_points.tsv').open('w') as dest:
        w = csv.writer(dest, delimiter='\t', lineterminator='\n')
        w.writerow(['atom','citation','carrier','index','dch','delta_cyc','probe_cyc'])
        w.writerows(rows)
    print(len(cases),len(rows))
