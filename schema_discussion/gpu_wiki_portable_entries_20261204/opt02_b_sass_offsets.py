"""Locate block16 MMA in PTX and cuobjdump --dump-sass files from one assembly."""
import argparse
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path


def ptx_counts(text):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    counts = defaultdict(Counter)
    function = None
    for line in text.splitlines():
        line = line.partition("//")[0]
        header = re.search(r"(?:^|\s)\.entry\s+([\w.$]+)", line)
        if header:
            function = header[1]
        for group in re.findall(r"\btcgen05\.mma\.cta_group::([12])\.kind::mxf4nvf4\.block_scale\.block16\b",line):
            if function is None:
                raise ValueError("MMA outside a PTX entry")
            counts[function][int(group)] += 1
    return dict(counts)


def sass_sites(text):
    positions = defaultdict(lambda: defaultdict(list))
    function = None
    op = re.compile(r"/\*([\da-fA-F]+)\*/\s+(?:@!?\w+\s+)?UTCOMMA(\.2CTA)?\.BLOCK16(?:\s|;)")
    for line in text.splitlines():
        header = re.match(r"\s*Function\s*:\s*(\S+)", line)
        if header:
            function = header[1]
        match = op.search(line)
        if match:
            if function is None:
                raise ValueError("MMA outside a cuobjdump Function")
            positions[function][2 if match[2] else 1].append(int(match[1],16))
    return dict(positions)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ptx",type=Path)
    parser.add_argument("sass",type=Path)
    args = parser.parse_args()
    counts = ptx_counts(args.ptx.read_text())
    offsets = sass_sites(args.sass.read_text())
    if not counts or counts.keys() != offsets.keys():
        raise SystemExit("block16 PTX/SASS function names disagree or no block16 found")
    for function, groups in sorted(counts.items()):
        if groups.keys() != offsets[function].keys():
            raise SystemExit(f"CTA group differs in {function}")
        for group, pcount in sorted(groups.items()):
            values = offsets[function][group]
            digest = hashlib.sha256(function.encode()).hexdigest()[:12]
            print(f"{digest} group={group} PTX={pcount} SASS={len(values)} first_pc={min(values):#x}")
    # Matched static counts are an observation; optimization can change the count.

if __name__ == "__main__":
    main()
