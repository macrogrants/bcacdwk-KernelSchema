"""Count distinct global address regions and shared bank words for aligned examples."""

from collections.abc import Iterable


def covered(starts: Iterable[int], width: int, granule: int) -> int:
    """Count distinct granules touched, including a vector crossing a boundary."""
    return len({unit for start in starts
                for unit in range(start // granule, (start + width - 1) // granule + 1)})


def warp_offsets(pattern: str) -> list[int]:
    """Model far-apart, line-aligned regions using a 4096-byte separation."""
    addrs = []
    for lane in range(32):
        group, within = divmod(lane, 4)
        if pattern == "A":
            offset = 16 * lane
        elif pattern == "B":
            offset = 4096 * (lane % 2) + 16 * (lane // 2)
        elif pattern in ("C", "D", "E", "F"):
            lanes_per_region = {"C": 16, "D": 8, "E": 2, "F": 1}[pattern]
            region, local_lane = divmod(lane, lanes_per_region)
            offset = 4096 * region + 16 * local_lane
        elif pattern == "J_16lines":
            offset = 128 * (lane // 2) + 16 * (lane % 2)
        elif pattern == "K_same_half":
            offset = 128 * group + 16 * within
        elif pattern == "K_split_half":
            offset = 128 * group + 64 * (within // 2) + 16 * (within % 2)
        else:
            raise ValueError(pattern)
        addrs.append(offset)
    return addrs


def cta_slot(pattern: str, thread: int) -> int:
    """Map a thread in [0,128) to one of the 128 16-byte slots of a 2048-byte tile."""
    warp, lane = divmod(thread, 32)
    if pattern == "identity":
        return thread
    if pattern == "lane_reverse":
        return 32 * warp + 31 - lane
    if pattern == "block_reverse":
        return 127 - thread
    if pattern == "warp_interleave":
        return 4 * lane + warp
    if pattern in ("sector_striped", "pair_contiguous"):
        return 8 * (lane // 2) + 2 * warp + lane % 2
    if pattern == "two_line_striped":
        return 16 * (lane // 4) + 4 * warp + lane % 4
    if pattern == "split_halves":
        line = 8 * (warp // 2) + lane // 4
        return 8 * line + 2 * (warp % 2) + 4 * ((lane % 4) // 2) + lane % 2
    if pattern == "unit8_interleave":
        return 32 * (lane // 8) + 8 * warp + lane % 8
    if pattern == "affine17":
        return (17 * thread) % 128
    if pattern == "bit_reverse":
        return sum(((thread >> bit) & 1) << (6 - bit) for bit in range(7))
    raise ValueError(pattern)


def group_coverage(addresses: list[int], group_size: int, granule: int) -> int:
    """Sum group-local unique counts, counting a shared granule once per group."""
    return sum(covered(addresses[i:i + group_size], 16, granule)
               for i in range(0, len(addresses), group_size))


def bank_reads(words: list[int]) -> tuple[int, int, int]:
    """One warp reading 4 B per lane from 32 shared banks of width 4 B."""
    banks: dict[int, set[int]] = {}
    for word in words:
        banks.setdefault(word % 32, set()).add(word)
    return len(banks), len(set(words)), max(map(len, banks.values()))


if __name__ == "__main__":
    patterns = ("A", "B", "C", "D", "E", "F", "J_16lines", "K_same_half", "K_split_half")
    print("global: pattern sectors32 halves64 lines128 (one full warp, 16 B/lane)")
    for pattern in patterns:
        addresses = warp_offsets(pattern)
        print(pattern, *(covered(addresses, 16, size) for size in (32, 64, 128)))

    print("store: permutation cta32/128 sum_warp32/128 sum_unit8_32/128 (one CTA, 128 lanes)")
    for pattern in ("identity", "lane_reverse", "block_reverse", "warp_interleave",
                    "sector_striped", "pair_contiguous", "two_line_striped",
                    "split_halves", "unit8_interleave", "affine17", "bit_reverse"):
        slots = [cta_slot(pattern, thread) for thread in range(128)]
        if sorted(slots) != list(range(128)):
            raise ValueError(f"{pattern} does not cover the tile exactly once")
        starts = [16 * slot for slot in slots]
        print(pattern, *(f"{group_coverage(starts, group, 32)}/{group_coverage(starts, group, 128)}"
                         for group in (128, 32, 8)))

    print("shared: access used_banks unique_words max_unique_words_per_bank (one warp read, 4 B/lane)")
    for label, stride in (("broadcast", 0), ("row", 1), ("column_pitch32", 32), ("column_pitch33", 33)):
        words = [lane * stride for lane in range(32)]
        print(label, *bank_reads(words))
