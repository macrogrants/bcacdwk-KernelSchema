#!/usr/bin/env python3
"""Copy selected UTF-8 source lines into one ordinary --reference attachment."""
import argparse
from io import StringIO
from pathlib import Path
import sys

CHECKOUT = Path(__file__).resolve().parents[2]
if __name__ == "__main__":
    sys.path.insert(0, str(CHECKOUT))

from schema_extract.tools.common import relative_name, sha256, write_json
from schema_extract.tools.inputs import SourceTree


def extract_file(tree, name, ranges):
    if tree.commit:
        entry = tree.git("ls-tree", "-z", tree.commit, "--", name)
        header, _, raw_name = entry.partition(b"\t")
        if raw_name != name.encode() + b"\0" or not header.startswith((b"100644 blob ", b"100755 blob ")):
            raise ValueError(f"no regular file at {tree.commit}:{name}")
        data = tree.git("cat-file", "blob", header.split()[2].decode("ascii"))
        original = f"{tree.commit}:{name}"
    else:
        data = tree.read(name)
        original = f"worktree:{name}"
    try:
        lines = StringIO(data.decode("utf-8"), newline="").readlines()
    except UnicodeDecodeError as exc:
        raise ValueError(f"{name} is not UTF-8 at byte {exc.start}") from exc

    excerpts = []
    for first, last in ranges:
        if not 1 <= first <= last <= len(lines):
            raise ValueError(f"{name} has {len(lines)} lines; requested {first} through {last}")
        text = "".join(lines[first - 1:last])
        excerpts.append({"lines": [first, last], "sha256": sha256(text.encode("utf-8")), "text": text})
    return {"original": original, "sha256": sha256(data), "excerpts": excerpts}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--ref", metavar="REV", help="read the local Git commit resolved from REV")
    source.add_argument("--worktree", action="store_true", help="read current checkout bytes, including uncommitted files")
    parser.add_argument("--lines", action="append", nargs=3, required=True, metavar=("FILE", "FIRST", "LAST"),
                        help="checkout-relative file and inclusive line numbers (1-based, repeatable)")
    parser.add_argument("--out", type=Path, required=True, metavar="FILE.json", help="write the complete attachment")
    args = parser.parse_args(argv)
    tree = SourceTree(CHECKOUT)
    try:
        if args.ref is not None:
            try:
                revision = tree.git("rev-parse", "--verify", "--end-of-options", args.ref + "^{commit}")
            except ValueError as exc:
                raise ValueError(f"cannot resolve revision {args.ref!r}: {exc}") from exc
            tree.commit = revision.decode().strip()
        output = args.out.parent.resolve() / args.out.name
        selected = {}
        for filename, first, last in args.lines:
            name = relative_name(filename)
            source_file = CHECKOUT / name
            source_entry = source_file.parent.resolve() / source_file.name
            if output == source_entry or (output.exists() and source_file.exists() and output.samefile(source_file)):
                raise ValueError(f"output would overwrite source file: {name}")
            try:
                bounds = int(first), int(last)
            except ValueError as exc:
                raise ValueError(f"{name}: expected integer line numbers, got {first!r} and {last!r}") from exc
            selected.setdefault(name, []).append(bounds)
        if args.out.suffix != ".json":
            raise ValueError("use a .json output file for --reference")
        files = [extract_file(tree, name, ranges) for name, ranges in selected.items()]
        write_json(args.out, {"files": files})
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
