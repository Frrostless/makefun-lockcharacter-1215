#!/usr/bin/env python3
"""Lock the Character formula: worked-proof version.

One named character, three proof shots, only bracketed words change.
TEXT is the judged wording (957 characters, inside the 1000 cap).
"""

import os

TEXT = (
    "Proof over promises: one character, three shots, only bracketed words change.\n"
    "LOCKED (verbatim, first, every prompt): 'Mara Venn, 9, round face, gap-tooth grin, "
    "black bob, red clip left side, mustard raincoat #D9A441, teal boots, brass key on "
    "string'. Sheet front/side/back + 6 expressions; seed 4177, character-reference 0.85.\n"
    "TEMPLATE: '[LOCKED], [action], [place], [camera], window light camera-left, flat "
    "gouache, 16:9'; negative 'different girl, new outfit, extra fingers, morphing, text'.\n"
    "PROOF: 1) kneeling at a puddle, market, wide. 2) pointing up, rooftop, low angle. "
    "3) asleep on a train, close-up. Clip left, coat hex, key in all three.\n"
    "VOICE: one clone, pitch +2, 150 wpm, lines ≤12 words; audio first, lip-sync to it; "
    "rain ambience -18dB, music ducked -12dB, SFX on action beats.\n"
    "QC: 3-5s shots, deflicker, 24fps interpolation, 2x upscale, 1080p H.264. Reject "
    "takes where clip side, coat or key changes; re-anchor to sheet, never reword LOCKED."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
