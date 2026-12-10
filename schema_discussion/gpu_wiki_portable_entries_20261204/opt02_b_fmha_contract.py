"""One finite head and one query. Pure Python examples for three FMHA output contracts."""
import math
import struct


def fp32(x):
    return struct.unpack("f", struct.pack("f", x))[0]


def bf16(x):
    bits = struct.unpack(">I", struct.pack(">f", x))[0]
    high = (bits + 0x7FFF + (bits >> 16 & 1)) >> 16
    return struct.unpack(">f", struct.pack(">I", high << 16))[0]


def fp16(x):
    return struct.unpack("e", struct.pack("e", x))[0]


def half_precision(out, lse, rounding, *, sink=None, return_lse=False):
    # Both keys score zero. Their values are 2 and 6. A sink has a logit but no V.
    denom = 2 + (math.exp(sink) if sink is not None else 0)
    out[0] = rounding(8 / denom)
    if lse is not None:
        lse[0] = fp32(math.log2(denom))
    return (out, lse) if return_lse else out


def per_token_head(out, v_scales=(1., 1.)):
    # One 32-key group with two visible keys, Q=K=0. These are exact E4M3 payload values.
    weights, values = [1., 1.], [2., 6.]
    numerator = sum(bf16(fp32(p * s)) * v for p, s, v in zip(weights, v_scales, values))
    out[0] = bf16(fp32(numerator / sum(weights)))


def main():
    for name, rounding, out_sink in (("BF16", bf16, 2.671875), ("FP16", fp16, 2.666015625)):
        out, lse = [math.nan], [math.nan]
        result = half_precision(out, lse, rounding, return_lse=True)
        assert result[0] is out and result[1] is lse and (out[0],lse[0]) == (4.,1.)
        print(name, "no sink", *out, *lse)
        assert half_precision(out, lse, rounding, sink=0., return_lse=False) is out
        assert out[0] == out_sink and lse[0] == 1.5849624872207642
        print(name, "sink logit 0", *out, *lse)
    out = [math.nan]
    assert per_token_head(out) is None and out == [4.]
    print("E4M3 KV with unit scales: BF16 out", *out, "return None")

if __name__ == "__main__":
    main()
