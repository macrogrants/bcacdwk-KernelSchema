"""A finite scalar SwiGLU example for locating the BF16 stores in a routed MoE."""

import math
import struct


def fp32(x: float) -> float:
    return struct.unpack("<f", struct.pack("<f", x))[0]


def bf16(x: float) -> float:
    """Round a finite binary32 value to nearest BF16, ties to even."""
    bits = struct.unpack("<I", struct.pack("<f", x))[0]
    top_16 = (bits + 0x7FFF + ((bits >> 16) & 1)) >> 16
    return struct.unpack("<f", struct.pack("<I", top_16 << 16))[0]


def silu(x: float) -> float:
    return fp32(x * fp32(1 / (1 + math.exp(-x))))


def route(score: float) -> float:
    # One input row [1, 1/128], gate weights [1, 0.5], up weights [1, 0].
    gate = bf16(1 + 0.5 / 128)
    up = 1.0
    activated = fp32(silu(gate) * up)
    weighted = bf16(fp32(activated * fp32(score)))
    return bf16(fp32(1.5 * weighted))


if __name__ == "__main__":
    gate32 = 1 + 0.5 / 128
    gate = bf16(gate32)
    score = fp32(0.3)
    first = route(score)
    score_after_fc2 = bf16(fp32(bf16(1.5 * bf16(silu(gate))) * score))
    fc1_rounding_omitted = bf16(1.5 * bf16(fp32(silu(gate32) * score)))
    combined = bf16(fp32(first + route(0.7)))
    assert (gate, first, score_after_fc2, fc1_rounding_omitted, combined) == (
        1.0, 0.330078125, 0.328125, 0.33203125, 1.09375
    )
    print(f"FC1 gate {gate32} -> BF16 {gate}")
    print(f"score 0.3 before FC2: {first}; score after FC2: {score_after_fc2}")
    print(f"omitting FC1 rounding: {fc1_rounding_omitted}")
    print(f"two routes 0.3 and 0.7 to the same token: {combined}")
