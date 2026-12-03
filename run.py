"""Run one Advent of Code solution without third-party dependencies."""

import argparse
import importlib.util
from pathlib import Path
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parent


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int, choices=range(1, 13), metavar="DAY")
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    parser.add_argument("--input", type=Path, help="Use a different input file")
    args = parser.parse_args(argv)
    folder = ROOT / f"Day {args.day}"
    input_path = args.input if args.input is not None else folder / "input.txt"
    try:
        # Preserve whitespace: parsing decisions belong to each solution.
        with input_path.open(encoding="utf-8", newline="") as handle:
            data = handle.read()
    except OSError as error:
        print(f"Cannot read {input_path}: {error}", file=sys.stderr)
        print("Save your personal puzzle input there, or pass --input PATH.", file=sys.stderr)
        return 1
    spec = importlib.util.spec_from_file_location(f"day_{args.day:02}", folder / "solution.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    pending = False
    for part in ((1, 2) if args.part == "both" else (int(args.part),)):
        start = perf_counter()
        try:
            answer = getattr(module, f"part{part}")(data)
        except NotImplementedError:
            print(f"Day {args.day}, part {part}: not implemented yet")
            pending = True
        else:
            print(f"Day {args.day}, part {part}: {answer} ({perf_counter() - start:.6f}s)")
    return 2 if pending else 0


if __name__ == "__main__":
    raise SystemExit(main())
