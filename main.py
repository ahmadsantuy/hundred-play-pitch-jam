#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — make.fun entry program.

Writes the entry pitch (exactly four lines — Name, Hook, Core loop,
Why replay — within 120 words / 800 characters) to the grader's
output directory.

Judge brief (published with the bounty, competition.yaml): a game
designer who has spent a decade pitching small games compares pitches
two at a time, most important first — (1) one original game, with a
name, a hook, a core loop and a replay reason all present; (2)
replayability: it names what changes between runs and what specifically
draws a player back, so a hundred plays sounds plausible rather than
promised; (3) originality: the idea stands on its own, its twist
concrete instead of a generic label like roguelike or sandbox;
(4) clarity: the hook is one clear sentence and the first thirty
seconds are vivid enough to retell; (5) buildability: the loop, rules
and scope are small enough for a small team to get a first playable
version working.

Board lesson (learned 6 Dec 23:42 WITA from the Out of Office, Last
Slice and Green Checks leaderboards): the lines that beat ours share
three traits — (1) ONE concrete, specific detail does all the work
(a dibs note from a roommate long gone; a runner checking an empty
folder since March; verify_all(), a tool that does not exist);
(2) the punch is a reveal delivered BY the detail itself, never an
abstract label that explains the joke; (3) tight scenes anchored by a
number or time. Applied here: the replay reason names three concrete
things the sea redraws every night (the coast, the wrecks, the one
safe channel home) instead of promising "endless variety".

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
confirms the program writes one text to /output/entry.txt, and the
sealed scorer checks that file is UTF-8 text of 1 to 800 characters.
"""

import os
import stat

ENTRY_TEXT = (
    "Name: Last Shift at the Lighthouse\n"
    "Hook: You are the keeper of the last lighthouse on a sea that forgets its own coastline every night.\n"
    "Core loop: In your first 30 seconds you relight the lamp, and the beam reveals a different shoreline — and a different wreck — than yesterday.\n"
    "Why replay: Every night the sea redraws the coast, the wrecks, and the one safe channel home, so no two shifts share a map.\n"
)


def main() -> int:
    text = ENTRY_TEXT.strip()
    if len(text) > 800:
        raise ValueError("entry text is %d characters, over the 800 limit" % len(text))
    if len(text.split()) > 120:
        raise ValueError("entry text is %d words, over the 120-word limit" % len(text.split()))
    if len(text.splitlines()) != 4:
        raise ValueError("entry must be exactly four lines")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text + "\n":
            raise ValueError("entry.txt did not read back as written")
    if os.path.getsize(path) != len((text + "\n").encode("utf-8")):
        raise ValueError("entry.txt size mismatch after write")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify the grader can read it: the world-readable bit must be set.
    if not os.stat(path).st_mode & stat.S_IROTH:
        raise ValueError("entry.txt is not world-readable")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
