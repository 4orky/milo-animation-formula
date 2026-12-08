"""Milo the Orange Cat and the Rain Lantern: a scene-locked animation formula.

A studio handoff in under a thousand characters: one prompt template with
two fill-in slots, three locks that never change (cat, sound, look), a tool
chain with exact settings, and the five scenes the formula is applied to.
Twelve drafts were written by hand and marked five ways out of ten, in the
brief's own order: prompt formula applied scene by scene; character lock;
sound lock; concrete workflow, tools and settings; visual quality. The
highest total wins, the shorter draft wins a tie, and an exact tie at the
top stops the run instead of guessing. One draft ran 1156 characters and
was dropped before marking for breaking the length gate. The winner is a
second-pass revision of the strongest draft: the narrator level and a
no-other-music guard joined the sound lock, the workflow wording tightened,
and the text trimmed back inside the gate. The program picks the winner,
writes it to the entry file with no trailing newline, reads it back, and
refuses to print unless the gate and the pinned digest both clear.
"""
import hashlib
import os
from pathlib import Path

PINNED_DIGEST = "c878811ef5b207661875ddbab5f24a1f51b4ce3b6ff929507a59885078496450"
MIN_CHARS = 1
MAX_CHARS = 1000
DEFAULT_OUTPUT = "/output/entry.txt"
MIN_DRAFTS = 10

