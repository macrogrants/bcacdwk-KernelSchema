"""Enumerate a 128-row TMEM tile and a 64-row Layout F example on the host."""


def plain_coordinate(warp, thread, step, register):
    return 32 * warp + thread, 8 * step + register


def packed_columns(step, register):
    even = 16 * step + 2 * register
    return even, even + 1


def layout_f_lane(logical_row, alignment):
    warp, row_in_group = divmod(logical_row, 16)
    return 32 * warp + alignment + row_in_group


def main():
    plain = {plain_coordinate(w, t, s, r)
             for w in range(4) for t in range(32)
             for s in range(16) for r in range(8)}
    assert plain == {(m, n) for m in range(128) for n in range(128)}
    m, n = plain_coordinate(2, 5, 2, 3)
    address = m * 128 + n
    print(f"plain x8: {len(plain)} cells, row {m}, column {n}")
    print(f"uint8 row-major: byte {address}, sector {address // 32}")

    good = {c for s in range(8) for r in range(8) for c in packed_columns(s, r)}
    wrong = {8 * s + 2 * r + half for s in range(8) for r in range(8)
             for half in (0, 1)}
    assert good == set(range(128)) and wrong == set(range(72))
    print(f"packed x8: step 2 r3 columns {packed_columns(2, 3)}")
    print(f"packed x8, eight steps: stride 16 covers {len(good)}, stride 8 covers {len(wrong)}")
    print("Layout F, m=37: alignment 0/16 -> lanes", layout_f_lane(37, 0), layout_f_lane(37, 16))


if __name__ == "__main__":
    main()
