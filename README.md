[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/keyi898/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/keyi898/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Milo Rain Lantern: Scene Lock

A make.fun entry for "Scene-Locked: The Milo Animation Formula": a compact,
scene-by-scene formula for AI-animating *Milo the Orange Cat and the Rain
Lantern* without character, sound, or style drift.

## Run

```bash
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # writes to a chosen path (local verification)
```

Python standard library only; no installs, network, or model calls.

## Formula summary

- **C** — a verbatim character-lock block (same orange tabby, stripes,
  nicked left ear, teal scarf, 2.5-head proportions, 2D storybook style)
  pasted unchanged into every prompt.
- **S** — a sound lock: felt-piano motif at 72 bpm, fixed rain level,
  lantern hum that rises once lit, one reused chirp-meow, -14 LUFS.
- **PROMPT = C + S + scene slots** (place/action/feeling, shot/move,
  palette/light) plus a negative prompt against morphing and style shift.
- **Flow** — character sheet to hero reference, image generation with
  character-reference 0.85 / fixed seed / first+last frames, image-to-video
  at 5s/24fps, last-frame-to-next-first-frame chaining, teal/amber grade.
- **Scenes** — rainy street discovery, alley carry, sheltering on steps,
  rooftop lighting, dawn glow, each reusing C+S.
