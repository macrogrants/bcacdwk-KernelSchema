"""One query, one head and two visible keys. Scalar host examples of three output contracts."""
import math
import struct


def fp32(x):
    return struct.unpack(">f", struct.pack(">f", x))[0]


def bf16(x):
    bits = struct.unpack(">I", struct.pack(">f", x))[0]
    rounded = (bits + 0x7fff + ((bits >> 16) & 1)) & 0xffff0000
    return struct.unpack(">f", struct.pack(">I", rounded))[0]


def fp16(x):
    return struct.unpack(">e", struct.pack(">e", x))[0]


def half_attention(out, lse, round_output, *, sink=None, return_lse=False):
    # Both attention logits are zero. The sink contributes no V to the numerator.
    peak = max(0.0, sink) if sink is not None else 0.0
    key_weight = math.exp(-peak)
    denom = 2 * key_weight + (math.exp(sink - peak) if sink is not None else 0)
    out[0] = round_output((2 + 6) * key_weight / denom)
    if lse is not None:
        lse[0] = fp32((peak + math.log(denom)) / math.log(2))
    return (out, lse) if return_lse else out


def per_token_head(out, *, second_key=0.0, second_v_scale=1.0):
    # Q=1, K=(0,second_key), V=(2,6). Two exact E4M3 values per operand;
    # softmax and both K scales are 1. Both positions are visible to this query.
    peak = max(0.0, second_key)
    p0, p1 = (fp32(math.exp(score - peak)) for score in (0.0, second_key))
    denominator = fp32(p0 + p1)
    pv = fp32(bf16(p0) * 2 + bf16(fp32(p1 * second_v_scale)) * 6)
    out[0] = bf16(fp32(pv / denominator))
    # The caller receives only the mutated out buffer.


def main():
    for name, rounding in (("BF16", bf16), ("FP16", fp16)):
        for sink, return_pair in ((None, True), (0.0, False)):
            out, lse = [math.nan], [math.nan]
            result = half_attention(out, lse, rounding, sink=sink, return_lse=return_pair)
            label = "(out,lse)" if isinstance(result, tuple) else "out"
            print(f"{name} sink={sink} returned={label} out={out[0]} log2_LSE={lse[0]}")
        for paired in (False, True):
            out = [math.nan]
            result = half_attention(out, None, rounding, return_lse=paired)
            if paired:
                assert result[0] is out and result[1] is None
            else:
                assert result is out
            label = "(out,None)" if paired else "out"
            print(f"{name} no_LSE_buffer returned={label} out={out[0]}")
    for key, scale in ((0.0, 1.0), (0.0, 2.0), (-0.5, 1.0)):
        out = [math.nan]
        result = per_token_head(out, second_key=key, second_v_scale=scale)
        print(f"E4M3 KV second_K={key:g} second_V_scale={scale:g} returned={result} BF16_out={out[0]}")


if __name__ == "__main__":
    main()
