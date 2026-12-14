"""One-liner: the alarm clock's own excuse (cap 200 chars, aim 130-170).

Craft: first-person voice of the clock itself, defensive and aggrieved.
Specifics carry it — a precise 6:47 snooze, a pillow to the face, a spite
backup alarm. The end turn flips blame back onto the sleeper in the last
four words: 'I rang, you negotiated.'
Revision: 'out of spite' kept — it gives the clock a motive, not just a malfunction.
"""
import os
from pathlib import Path

LINE = (
    "I hit snooze for you at 6:47, took the pillow to the face, and watched "
    "you sleep through the backup I set out of spite — I rang, you negotiated."
)
CAP = 200


def validate(text: str) -> None:
    assert len(text) <= CAP, f"{len(text)} chars exceeds cap {CAP}"
    assert 130 <= len(text) <= 170, f"{len(text)} chars outside aim 130-170"
    for anchor in ("snooze", "6:47", "pillow", "backup"):
        assert anchor in text, f"missing anchor: {anchor}"
    assert text.endswith("you negotiated."), "turn must land in the last words"


def emit(text: str) -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    validate(LINE)
    written = emit(LINE)
    print(f"{len(LINE)} chars / {len(LINE.split())} words -> {written}")
    print(LINE)
