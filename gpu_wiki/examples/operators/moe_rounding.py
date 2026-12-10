"""One token, scalar SwiGLU per expert. All weights shown are exactly representable in BF16."""
import math
import struct


def fp32(x):
    return struct.unpack(">f", struct.pack(">f", x))[0]


def bf16(x):
    bits = struct.unpack(">I", struct.pack(">f", x))[0]
    rounded = (bits + 0x7fff + ((bits >> 16) & 1)) & 0xffff0000
    return struct.unpack(">f", struct.pack(">I", rounded))[0]


def silu(gate):
    return fp32(gate * fp32(1 / (1 + math.exp(-gate))))


def route(score, *, round_fc1=True, late_score=False, round_hidden=True, round_fc2=True):
    # x=(1, 1/128), gate weights=(1, 0.5), up weights=(1, 0).
    gate = fp32(1 + 0.5 / 128)
    if round_fc1:
        gate = bf16(gate)
    up = 1.0
    activation = fp32(silu(gate) * up)
    score = fp32(score)
    if late_score:
        return bf16(fp32(bf16(1.5 * bf16(activation)) * score))
    weighted = fp32(activation * score)
    if round_hidden:
        weighted = bf16(weighted)
    fc2 = fp32(1.5 * weighted)
    return bf16(fc2) if round_fc2 else fc2


def write_token(y, scores, **rounding):
    total = 0.0
    for score in scores:
        total = fp32(total + route(score, **rounding))
    y[0] = bf16(total)


def main():
    print(f"FC1 gate={1 + 0.5 / 128} stored_BF16={bf16(1 + 0.5 / 128)}")
    print(f"score=0.3 before_FC2={route(0.3)} after_FC2={route(0.3, late_score=True)} "
          f"without_FC1_rounding={route(0.3, round_fc1=False)}")
    scores = (0.3, 0.7)
    y = [math.nan]
    result = write_token(y, scores)
    print(f"routes={tuple(route(s) for s in scores)} BF16_y={y[0]} returned={result}")
    for scores, omitted in (((0.05, 0.30), "round_hidden"), ((0.05, 0.35), "round_fc2")):
        correct, control = [math.nan], [math.nan]
        write_token(correct, scores)
        write_token(control, scores, **{omitted: False})
        print(f"scores={scores} BF16_y={correct[0]} without_{omitted}={control[0]}")


if __name__ == "__main__":
    main()
