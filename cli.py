#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path
from formatter import format_markdown


def run(paths, write: bool, check: bool) -> int:
    exit_code = 0
    for p in paths:
        path = Path(p)
        if path.is_dir():
            files = list(path.rglob("*.md"))
        else:
            files = [path]
        for f in files:
            src = f.read_text(encoding="utf-8", errors="ignore")
            out = format_markdown(src)
            if check and out != src:
                print(str(f))
                exit_code = 1
            if write and out != src:
                f.write_text(out, encoding="utf-8")
            if not write and not check and len(paths) == 1 and f == files[0]:
                sys.stdout.write(out)
    return exit_code


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Format Markdown code blocks consistently")
    ap.add_argument("paths", nargs="+", help="Files or directories to process")
    ap.add_argument("--write", action="store_true", help="Write changes in place")
    ap.add_argument("--check", action="store_true", help="Exit non-zero if changes needed")
    args = ap.parse_args(argv)
    return run(args.paths, write=args.write, check=args.check)


if __name__ == "__main__":
    raise SystemExit(main())

