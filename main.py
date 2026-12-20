#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Entry for the make.fun bounty u-bryanphan-one-packet-one-genius-upgrade-2ed9c040: one line, at most
180 characters, written to /output/entry.txt.
"""

import sys
from pathlib import Path

UPGRADE = (
    'Stir in a spoonful of chili crisp at the end—crunchy garlic, '
    'smoky heat, and ruby oil slicking every springy noodle like it '
    'just left a ramen bar.'
)
MAX_CHARS = 180


def check_entry(text):
    """Return text unchanged, or raise ValueError if it breaks a rule."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"entry runs {len(text)} chars, cap is {MAX_CHARS}")
    if text != text.strip():
        problems.append("entry has padding at an edge")
    if "\n" in text or "\r" in text:
        problems.append("entry spills onto a second line")
    if problems:
        raise ValueError("; ".join(problems))
    text.encode("utf-8")
    return text


def pick_destination():
    """Prefer the sandbox output folder, else a local one."""
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        probe = sandbox / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return sandbox / "entry.txt"
    except OSError:
        local = Path.cwd() / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def run():
    text = check_entry(UPGRADE)
    destination = pick_destination()
    destination.write_text(text, encoding="utf-8")
    print(f"entry saved ({len(text)} chars) -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
