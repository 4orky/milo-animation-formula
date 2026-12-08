# The Milo Animation Formula — Scene-Locked
[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) [![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/4orky/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d) [![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/4orky/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

One formula that keeps Milo the Orange Cat and the Rain Lantern steady from the first rainy street to the lantern's glow: a prompt template with two fill-in slots, three locks that never change, a tool chain with exact settings, and the five scenes it is applied to — all in 984 characters. `main.py` picks the winning draft from twelve hand-written candidates, writes it to the entry file, and refuses to print unless the character gate and the pinned sha256 both clear.

## The formula

Line breaks below are only for display; the program's output is the exact 984-character text.

```
FORMULA: MILO THE ORANGE CAT AND THE RAIN LANTERN.
Fill [ACTION] and [PLACE] only; the rest never changes:
"[CHAR] [ACTION] in [PLACE], teal-blue rainy night,
warm amber lantern light, wet cobbles reflecting, 35mm,
shallow depth, 24fps, 16:9, slow push-in, 5s."
CHAR = small orange tabby cat, cream belly, white chest
patch, big green eyes, pink nose, red scarf, wet fur
clumped at ears.
SOUND (same every scene) = rain loop -18dB, lantern hum
220Hz sine -24dB, piano+strings 72bpm C major, soft female
narrator -12dB, no other music.
TOOLS: Midjourney v7 stills, seed 7, 16:9; Kling 2.1
image-to-video, CFG 7, 5s; DaVinci Resolve; Audacity.
WORKFLOW: 3-view char sheet -> 5-shot board -> stills ->
video -> edit -> mix -> QC: reject drift in cat, hum or
light; regenerate, same seed.
SCENES: 1 rainy street, Milo under awning; 2 puddle,
lantern-shop sign; 3 shop, keeper hands Milo the lantern;
4 Milo lights it, glow spreads; 5 lantern rises, rain
softens, amber glow on wet stones.
```

## How the winner was picked

Twelve drafts were written by hand and marked five ways out of ten, in the order the brief ranks them: prompt formula applied scene by scene and on-subject; character lock, the same cat described identically every scene; sound lock, music, ambience, voice, rain and lantern hum consistent; concrete workflow, tool chain and settings a production could follow without guessing; visual quality, lighting, colour and camera coherent first frame to last. Highest total wins, the shorter draft wins a tie, and an exact tie at the top stops the run instead of guessing.

| Draft | Marks | Total | Chars | Notes |
| --- | --- | --- | --- | --- |
| W (revised D) | 10/9/10/9/9 | 47 | 984 | winner |
| D | 10/9/8/8/9 | 44 | 978 | prompt template, verbatim slots |
| L | 10/9/8/8/9 | 44 | 1000 | template, explicit slots, QC gate |
| A | 9/9/9/7/9 | 43 | 983 | template first, locks as paste blocks |
| B | 8/9/9/9/8 | 43 | 978 | workflow first, numbered steps |
| H | 9/9/9/8/8 | 43 | 973 | two parts: locks, then the run |
| C | 9/9/8/8/8 | 42 | 926 | equation style |
| E | 8/9/9/8/8 | 42 | 952 | checklist style |
| F | 9/9/8/8/8 | 42 | 968 | scene-by-scene prompt fragments |
| I | 8/9/9/8/8 | 42 | 950 | story first, director notes |
| G | 8/9/8/8/8 | 41 | 920 | dense numbered list, 1–7 |
| J | 8/8/8/8/8 | 40 | 891 | ultra-dense semicolon chain |

K, a settings-heavy production sheet at 1156 characters, was dropped before marking for breaking the 1000-character gate.

The second pass revised the strongest draft D into W: it added the narrator level (-12dB) and a no-other-music guard to the sound lock, tightened the workflow wording, and trimmed the text back inside the gate at 984 characters.

## Running it

Run `python3 main.py`. It chooses the winning draft, writes it to `/output/entry.txt` (or `$OUTPUT_PATH` when set), reads it back, checks the 1–1000 character gate and the pinned sha256, then prints the formula plus a report line naming the winner, its marks, its length and its digest. The pinned digest is `c878811ef5b207661875ddbab5f24a1f51b4ce3b6ff929507a59885078496450`; the entry file's `sha256sum` must match it exactly.
