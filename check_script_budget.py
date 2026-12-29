#!/usr/bin/env python3
"""Check a script against the episode's voice budget.

Episode 1 shipped with 61% voice and 33-second silences because the script was
written to a 660 s runtime without counting words. At the narrator's measured
pace (3.1 words/second) a 66 s scene needs roughly 195 words of spoken text.

    python3 check_script_budget.py episodes/episode01/script.txt
    python3 check_script_budget.py episodes/episode02/DRAFT_ep02_script.md
"""

import re
import sys

WPS = 3.08              # measured words/second across 27 clips
SCENE = 66.0
MIN_VOICE = 55.0        # below this, the scene will feel empty
MAX_VOICE = 64.8        # above this, the scene cannot fit its slot


def scenes(text):
    parts = re.split(r"^## Scene ", text, flags=re.M)
    for part in parts[1:]:
        title = part.split("\n", 1)[0].strip()
        body = part.split("\n", 1)[1] if "\n" in part else ""
        body = body.split("\n## ")[0]
        yield title, body


def spoken_words(body):
    """Narration plus quoted dialogue — everything that gets performed."""
    words = 0
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("**") and s.endswith("**"):
            continue                      # NARRATION / DIALOGUE headings
        words += len(re.findall(r"[A-Za-z0-9'’\-]+", s))
    return words


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "episodes/episode01/script.txt"
    text = open(path).read()
    print(f"{path}\n")
    print(f"{'scene':<44} {'words':>6} {'est s':>7} {'air':>6}  verdict")
    worst, total = None, 0.0
    for title, body in scenes(text):
        words = spoken_words(body)
        est = words / WPS
        total += est
        air = SCENE - est
        verdict = "ok"
        if est < MIN_VOICE:
            verdict = f"SHORT — needs ~{int((MIN_VOICE - est) * WPS)} more words"
        elif est > MAX_VOICE:
            verdict = f"LONG — cut ~{int((est - MAX_VOICE) * WPS)} words"
        if worst is None or est < worst[1]:
            worst = (title, est)
        print(f"{title[:44]:<44} {words:>6} {est:>7.1f} {air:>6.1f}  {verdict}")
    print(f"\ntotal estimated voice {total:.0f}s of {SCENE * 10:.0f}s "
          f"({100 * total / (SCENE * 10):.0f}%)")
    if worst:
        print(f"thinnest scene: {worst[0]} at {worst[1]:.0f}s")


if __name__ == "__main__":
    main()
