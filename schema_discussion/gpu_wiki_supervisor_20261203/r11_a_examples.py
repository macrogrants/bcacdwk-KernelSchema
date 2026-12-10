"""自写 CPU 示例：低 nibble 先行，逻辑 scale 已解码为浮点，无 CUDA 依赖。"""
from math import copysign
def unpack(byte_row, scales, k, group=32):
    if k < 1 or group < 1 or len(byte_row) != (k + 1)//2 or len(scales) != (k + group - 1)//group:
        raise ValueError("packed shape or scale count")
    magnitudes = (0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0)
    result = []
    for index in range(k):
        code = (byte_row[index//2] >> (4*(index%2))) & 15
        result.append(copysign(magnitudes[code & 7], -1.0 if code & 8 else 1.0) * scales[index//group])
    return result

def dot(a, b):
    if len(a) != len(b):
        raise ValueError("K mismatch")
    return sum(x*y for x,y in zip(a,b))

if __name__ == '__main__':
    # 前 32 项 +1,-1 交错，B=1；最后两项 +1.5、+2，A 的第二个 scale 为 2。
    a = unpack(bytes([0xa2]*16 + [0x43]), [1.,2.], 34)
    b = unpack(bytes([0x22]*17), [1.,1.], 34)
    assert dot(a,b)==7.0 and a[:2]==[1.,-1.] and a[-2:]==[3.,4.]
    assert unpack(bytes([0xf8]), [1.], 1)==[-0.]
    try: unpack(bytes([0x22]*17),[1.],34)
    except ValueError: pass
    else: raise AssertionError("missing scale was accepted")
    print("34 logical values; dot=7; wrong scale length rejected")
