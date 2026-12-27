import io
import os
import sys
from collections import namedtuple
from typing import Callable, Tuple

LIMIT_MIN = 1
LIMIT_MAX = 160
FALLBACK_OUTPUT = "/output/entry.txt"

SEGMENTS: Tuple[str, ...] = (
    "Since 2021 Greg puts my buzzing Casio in a pie tin Mondays—",
    'at 6:47 he used oven mitts to free the "cicada" off the balcony. ',
    "His Xbox is on eBay. Freed too.",
)

Rule = namedtuple("Rule", ("label", "check"))
WriteReport = namedtuple("WriteReport", ("path", "chars", "bytes_written"))

RULES: Tuple[Rule, ...] = (
    Rule("non-empty text", lambda s: bool(s.strip())),
    Rule("no line breaks", lambda s: ("\n" not in s) and ("\r" not in s)),
    Rule("character bounds 1..160", lambda s: LIMIT_MIN <= len(s) <= LIMIT_MAX),
)


def build_line() -> str:
    return "".join(SEGMENTS)


def verify_rules(text: str, rules: Tuple[Rule, ...] = RULES) -> None:
    for rule in rules:
        predicate: Callable[[str], bool] = rule.check
        if not predicate(text):
            raise RuntimeError(f"Entry failed validation rule: {rule.label}")


def persist_utf8(destination: str, text: str) -> WriteReport:
    parent = os.path.dirname(os.path.abspath(destination))
    if parent:
        os.makedirs(parent, exist_ok=True)
    encoded = text.encode("utf-8")
    with io.open(destination, mode="wb") as stream:
        written = stream.write(encoded)
    return WriteReport(path=destination, chars=len(text), bytes_written=written)


def run(args: list[str]) -> int:
    target = args[0] if args else FALLBACK_OUTPUT
    line = build_line()
    verify_rules(line)
    persist_utf8(target, line)
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