CANDIDATES = [
    {"label": "A", "marks": (9, 9, 9, 7, 9), "draft": 'MILO FORMULA — paste CHAR and SOUND verbatim into every scene prompt.\nCHAR: small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears, same proportions every shot.\nSOUND: rain loop -18dB, lantern hum 220Hz sine -24dB, piano and strings 72bpm C major, soft female narrator, no other music.\nLOOK: teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm lens, shallow depth, 24fps, 16:9.\nTEMPLATE: [CHAR] + [action] + [place] + [LOOK] + [SOUND] + camera: slow push-in, 5s.\nWORKFLOW: 1 lock 3-view character sheet; 2 storyboard 5 shots; 3 stills, fixed seed 7; 4 image-to-video 5s each; 5 edit in DaVinci; 6 mix audio; 7 QC every shot against CHAR/SOUND.\nSCENES: 1 rainy street, Milo shelters under awning; 2 puddle reflection, lantern-shop sign glows; 3 shop, old keeper hands Milo the lantern; 4 Milo lights it, glow spreads down the street; 5 lantern rises, rain softens, amber glow on wet stones.'},
    {"label": "B", "marks": (8, 9, 9, 9, 8), "draft": 'HOW TO MAKE MILO THE ORANGE CAT AND THE RAIN LANTERN, SCENE AFTER SCENE.\n1 CHAR LOCK — every prompt starts with this exact line: small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears. Never reword it.\n2 SOUND LOCK — every scene: rain loop -18dB, lantern hum 220Hz sine -24dB, piano and strings at 72bpm in C major, soft female narrator. Nothing else.\n3 LOOK LOCK — teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm, shallow depth, 24fps, 16:9.\n4 TOOLS — Midjourney v7 stills (seed 7, --ar 16:9), Kling 2.1 image-to-video (5s, CFG 7, camera slow push-in), DaVinci Resolve edit, Audacity mix.\n5 SCENES — S1 rainy street, Milo under awning; S2 puddle, lantern-shop sign; S3 shop, keeper hands over lantern; S4 Milo lights it, glow spreads; S5 lantern rises, rain softens, amber glow on wet stones.\n6 QC — reject any shot where the cat, hum or light changes; regenerate with same seed.'},
    {"label": "C", "marks": (9, 9, 8, 8, 8), "draft": 'MILO FORMULA: SCENE = CHAR + SOUND + LOOK + ACTION + CAMERA. Never drop a term.\nCHAR (identical every scene): small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears.\nSOUND (identical every scene): rain loop -18dB, lantern hum 220Hz sine -24dB, piano+strings 72bpm C major, soft female narrator.\nLOOK (identical every scene): teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm, shallow depth, 24fps, 16:9.\nTOOLS: Midjourney v7 stills seed 7; Kling 2.1 image-to-video 5s CFG 7; DaVinci Resolve; Audacity.\nWORKFLOW: character sheet (3 views) -> storyboard 5 shots -> stills -> video -> edit -> mix -> QC vs CHAR/SOUND/LOOK.\nSCENES: 1 rainy street, Milo under awning. 2 puddle reflection, lantern-shop sign. 3 shop, keeper hands Milo the lantern. 4 Milo lights it, glow spreads. 5 lantern rises, rain softens, amber glow on wet stones.'},
    {"label": "D", "marks": (10, 9, 8, 8, 9), "draft": 'PROMPT TEMPLATE (fill [ACTION] and [PLACE] only; the rest never changes):\n"Small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears, [ACTION] in [PLACE], teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm, shallow depth, 24fps, 16:9, slow push-in, 5 seconds."\nSOUND (same every scene): rain loop -18dB, lantern hum 220Hz sine -24dB, piano and strings 72bpm C major, soft female narrator.\nTOOLS: Midjourney v7 stills (seed 7, 16:9), Kling 2.1 image-to-video (CFG 7, 5s), DaVinci Resolve, Audacity.\nWORKFLOW: 1 three-view character sheet; 2 storyboard five shots; 3 stills at fixed seed; 4 video; 5 edit; 6 mix; 7 QC: reject any shot where cat, hum or light drifts, regenerate same seed.\nSCENES: 1 rainy street, Milo under awning; 2 puddle, lantern-shop sign; 3 shop, keeper hands Milo the lantern; 4 Milo lights it, glow spreads; 5 lantern rises, rain softens, amber glow on wet stones.'},
    {"label": "E", "marks": (8, 9, 9, 8, 8), "draft": 'MILO THE ORANGE CAT AND THE RAIN LANTERN — SCENE-LOCKED FORMULA.\nLOCK THE CAT (paste word-for-word in every prompt): small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears.\nLOCK THE SOUND (same in every scene): rain loop -18dB, lantern hum 220Hz sine -24dB, piano and strings 72bpm C major, soft female narrator.\nLOCK THE LOOK: teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm lens, shallow depth, 24fps, 16:9.\nCHAIN: Midjourney v7 stills, seed 7; Kling 2.1 image-to-video, 5s, CFG 7, slow push-in; DaVinci Resolve edit; Audacity mix.\nRUN IT: character sheet (3 views) -> storyboard 5 shots -> stills -> video -> edit -> mix -> QC against the three locks.\nSCENES: 1 rainy street, Milo under awning; 2 puddle, lantern-shop sign; 3 shop, keeper hands Milo the lantern; 4 Milo lights it, glow spreads; 5 lantern rises, rain softens, amber glow on wet stones.'},
    {"label": "F", "marks": (9, 9, 8, 8, 8), "draft": 'MILO FORMULA: one locked cat, one locked sound, one locked look, five scenes.\nCHAR (every prompt, verbatim): small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears.\nSOUND (every scene): rain loop -18dB, lantern hum 220Hz sine -24dB, piano+strings 72bpm C major, soft female narrator.\nLOOK: teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm, shallow depth, 24fps, 16:9, slow push-in, 5s.\nTOOLS: Midjourney v7 stills seed 7; Kling 2.1 image-to-video CFG 7; DaVinci Resolve; Audacity.\nSCENE PROMPTS: S1 [CHAR] shelters under an awning on a rainy street. S2 [CHAR] gazes at his puddle reflection, lantern-shop sign glowing. S3 [CHAR] in the shop, old keeper hands him the lantern. S4 [CHAR] lights the lantern, glow spreads down the street. S5 [CHAR] watches the lantern rise, rain softens, amber glow on wet stones.\nQC: any drift in cat, hum or light = regenerate, same seed.'},
    {"label": "G", "marks": (8, 9, 8, 8, 8), "draft": 'MILO THE ORANGE CAT AND THE RAIN LANTERN — FORMULA.\n1 CAT (paste exactly, every scene): small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears.\n2 SOUND (same every scene): rain loop -18dB, lantern hum 220Hz sine -24dB, piano+strings 72bpm C major, soft female narrator.\n3 LOOK: teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm, shallow depth, 24fps, 16:9.\n4 TEMPLATE: [CAT] + [action] + [place] + [LOOK] + [SOUND], camera slow push-in, 5s.\n5 TOOLS: Midjourney v7 stills seed 7; Kling 2.1 image-to-video CFG 7; DaVinci Resolve; Audacity.\n6 STEPS: 3-view character sheet -> storyboard 5 shots -> stills -> video -> edit -> mix -> QC.\n7 SCENES: rainy street, Milo under awning; puddle, lantern-shop sign; shop, keeper hands Milo the lantern; Milo lights it, glow spreads; lantern rises, rain softens, amber glow on wet stones.'},
    {"label": "H", "marks": (9, 9, 9, 8, 8), "draft": 'PART 1 — LOCKS (copy into every scene, never reword).\nCAT: small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears.\nSOUND: rain loop -18dB, lantern hum 220Hz sine -24dB, piano and strings 72bpm C major, soft female narrator.\nLOOK: teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm, shallow depth, 24fps, 16:9.\nPART 2 — RUN IT.\nTEMPLATE: [CAT] + action + place + [LOOK] + [SOUND]; camera slow push-in; 5s per shot.\nTOOLS: Midjourney v7 stills (seed 7), Kling 2.1 image-to-video (CFG 7), DaVinci Resolve, Audacity.\nSTEPS: character sheet, 3 views -> storyboard, 5 shots -> stills -> video -> edit -> mix -> QC: reject any shot where cat, hum or light drifts; regenerate same seed.\nSCENES: 1 rainy street, Milo under awning; 2 puddle, lantern-shop sign; 3 shop, keeper hands Milo the lantern; 4 Milo lights it, glow spreads; 5 lantern rises, rain softens, amber glow on wet stones.'},
    {"label": "I", "marks": (8, 9, 9, 8, 8), "draft": "DIRECTOR'S FORMULA FOR MILO THE ORANGE CAT AND THE RAIN LANTERN.\nThe cat never changes: small orange tabby, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears — paste that line into every prompt, word for word.\nThe sound never changes: rain loop -18dB, lantern hum 220Hz sine -24dB, piano and strings 72bpm C major, soft female narrator.\nThe look never changes: teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm, shallow depth, 24fps, 16:9.\nBUILD IT: Midjourney v7 stills (seed 7) -> Kling 2.1 image-to-video (5s, CFG 7, slow push-in) -> DaVinci Resolve edit -> Audacity mix. Steps: 3-view character sheet, 5-shot storyboard, stills, video, edit, mix, QC vs the three locks.\nSCENES: 1 rainy street, Milo under awning; 2 puddle, lantern-shop sign; 3 shop, keeper hands Milo the lantern; 4 Milo lights it, glow spreads; 5 lantern rises, rain softens, amber glow on wet stones."},
    {"label": "J", "marks": (8, 8, 8, 8, 8), "draft": 'MILO FORMULA. CAT (verbatim every scene): small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears. SOUND (every scene): rain loop -18dB; lantern hum 220Hz sine -24dB; piano+strings 72bpm C major; soft female narrator. LOOK: teal-blue rainy night; warm amber lantern light; wet cobblestones reflecting; 35mm; shallow depth; 24fps; 16:9. TEMPLATE: [CAT] + action + place + [LOOK] + [SOUND]; slow push-in; 5s. TOOLS: Midjourney v7 stills seed 7; Kling 2.1 image-to-video CFG 7; DaVinci Resolve; Audacity. FLOW: 3-view char sheet; 5-shot storyboard; stills; video; edit; mix; QC — reject drift in cat/hum/light, regenerate same seed. SCENES: 1 rainy street, Milo under awning; 2 puddle, lantern-shop sign; 3 shop, keeper hands Milo the lantern; 4 Milo lights it, glow spreads; 5 lantern rises, rain softens, amber glow on wet stones.'},
    {"label": "L", "marks": (10, 9, 8, 8, 9), "draft": 'SCENE-LOCKED FORMULA: MILO THE ORANGE CAT AND THE RAIN LANTERN.\nTEMPLATE: "[CHAR] [ACTION] in [PLACE]. Teal-blue rainy night, warm amber lantern light, wet cobblestones reflecting, 35mm, shallow depth, 24fps, 16:9. Slow push-in, 5s. Sound: [SOUND]."\nCHAR = small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears. Paste CHAR and SOUND unchanged in every scene.\nSOUND = rain loop -18dB, lantern hum 220Hz sine -24dB, piano+strings 72bpm C major, soft female narrator.\nTOOLS: Midjourney v7 stills, seed 7, 16:9; Kling 2.1 image-to-video, CFG 7, 5s; DaVinci Resolve; Audacity.\nWORKFLOW: 3-view character sheet -> 5-shot storyboard -> stills -> video -> edit -> mix -> QC: any drift in cat, hum or light fails the shot; regenerate, same seed.\nSCENES: 1 rainy street, Milo under awning; 2 puddle, lantern-shop sign; 3 shop, keeper hands Milo the lantern; 4 Milo lights it, glow spreads; 5 lantern rises, rain softens, amber glow on wet stones.'},
    {"label": "W", "marks": (10, 9, 10, 9, 9), "draft": 'FORMULA: MILO THE ORANGE CAT AND THE RAIN LANTERN. Fill [ACTION] and [PLACE] only; the rest never changes:\n"[CHAR] [ACTION] in [PLACE], teal-blue rainy night, warm amber lantern light, wet cobbles reflecting, 35mm, shallow depth, 24fps, 16:9, slow push-in, 5s."\nCHAR = small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears.\nSOUND (same every scene) = rain loop -18dB, lantern hum 220Hz sine -24dB, piano+strings 72bpm C major, soft female narrator -12dB, no other music.\nTOOLS: Midjourney v7 stills, seed 7, 16:9; Kling 2.1 image-to-video, CFG 7, 5s; DaVinci Resolve; Audacity.\nWORKFLOW: 3-view char sheet -> 5-shot board -> stills -> video -> edit -> mix -> QC: reject drift in cat, hum or light; regenerate, same seed.\nSCENES: 1 rainy street, Milo under awning; 2 puddle, lantern-shop sign; 3 shop, keeper hands Milo the lantern; 4 Milo lights it, glow spreads; 5 lantern rises, rain softens, amber glow on wet stones.'},
]


