#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to /output/entry.txt.
"""
import os

FORMULA = (
    "MILO FORMULA: "
    "LOCK (paste verbatim every scene): Milo, small orange tabby, round face, "
    "big amber eyes, white chest, short tail, head:body 1:1.2, 3D Pixar fur, "
    "orange #E8823A, cream belly. Seed all shots from one still. "
    "TEMPLATE: [LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND]. No extra cats, "
    "text, morphing, colour shift. SCENES: 1 Rainy street: Milo shelters under "
    "an awning, rain streaks, puddle reflections, low angle. 2 First lantern: "
    "Milo finds a glowing paper lantern, warm light on wet fur, push-in. "
    "3 Carrying it: lantern swings, light pools on cobbles, tracking shot. "
    "4 The glow: lantern lifts, rain softens, golden rim light, wide shot, "
    "flame in his eyes. SOUND: rain -18dB always, lantern hum 220Hz -30dB from "
    "scene 2, same piano motif, C major, 72bpm, no dialogue, one whispered "
    "line in scene 1. TOOLS: Runway Gen-4, seed locked, motion 5; Midjourney "
    "--style raw --chaos 5; Topaz 2x; DaVinci: teal-orange LUT, grain 8, "
    "1080p24, -16 LUFS. CHECK: frame 1 vs last, same cat/palette/hum."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
