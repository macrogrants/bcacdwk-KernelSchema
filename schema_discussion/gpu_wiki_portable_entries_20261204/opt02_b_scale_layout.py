"""Integer address example for the K-major SM103 scale atom, VS16, K64 and L1."""
def scale_offset(row, k):
    tile, r = divmod(row, 128)
    r0, r1, r2 = r % 8, (r // 8) % 4, r // 32
    return 512*tile + 16*r0 + 128*r1 + 4*r2 + k//16


def main():
    for rows in (128,256):
        offsets = {scale_offset(r,k) for r in range(rows) for k in range(64)}
        assert offsets == set(range(rows * 4))
        print(rows, "rows, distinct scale elements", len(offsets), "last offset", max(offsets))
    assert [scale_offset(0,0),scale_offset(0,15),scale_offset(0,16),scale_offset(1,0)] == [0,0,1,16]

if __name__ == "__main__":
    main()
