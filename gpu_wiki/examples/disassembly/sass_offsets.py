"""Locate the .block16 spelling of dense tcgen05.mma in .entry and cuobjdump Function records."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import re


PTX_OP = re.compile(r"\btcgen05\.mma\.cta_group::([12])\.kind::mxf4nvf4\.block_scale\.block16\b")
SASS_OP = re.compile(r"/\*([\da-fA-F]+)\*/\s+(?:@!?\w+\s+)?UTCOMMA(\.2CTA)?\.BLOCK16(?:\s|;)")


def ptx_counts(text):
    # A new .func also ends attribution to the previous .entry. Braces within an entry
    # may merely delimit an inline PTX scope. Comments and quoted strings carry no ops.
    text = re.sub(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"', " ", text, flags=re.S)
    events = re.compile(r"(?<!\w)\.entry\s+([\w.$]+)|(?<!\w)\.func\b|" + PTX_OP.pattern)
    counts = Counter()
    entry = None
    for event in events.finditer(text):
        if event[1]:
            entry = event[1]
        elif event[2]:
            if entry is None:
                raise ValueError("this example handles block16 in PTX .entry functions only")
            counts[entry, int(event[2])] += 1
        else:
            entry = None
    return counts


def sass_sites(text):
    sites = defaultdict(list)
    seen_functions = set()
    function = None
    for line in text.splitlines():
        header = re.match(r"\s*Function\s*:\s*(\S+)", line)
        if header:
            function = header[1]
            if function in seen_functions:
                raise ValueError("repeated Function header: select one cubin and one target")
            seen_functions.add(function)
        op = SASS_OP.search(line)
        if op:
            if function is None:
                raise ValueError("missing cuobjdump Function header")
            sites[function, 2 if op[2] else 1].append(int(op[1], 16))
    return sites


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ptx", type=Path, help="PTX actually assembled for this cubin")
    parser.add_argument("sass", type=Path, help="cuobjdump --dump-sass of the same single-target cubin")
    args = parser.parse_args()
    try:
        counts = ptx_counts(args.ptx.read_text(encoding="utf-8"))
        offsets = sass_sites(args.sass.read_text(encoding="utf-8"))
        if not counts and not offsets:
            raise ValueError("no matching block16 instruction in either input")
        for name, group in sorted(counts.keys() | offsets.keys()):
            key = name, group
            sites = offsets.get(key, [])
            short = name if len(name) <= 64 else "symbol_sha256=" + sha256(name.encode()).hexdigest()[:12]
            first = f"{min(sites):#x}" if sites else "absent"
            print(f"{short} group={group} PTX={counts[key]} SASS={len(sites)} first_relative_pc={first}")
        if counts.keys() != offsets.keys():
            raise ValueError("unpaired function or CTA group in these inputs")
    except (ValueError, OSError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
