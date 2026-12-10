"""SM103 example 89, K-major VS16. Enumerate UE4M3 byte offsets on the host."""

import argparse


def scale_offset(row, k, logical_k=64):
    if row < 0 or not 0 <= k < logical_k:
        raise ValueError("row must be nonnegative and k inside the logical K extent")
    row_tile, local_row = divmod(row, 128)
    k_tile, local_k = divmod(k, 64)
    k_tiles = (logical_k + 63) // 64
    lane, quad, strip = local_row % 8, (local_row // 8) % 4, local_row // 32
    return 512 * (k_tiles * row_tile + k_tile) + 16 * lane + 128 * quad + 4 * strip + local_k // 16


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k", type=int, default=64, help="logical K extent")
    parser.add_argument("--batches", type=int, default=1)
    args = parser.parse_args()
    if args.k < 1 or args.batches < 1:
        parser.error("K and batches must be positive")
    for side, rows in (("SFA", 128), ("SFB", 256)):
        offsets = {scale_offset(row, k, args.k) for row in range(rows) for k in range(args.k)}
        stride = (rows // 128) * ((args.k + 63) // 64) * 512
        print(f"{side} logical={rows}x{args.k} unique={len(offsets)} "
              f"offsets={min(offsets)}..{max(offsets)} storage={stride} B")
        if args.batches > 1:
            print(f"  batch stride={stride} B, total={stride * args.batches} B")
    for row, k in ((0, 0), (0, 15), (0, 16), (1, 0), (128, 0), (0, 64), (128, 64)):
        if k < args.k:
            print(f"({row},{k}) -> {scale_offset(row, k, args.k)}")


if __name__ == "__main__":
    main()
