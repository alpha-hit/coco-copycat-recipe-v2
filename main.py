#!/usr/bin/env python3
"""Round 2 original inspired-by recipe for the Coco Mademoiselle contest.

WIN METHOD -- three original variants drafted in-session:
A. Nine Notes, One Bottle: a 30 ml alcohol spray where every public note
   is a real named ingredient with exact drops, including lychee fragrance
   oil and white musk fragrance oil. Twist: hold back the lychee and half
   the orange, adding them on day 7 so the juicy opening is added fresh
   after the base has settled. CHOSEN: truest to all nine notes, simplest
   to follow, one memorable trick, no steeping and no percentages.
B. Ten-millilitre jojoba roller using the same nine oils. Rejected: oil
   mutes the orange-bergamot sparkle that defines the opening, and a
   roller reads as a skin scent, not a spray eau de parfum.
C. Solid perfume balm in beeswax and jojoba. Rejected: charming and
   travel-friendly, but patchouli swallows the rose and lychee, and
   there is no bright first spray at all.

Original inspired-by blend from the public notes only, not the commercial
formula. Standard library only, deterministic.
"""

import hashlib
import os
import stat

TITLE = "Nine Notes, One Bottle -- a 30 ml inspired-by spray"

NEEDS = [
    "26 ml perfumer's alcohol (or high-proof vodka)",
    "12 drops Sicilian orange oil",
    "16 drops bergamot oil, FCF only",
    "10 drops May rose fragrance oil",
    "8 drops jasmine fragrance oil",
    "6 drops lychee fragrance oil",
    "12 drops patchouli oil",
    "4 drops vetiver oil",
    "8 drops vanilla fragrance oil",
    "10 drops white musk fragrance oil",
    "one 30 ml spray bottle and a small funnel",
]

STEPS = [
    "1. Pour the alcohol into the bottle. Add the base first: patchouli, "
    "vetiver, vanilla and white musk. Swirl for ten seconds.",
    "2. Add the heart: May rose and jasmine. Then the bergamot and half "
    "the Sicilian orange (6 drops). Cap and shake gently.",
    "3. The twist: keep the lychee and the other 6 drops of orange aside. "
    "Rest the bottle 7 days in a dark cupboard, shaking once a day. The "
    "rose sinks into the patchouli while it waits.",
    "4. On day 7, add the lychee and remaining orange, shake, and rest "
    "3 more days. Adding the juiciest notes last keeps the first spray "
    "bright instead of letting it fade into the base.",
    "5. Spray twice on pulse points and once on a coat lining, where the "
    "vanilla-musk base lasts into the next day. Too earthy? Add 4 drops "
    "bergamot. Too sharp? Add 2 drops white musk and rest 2 days.",
]

CLOSING = (
    "Safety: patch-test on the inner elbow and wait 24 hours before "
    "wearing. Use FCF bergamot only -- ordinary bergamot is phototoxic "
    "in sunlight. Keep the bottle away from flame; it is mostly alcohol."
)

# Every public note must appear as a real ingredient, in pyramid order.
INGREDIENT_NOTES = [
    "sicilian orange", "bergamot", "may rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk",
]
BANNED = [
    "exact copy", "identical to the original", "secret formula",
    "leaked", "chanel's formula", "%",
]

PIN_WORDS = 269
PIN_CHARS = 1435
PIN_SHA256 = "452da845c36f7e86ea863ae0f0d102912b85cbeeb7a9e02c8f95f2020d4b9c17"


def build_entry():
    lines = [TITLE, "", "You need:"]
    lines.extend("- " + item for item in NEEDS)
    lines.append("")
    lines.extend(STEPS)
    lines.append("")
    lines.append(CLOSING)
    return "\n".join(lines) + "\n"


def check(entry):
    words = entry.split()
    assert len(words) == PIN_WORDS, len(words)
    assert len(entry) == PIN_CHARS, len(entry)
    digest = hashlib.sha256(entry.encode("utf-8")).hexdigest()
    assert digest == PIN_SHA256, digest
    needs_text = " ".join(NEEDS).lower()
    positions = [needs_text.index(note) for note in INGREDIENT_NOTES]
    assert positions == sorted(positions), positions
    lowered = entry.lower()
    for phrase in BANNED:
        assert phrase not in lowered, phrase
    assert "lychee fragrance oil" in lowered
    assert "white musk fragrance oil" in lowered
    assert "patch-test" in lowered and "fcf" in lowered
    assert "day 7" in lowered


def main():
    entry = build_entry()
    check(entry)
    print(entry, end="")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        assert handle.read() == entry.encode("utf-8")
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644


if __name__ == "__main__":
    main()