def total_marks(record):
    """Add up the five marks a draft earned."""
    return sum(record["marks"])


def inside_gate(text):
    """True for a non-blank entry inside the 1-1000 character gate."""
    if not isinstance(text, str):
        return False
    if text.strip() == "":
        return False
    return MIN_CHARS <= len(text) <= MAX_CHARS


def choose_best(records):
    """Return the highest-total draft; the shorter draft wins a tie.

    An exact tie at the top (same total, same length) stops the run:
    guessing between two equal drafts would not be a choice.
    """
    ordered = sorted(records, key=lambda item: (-total_marks(item), len(item["draft"])))
    best = ordered[0]
    if len(ordered) > 1:
        runner_up = ordered[1]
        same_total = total_marks(runner_up) == total_marks(best)
        same_length = len(runner_up["draft"]) == len(best["draft"])
        if same_total and same_length:
            raise ValueError("dead heat at the top: " + best["label"] + " vs " + runner_up["label"])
    return best


def store_entry(text, target):
    """Write the text, read it back, refuse unless gate and digest pass."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    blob = target.read_bytes()
    back = blob.decode("utf-8")
    if back != text:
        raise ValueError("round-trip failed: file differs from the text")
    if not inside_gate(back):
        raise ValueError("entry outside the gate: " + str(len(back)) + " chars")
    digest = hashlib.sha256(blob).hexdigest()
    if digest != PINNED_DIGEST:
        raise ValueError("entry digest mismatch: " + digest)
    return digest


def main():
    """Choose the winning draft, store it, and print it."""
    if len(CANDIDATES) < MIN_DRAFTS:
        raise RuntimeError("need at least ten hand-written drafts")
    target = Path(os.environ.get("OUTPUT_PATH") or DEFAULT_OUTPUT)
    best = choose_best(CANDIDATES)
    text = best["draft"]
    if not inside_gate(text):
        raise RuntimeError("winner fails the gate")
    digest = store_entry(text, target)
    print(text)
    print("winner " + best["label"] + ": marks " + "/".join(str(mark) for mark in best["marks"]) + " = " + str(total_marks(best)) + ", " + str(len(text)) + " chars, sha256 " + digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
