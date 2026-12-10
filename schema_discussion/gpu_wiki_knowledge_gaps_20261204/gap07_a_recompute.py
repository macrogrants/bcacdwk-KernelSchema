"""Recheck the worked examples with Python alone. No GPU or external files required."""
from fractions import Fraction as F


def fragment(warp, thread, step, register):
    return 32 * warp + thread, 8 * step + register


def layout_f(warp, matrix_row_in_group, alignment):
    return 32 * warp + alignment + matrix_row_in_group


def main():
    assert F(307, 2) == F('153.5')
    assert 3 * 1000 // 8 == 375 and F(3 * 1000, 8 * 2) == F('187.5')
    assert F(307 * 8, 1000) == F('2.456') and F(108, 8) == F('13.5')
    assert F(330 * 72, 1000) == F('23.76')
    points = {
        fragment(w, t, step, r)
        for w in range(4) for t in range(32)
        for step in range(16) for r in range(8)
    }
    assert points == {(m, n) for m in range(128) for n in range(128)}
    assert 32 * 8 * 4 == 1024
    assert ((64 << 16) | 16) == 0x00400010
    assert [fragment(2, 5, 2, r) for r in range(8)] == [(69, n) for n in range(16, 24)]
    m, n = fragment(2, 5, 2, 3)
    assert (128 * m + n, (128 * m + n) // 32) == (8851, 276)
    sectors = []
    for t in range(32):
        m, n = fragment(0, t, 2, 3)
        sectors.append((128 * m + n) // 32)
    assert (sectors[0], sectors[1], sectors[-1]) == (0, 4, 124)
    assert len(set(sectors)) == 32
    col_base, register = 32, 3
    assert tuple(col_base + 2 * register + delta for delta in (0, 1)) == (38, 39)
    assert (layout_f(2, 5, 0), layout_f(2, 5, 16)) == (69, 85)
    percentage = F(489064 * 100, 642651442)
    assert round(float(percentage), 5) == 0.07610
    read_percent, write_percent = F(10 * 100, 40), F(2 * 100, 60)
    assert (read_percent, write_percent) == (25, F(10, 3))
    assert F((10 + 2) * 100, 40 + 60) == 12
    assert (read_percent + write_percent) / 2 == F(85, 6)
    assert F(240 * 100, 400) == 60 and F(240 * 100, 600) == 40
    print(f'G1 单卡 dense 153.5 TOPS，平台折算 187.5 TOPS；'
          f'G2 {len(points)} 唯一坐标，warp 写回 {len(set(sectors))} sectors；'
          f'G3 历史汇总 {float(percentage):.16f}%，示例 60%/40%。')


if __name__ == '__main__':
    main()
