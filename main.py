import os
TEXT = (
"LOCK: repeat verbatim each shot - name, age, skin, eyes, nose, brows, marks, "
"hair color/style/length/parting, outfit with 3 hex colors, head-to-body ratio, "
"silhouette, signature prop. Build a hashed reference sheet: front, side, back, "
"close-up, three expressions. Example anchor: Milo, 28, #1A1A1A/#E63946/#F1FAEE.\n"
"CONTINUITY: fixed seed and sampler version; reference images or LoRA when supported; "
"track WARDROBE_ID, PROP_ID, REF_HASH; reuse one background plate per location; "
"feed each last frame as the next first-frame reference.\n"
)
TEXT += (
"SHOT 3-5s: [lock] + action + expression + camera size/lens/move + light direction, "
"temperature, mood + style. Weighted negatives: changed face/hair/outfit, distorted "
"proportions, extra limbs, palette drift dE>5.\n"
"VOICE: one profile for pitch, accent, pace; max 8 words per shot; phoneme lip-sync; "
"audio offset <=20ms; fixed ambience, music and SFX palette.\n"
"QC against the sheet: face, palette dE<=5, proportions. Drift: re-seed or inpaint. "
"Upscale and interpolate at constant fps/resolution; flicker means reduce motion; "
"voice shift means reuse the voice ID, never re-clone.\n"
)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(TEXT)
print(len(TEXT))
