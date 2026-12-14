import os
FORMULA = """1) CHARACTER LOCK (paste verbatim every shot): NAME/AGE; FACE skin, eye shape+color, nose, brows, marks; HAIR color/style/length/part; OUTFIT + 3 hex colors; PROPORTIONS head:body, silhouette; PROP. Ref sheet front/side/back/close-up+3 expressions, hashed. E.g. Milo 28, #1A1A1A/#E63946/#F1FAEE.
2) CONTINUITY: fixed seed, versioned sampler/RNG; refs/LoRA if supported; WARDROBE_ID/PROP_ID/REF_HASH table; same background plate per location; last frame = next first-frame ref.
"""
FORMULA += """3) SHOT (3-5s): [lock] + action + expression + camera (size, lens, move) + lighting (direction, temp, mood) + style. Negative (weighted): face/hair/outfit change, bad proportions, extra limbs, palette dE>5.
4) VOICE LOCK: one profile (pitch/accent/pace), <=8 words/shot, phoneme lip-sync, A/V offset <=20ms, fixed ambience/music/SFX.
5) QC vs ref sheet: face/palette (dE<=5)/proportions; drift = re-seed or inpaint; upscale+interpolate, same fps/res; flicker=less motion; voice shift=reuse voice ID, never re-clone.
"""
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(FORMULA)
print(len(FORMULA))
