import os
TEXT = (
"LOCK verbatim each shot: name, age, skin, eyes, nose, brows, marks, hair "
"color/style/length/part, outfit + 3 hex, head:body, silhouette, prop. Hashed "
"ref sheet front/side/back/close-up + 3 expressions. Milo 28 #1A1A1A/#E63946/#F1FAEE.\n"
"CONTINUITY: fixed seed/sampler; refs/LoRA if supported; WARDROBE_ID/PROP_ID/REF_HASH; "
"same background plate per location; last frame = next first-frame ref.\n"
)
TEXT += (
"SHOT 3-5s: [lock]+action+expression+camera(size,lens,move)+light(dir,temp,mood)"
"+style. Negatives weighted: face/hair/outfit change, bad proportions, extra "
"limbs, palette dE>5.\n"
"VOICE LOCK: one pitch/accent/pace profile, <=8 words/shot, phoneme lip-sync, "
"A/V offset <=20ms, fixed ambience/music/SFX.\n"
"QC vs sheet: face/palette dE<=5/proportions; drift=re-seed or inpaint; upscale+"
"interpolate, same fps/res; flicker=less motion; voice shift=reuse ID, never re-clone.\n"
)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(TEXT)
print(len(TEXT))
