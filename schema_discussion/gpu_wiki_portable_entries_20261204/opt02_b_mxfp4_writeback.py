"""Decode a finite K32-scale MXFP4 row and inspect an aliased BF16 output."""
import struct

MAGNITUDE = (0., 0.5, 1., 1.5, 2., 3., 4., 6.)


def decode_row(packed, scales):
    if len(packed) * 2 != 32 * len(scales):
        raise ValueError("this example uses complete 32-element scale groups")
    values = []
    for byte in packed:
        for nibble in (byte & 15, byte >> 4):
            scale = scales[len(values) // 32]
            sign = -1. if nibble & 8 else 1.
            values.append(sign * MAGNITUDE[nibble & 7] * scale)
    return values


def bf16(value):
    bits = struct.unpack(">I",struct.pack(">f",value))[0]
    rounded = bits + 0x7fff + ((bits>>16) & 1)
    return struct.unpack(">f",struct.pack(">I",rounded & 0xffff0000))[0]


def writeback(dot, d, alpha=None, c=None):
    # Every row and column is identical in this synthetic M129/N128 input.
    old = c.copy() if c is not None else None
    for i in range(len(d)):
        d[i] = bf16(dot * (1. if alpha is None else alpha) + (0. if old is None else old[i]))


def main():
    factors = [1.,2.] + [1.]*6
    a = decode_row(bytes([0xa2]*16 + [0x42] + [0]*111), factors)
    b = decode_row(bytes([0x22]*16 + [0x52] + [0]*111), factors)
    # Finite small operands and their integer dot are all exact in FP32.
    dot = sum(x*y for x,y in zip(a,b))
    assert dot == 28
    for alpha, alias, expected in [(None,False,28),(.5,False,14),(.5,True,15)]:
        d = [1.] * (129*128)
        assert writeback(dot, d, alpha, d if alias else None) is None
        assert all(v==expected for v in d)
        print("alpha",alpha,"C aliases D",alias,"BF16 value",d[0],"elements",len(d))

if __name__ == "__main__":
    main()
