# LOCK v1: writes the character-consistency formula to /output/entry.txt.
import os

ENTRY = (
    "LOCK v1. Sheet first: front/side/back + 6 expressions; anchors fixed forever: "
    "round face, teal bob, amber eyes, red scarf, cream sweater, 4-head proportions, "
    "palette #0E7C7B/#F2C14E/#C0392B. 1) Keyframes image-to-video from sheet; same seed "
    "family, reference 0.75-0.9, LoRA/adapter if supported. 2) Every shot prompt: "
    "[anchor block verbatim]+[action]+[camera lens/move]+[light direction/color]+"
    "[flat 2D, clean line]; negative: extra fingers, outfit/hair change, text, watermark. "
    "3) Continuity: lock wardrobe, props, background plate; match eyeline, screen "
    "direction, scarf side; cut on motion; shot N first frame = N-1 last frame for moves. "
    "4) Sound: one cloned voice profile, fixed pitch/speed; dialogue first, lip-sync to "
    "waveform; music -18dB under voice; SFX only for visible actions. 5) QC: anchor check "
    "at every cut, deflicker, inpaint hands/eyes, upscale last; export H.264, -14 LUFS. "
    "Fixes: drift=raise reference; flicker=lower motion; voice drift=reuse profile, "
    "never re-prompt voice."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
