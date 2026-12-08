import os

TEXT = """MILO SCENE-LOCK
LOCK verbatim in all prompts: "Milo: round orange tabby, cream muzzle/belly/paws, 3 forehead stripes, teal eyes, nicked left ear, red collar+brass bell, chubby 2-head body, 3D storybook fur. Lantern: amber globe, bamboo ribs, glow." No redesign/extra limbs/text.
TEMPLATE=LOCK+action+"35mm eye-level dolly, teal rainy night, amber key, wet reflections, shallow focus, 24fps".
TOOLS: Flux sheet, 3 views (--cref sheet --cw 100, seed 42) > Kling img2vid 16:9 1080p, 5-8s, motion 3/10, first/last=approved stills > Topaz upscale > DaVinci teal/amber LUT.
SOUND LOCK: rain bed -18 LUFS; piano/strings 4-note motif; 120Hz lantern hum+bell each scene; no dialogue, same mews; duck music -6dB under hum.
SCENES: 1 rainy street, shakes rain off; 2 dim lantern under awning; 3 paw touch, glow wakes; 4 carries it down puddle alley; 5 wind threatens flame, shields it; 6 dawn rooftop, glow meets sunrise, bell rings.
QC: frame 1 vs sheet; redo if stripes/collar/eyes/proportions drift.
"""


def validate(text):
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    for token in ("Milo", "LOCK", "SOUND", "SCENES:"):
        if token not in text:
            raise ValueError(f"missing {token}")
    return text


def main():
    validate(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
