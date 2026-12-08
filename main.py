#!/usr/bin/env python3
"""Write the Scene-Locked Milo animation formula to /output/entry.txt.

Usage: python3 main.py [output_path]   (default: /output/entry.txt)
Stdlib only, deterministic, no network.
"""
import os
import sys

# The formula itself: C = character lock, S = sound lock, reused verbatim
# in every scene prompt so Milo, the rain and the lantern never drift.
ENTRY = """MILO RAIN LANTERN: SCENE LOCK
C verbatim="Milo, orange tabby, round head, amber eyes, cream muzzle/chest/paws, dark stripes, nicked left ear, teal scarf, 2.5-head chibi, 2D storybook, cel shade."
S: felt piano E-G-A-G 72bpm C; rain -18dB; lantern 120Hz hum+tick, louder lit; no speech, same chirp-meow; -14 LUFS.
PROMPT=C+S+"Scene N {place/act/feel}; {shot/move}; {palette/light}; rain reflections. Neg: morph, extra limbs, text, photoreal, style shift."
FLOW: 1 sheet->hero ref. 2 Img char-ref.85 seed4217 16:9 guidance7 first+last frame. 3 Kling/Runway/Luma i2v 5s 24fps motion4/10 seed4217+N. 4 Last=next first. 5 Edit .3s rain fades, teal/amber grade, S stems.
SCENES (C+S each): 1 rainy street wide24 push-in blue-grey, finds unlit lantern. 2 alley tracking-med teal/amber, carries it via puddles. 3 steps low tilt-up, shelters from wind. 4 rooftop close-up, match lit, hum rises, amber rim. 5 dawn wide pull-back, rain ends, glow in puddles, motif resolves.
Reject drift; rerun ref.9."""

def main(argv: list[str]) -> int:
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
