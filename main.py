"""Generate the validated competition entry for Monday Ate My Alarm."""

from pathlib import Path
import sys

EXCUSE = (
    "My Monday rule: Tariq keeps my twin-bell alarm. "
    'He pulled the battery at 6:47 because I "looked busy dreaming." '
    "Priya already owns my 9:03. Eviction pending."
)


def emit_entry(destination: str) -> int:
    if EXCUSE.endswith(("\n", "\r")):
        raise ValueError("Entry text cannot end with a newline.")
    if not EXCUSE.strip():
        raise ValueError("Entry text cannot be blank or whitespace.")
    length = len(EXCUSE)
    if length < 1 or length > 160:
        raise ValueError(f"Entry text must be 1..160 characters, got {length}.")

    out = Path(destination)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return length


if __name__ == "__main__":
    output_location = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    emit_entry(output_location)
