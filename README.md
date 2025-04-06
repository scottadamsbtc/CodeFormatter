CodeFormatter
================

A small solo utility to consistently format code snippets in Markdown docs.

Goals
- Detect fenced code blocks in `.md` files
- Normalize indentation and trailing spaces
- Optionally apply simple language-specific tweaks (JS/TS/Python)
- Provide a CLI with dry-run and write modes

Usage
- Format file and print to stdout: `python cli.py README.md`
- Check mode (non-zero if changes needed): `python cli.py --check docs/`
- Write changes in place: `python cli.py --write examples/sample.md`

Notes
- This is a hobby project; no runtime guarantees.
- No external deps required to run the basics.
