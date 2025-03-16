from typing import Iterable, List, Tuple


def _is_fence(line: str) -> bool:
    ls = line.lstrip()
    return ls.startswith("```") or ls.startswith("~~~")


def _trim_trailing_ws(line: str) -> str:
    return line.rstrip(" \t\n\r")


def _normalize_indent(lines: List[str]) -> List[str]:
    # Find minimal indent across non-empty lines
    min_indent = None
    for l in lines:
        if l.strip() == "":
            continue
        leading = len(l) - len(l.lstrip(" \t"))
        if min_indent is None or leading < min_indent:
            min_indent = leading
    if not lines or min_indent in (None, 0):
        return lines[:]
    return [l[min_indent:] if l.strip() != "" else l for l in lines]


def _tidy_block(block: List[str]) -> List[str]:
    # Remove trailing whitespace per line, normalize indent, ensure single trailing newline
    # Convert tabs in leading whitespace to 4 spaces to stabilize indent
    cleaned = [l.replace("\t", "    ") for l in block]
    cleaned = [_trim_trailing_ws(l) for l in cleaned]
    cleaned = _normalize_indent(cleaned)
    # collapse multiple blank lines at end
    while cleaned and cleaned[-1].strip() == "":
        cleaned.pop()
    cleaned.append("")
    return cleaned


def _split_fences(lines: Iterable[str]) -> Iterable[Tuple[bool, List[str]]]:
    in_code = False
    buf: List[str] = []
    fence_line = ""
    for line in lines:
        if _is_fence(line):
            if not in_code:
                # flush prose
                if buf:
                    yield False, buf
                buf = [line]
                in_code = True
                fence_line = line
            else:
                # end code block
                buf.append(line)
                yield True, buf
                buf = []
                in_code = False
                fence_line = ""
        else:
            buf.append(line)
    if buf:
        yield in_code, buf


def format_markdown(text: str) -> str:
    lines = text.splitlines()
    out: List[str] = []
    for is_code, chunk in _split_fences(line + "\n" for line in lines):
        if not is_code:
            # prose: trim trailing ws on each line
            out.extend(_trim_trailing_ws(l) for l in chunk)
            continue
        # code block: keep opening/closing fence, tidy inside
        if len(chunk) >= 2 and _is_fence(chunk[0]) and _is_fence(chunk[-1]):
            opening = _trim_trailing_ws(chunk[0])
            closing = _trim_trailing_ws(chunk[-1])
            body = chunk[1:-1]
            body = _tidy_block(body)
            out.append(opening)
            out.extend(body)
            out.append(closing)
        else:
            # malformed fence; treat as prose
            out.extend(_trim_trailing_ws(l) for l in chunk)
    return "\n".join(out) + ("\n" if not text.endswith("\n") else "")
