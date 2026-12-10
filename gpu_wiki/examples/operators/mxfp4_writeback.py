"""K32 scaled E2M1 dot products and BF16 epilogues. Row-major D, B stored as (N,K)."""
import math
import struct

MAGNITUDE = (0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0)


def fp32(x):
    return struct.unpack(">f", struct.pack(">f", x))[0]


def bf16(x):
    bits = struct.unpack(">I", struct.pack(">f", x))[0]
    rounded = (bits + 0x7fff + ((bits >> 16) & 1)) & 0xffff0000
    return struct.unpack(">f", struct.pack(">I", rounded))[0]


def decode_row(packed, scales):
    if not isinstance(packed, bytes) or not packed or len(packed) != 16 * len(scales):
        raise ValueError("one FP32 scale per 16 packed bytes (32 elements) required")
    if not all(math.isfinite(s) for s in scales):
        raise ValueError("this example uses finite scales")
    row = []
    for i, byte in enumerate(packed):
        scale = fp32(scales[i // 16])
        for code in (byte & 15, byte >> 4):
            sign = -1 if code & 8 else 1
            row.append(fp32(sign * MAGNITUDE[code & 7] * scale))
    return row


def dot(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("A and B rows must have the same positive K")
    acc = 0.0
    for x, y in zip(a, b):
        # Round the running sum to FP32. All products and sums shown are exact integers.
        acc = fp32(acc + x * y)
    return acc


def matrix_product(a_rows, b_rows):
    if not a_rows or not b_rows:
        raise ValueError("A and B each need at least one row")
    return [dot(a, b) for a in a_rows for b in b_rows]


def writeback(products, d, *, alpha=1.0, c=None):
    if len(d) != len(products) or (c is not None and len(c) != len(d)):
        raise ValueError("one product, destination and optional old C per (m,n)")
    old = list(c) if c is not None else None
    for i, product in enumerate(products):
        value = fp32(product * fp32(alpha))
        if old is not None:
            value = fp32(value + old[i])
        d[i] = bf16(value)


def main():
    m, n, k = 129, 128, 256
    # Independent saved A and B rows. The synthetic matrices repeat one row per side.
    a_bytes = bytes([0xa2] * 16 + [0x42] + [0] * 111)
    b_bytes = bytes([0x22] * 16 + [0x52] + [0] * 111)
    a = decode_row(a_bytes, [1, 2] + [1] * 6)
    b = decode_row(b_bytes, [1, 2] + [1] * 6)
    first = dot(a[:32], b[:32])
    second = dot(a[32:64], b[32:64])
    products = matrix_product([a] * m, [b] * n)
    print(f"M={m} N={n} K={k} K32 contributions={first:g},{second:g},0,0,0,0,0,0")
    for alpha, alias in ((1, False), (0.5, False), (0.5, True)):
        d = [1.0] * (m * n)
        result = writeback(products, d, alpha=alpha, c=d if alias else None)
        print(f"alpha={alpha:g} old_C_is_D={alias} elements={len(d)} "
              f"min={min(d):g} max={max(d):g} last={d[-1]:g} returned={result}")

    # Change only the packed byte at k=32 of the last A row.
    # Its second K32 contribution is 52. Use an aliased C to check the tail epilogue.
    tail_bytes = a_bytes[:16] + bytes([0x62]) + a_bytes[17:]
    tail = decode_row(tail_bytes, [1, 2] + [1] * 6)
    products[-n:] = matrix_product([tail], [b] * n)
    d = [2.0] * (m * n)
    writeback(products, d, alpha=0.25, c=d)
    assert d[:-n] == [9.0] * ((m - 1) * n)
    assert d[-n:] == [15.0] * n
    print(f"tail payload control alpha=0.25 old_C=2 body={d[0]:g} tail={d[-1]:g} tail_elements={n}")

    # Give the axes distinct values as a separate layout control. Only k=0 is nonzero.
    def unit(code):
        return decode_row(bytes([code] + [0] * 15), [1])
    rectangular = matrix_product([unit(2), unit(4)], [unit(2), unit(10), unit(6)])
    print(f"coordinate control M=2 N=3 K=32 rows={rectangular[:3]}, {rectangular[3:]}")


if __name__ == "__main__":
    main()
