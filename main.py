#!/usr/bin/env python3
"""Best AI Video Formula for Animation — make.fun entry.

Writes a single-line, repeatable formula to /output/entry.txt: a prompt
template, a six-step workflow, a named tool chain and exact settings that
lock one character, one sound and one look across every scene — applied
scene by scene to the Milo the Orange Cat example.
"""

import os

ENTRY = (
    "LOCK: character sheet — Milo, small orange tabby, big green eyes, blue "
    "knitted scarf — + fixed seed 42 + the same reference image in every "
    "prompt. TEMPLATE: '[CHARACTER], [ACTION], [SETTING], Pixar-style 3D, "
    "soft warm light, 9:16, 24fps, camera [MOVE], motion 5/10'. WORKFLOW: 1) "
    "character sheet + turnaround in Midjourney; 2) storyboard the 3 "
    "scenes; 3) image-to-video in Kling, seed 42, each scene starts on the "
    "previous scene's last frame; 4) one ElevenLabs voice ID per character "
    "for every line; 5) SFX + score in CapCut — rain loop, piano 72 BPM, "
    "same key; 6) one LUT + upscale to 1080p. SCENES: 1) Milo walks alone, "
    "lantern unlit, gentle rain; 2) lantern glows warm gold, rain turns to "
    "sparkles; 3) Milo shares the light under one big umbrella. CHECK: same "
    "eyes, scarf, voice and grade in every scene — if one drifts, "
    "regenerate that scene."
)

# The competition gates entry.txt at 1-1000 characters (line + newline).
# Enforced here so an over-long formula fails loudly at build time,
# not silently on the server.
MAX_CHARS = 1000


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    if "\n" in line:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
