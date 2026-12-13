"""Minimal YAML frontmatter parser for wiki files (stdlib only).

Supports the subset the templates use: scalars, booleans, inline lists [a, b] and block lists.
"""

import re
from pathlib import Path
from typing import Optional, Tuple

KEY_RE = re.compile(r"^([A-Za-z_][\w-]*):\s*(.*)$")


def _scalar(value: str):
    value = value.strip()
    if value in ("true", "false"):
        return value == "true"
    if value in ("", "null", "~"):
        return None
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def _inline_list(value: str) -> list:
    inner = value.strip()[1:-1].strip()
    return [_scalar(item) for item in inner.split(",")] if inner else []


def split(text: str) -> Tuple[Optional[str], str]:
    """Return (frontmatter block without fences, body); block is None if absent."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    after = text.find("\n", end + 4)
    body = text[after + 1:] if after != -1 else ""
    return text[4:end], body


def parse(block: str) -> dict:
    data, current = {}, None
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        item = re.match(r"^\s+-\s*(.*)$", line) or re.match(r"^-\s+(.*)$", line)
        if item and current is not None:
            if not isinstance(data[current], list):
                data[current] = []
            data[current].append(_scalar(item.group(1)))
            continue
        match = KEY_RE.match(line)
        if not match:
            raise ValueError(f"cannot parse line: {line!r}")
        current, value = match.group(1), match.group(2).strip()
        if value.startswith("[") and value.endswith("]"):
            data[current] = _inline_list(value)
        else:
            data[current] = _scalar(value)
    return data


def load(path: Path) -> Tuple[Optional[dict], str]:
    text = path.read_text(encoding="utf-8")
    block, body = split(text)
    return (parse(block) if block is not None else None), body
