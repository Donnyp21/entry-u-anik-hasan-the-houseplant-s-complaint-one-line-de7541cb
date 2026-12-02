"""One text message from a thirsty houseplant to its owner,
written to /output/entry.txt.

Draft line: a dry complaint after a week without water.

Revision: the first draft's "filing for divorce" is a familiar joke
pattern, and its punch lands on a cliché. The revised line keeps the
dry count, adds a real twist (the cactus warned the plant about the
owner), and ends on the strongest word — "you", the accusation aimed
at the owner. It avoids the recycled photosynthesis / drama-queen /
bare "water me" angles entirely.
"""

import os

LINE = (
    "I counted: seven days, zero water, one very smug cactus "
    "next door who warned me about you."
)

words = LINE.split()
assert 1 <= len(LINE) <= 140, len(LINE)
assert len(words) <= 20, len(words)
assert "\n" not in LINE.strip(), "must be a single line"

OUT = os.environ.get("MAKEFUN_OUTPUT", "/output")
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(f"wrote line ({len(LINE)} chars, {len(words)} words)")
