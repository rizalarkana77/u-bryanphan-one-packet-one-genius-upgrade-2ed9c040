#!/usr/bin/env python3
"""One packet of instant noodles, one genius upgrade.

The upgrade is a spoonful of chili crisp, stirred in at the very
end so the garlic stays crunchy. Smoky heat, ruby oil, springy
strands: a packet that tastes like it just left a ramen bar.
"""

import sys
from pathlib import Path

CAP = 180
THE_UPGRADE = (
    "Stir in a spoonful of chili crisp at the end\u2014crunchy garlic, "
    "smoky heat, and ruby oil slicking every springy noodle like it "
    "just left a ramen bar."
)


def taste_check(sentence):
    """One sentence, under the cap, naming one practical upgrade."""
    assert sentence, "an empty bowl helps nobody"
    assert len(sentence) <= CAP, f"{len(sentence)} chars, cap is {CAP}"
    assert sentence == sentence.strip(), "no padding on the plate"
    assert "\n" not in sentence, "one sentence, one line"
    assert sentence.endswith("."), "the sentence must land"
    assert "chili crisp" in sentence, "the upgrade must be named"
    sentence.encode("utf-8")
    return sentence


def serving_counter():
    """Sandbox output if we can, a local folder if we must."""
    for candidate in (Path("/output"), Path.cwd() / "output"):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            test = candidate / ".taste-test"
            test.write_text("hot", encoding="utf-8")
            test.unlink()
            return candidate / "entry.txt"
        except OSError:
            continue
    raise RuntimeError("no counter to serve the entry on")


def main():
    sentence = taste_check(THE_UPGRADE)
    counter = serving_counter()
    counter.write_text(sentence, encoding="utf-8")
    print(f"served hot, chili crisp on top: {len(sentence)}/{CAP} chars -> {counter}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
