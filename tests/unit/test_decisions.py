"""`docs/DECISIONS.md` — a decision number names exactly one decision.

Numbers are identities in this project: code comments, lyrics files, cards and other decisions cite
them, and a citation is only as good as the number is unique. Four numbers were each used twice
before this test existed — D-034, D-093, D-094 and D-095 — and every one of the 22 citations of them
had to be read in context to find out which entry it meant (D-122).
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

DECISIONS = Path(__file__).resolve().parents[2] / "docs" / "DECISIONS.md"
HEADING = re.compile(r"^### (D-\d{3,}) ·", re.MULTILINE)


def test_every_decision_number_heads_exactly_one_entry() -> None:
    text = DECISIONS.read_text(encoding="utf-8")
    numbers = HEADING.findall(text)
    assert len(numbers) == text.count("\n### D-"), (
        "a decision heading no longer reads `### D-NNN ·`"
    )
    repeated = sorted(number for number, count in Counter(numbers).items() if count > 1)
    assert not repeated, (
        f"{', '.join(repeated)} head more than one decision — give the later entry the next free "
        "number and note the old one in its heading (D-122)"
    )
