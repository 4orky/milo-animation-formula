# Scene-Locked: The Milo Animation Formula
[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/4orky/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/4orky/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
A formula that makes AI animation video of Milo the Orange Cat and the Rain Lantern hold character, sound and visual quality scene after scene — a prompt template, a workflow, a tool chain with settings, and a scene-by-scene application from the first rainy street to the lantern's glow, all inside 984 characters. Run `python3 main.py` and it writes the formula to `/output/entry.txt`.
## The winning formula
**FORMULA: MILO THE ORANGE CAT AND THE RAIN LANTERN. Fill [ACTION] and [PLACE] only; the rest never changes:
"[CHAR] [ACTION] in [PLACE], teal-blue rainy night, warm amber lantern light, wet cobbles reflecting, 35mm, shallow depth, 24fps, 16:9, slow push-in, 5s."
CHAR = small orange tabby cat, cream belly, white chest patch, big green eyes, pink nose, red scarf, wet fur clumped at ears.
SOUND (same every scene) = rain loop -18dB, lantern hum 220Hz sine -24dB, piano+strings 72bpm C major, soft female narrator -12dB, no other music.
TOOLS: Midjourney v7 stills, seed 7, 16:9; Kling 2.1 image-to-video, CFG 7, 5s; DaVinci Resolve; Audacity.
WORKFLOW: 3-view char sheet -> 5-shot board -> stills -> video -> edit -> mix -> QC: reject drift in cat, hum or light; regenerate, same seed.
SCENES: 1 rainy street, Milo under awning; 2 puddle, lantern-shop sign; 3 shop, keeper hands Milo the lantern; 4 Milo lights it, glow spreads; 5 lantern rises, rain softens, amber glow on wet stones.**
## How it was chosen
Twelve original formula texts were drafted by hand and given five marks out of ten, in the order the brief ranks them: prompt formula applied scene by scene and on-subject; character lock, the same cat described identically every scene; sound lock, music, ambience, voice, rain and lantern hum consistent; concrete workflow, tool chain and settings a production could follow without guessing; visual quality, lighting, colour and camera coherent first frame to last. Biggest total wins, the shorter text wins a tie, and a dead heat at the top stops the run instead of guessing.
47 pts — revised D (winner, 984 chars) — 10/9/10/9/9
44 pts — D prompt-template verbatim with slots (978 chars) — 10/9/8/8/9
44 pts — L template with explicit slots and QC gate (1000 chars) — 10/9/8/8/9
43 pts — A template-first, locks as paste blocks (983 chars) — 9/9/9/7/9
43 pts — B workflow-first numbered steps (978 chars) — 8/9/9/9/8
43 pts — H two-part locks then run (973 chars) — 9/9/9/8/8
42 pts — C equation style (926 chars) — 9/9/8/8/8
42 pts — E checklist style (952 chars) — 8/9/9/8/8
42 pts — F scene-by-scene prompt fragments (968 chars) — 9/9/8/8/8
42 pts — I story-first, formula as director notes (950 chars) — 8/9/9/8/8
41 pts — G dense numbered 1-7 (920 chars) — 8/9/8/8/8
40 pts — J ultra-dense semicolon chain (891 chars) — 8/8/8/8/8
Disqualified before scoring: K settings-heavy production sheet (1156 chars) — over the 1000-character gate.
The second pass revised the top draft D: it added the narrator level (-12dB) and a no-other-music guard to the sound lock, tightened the workflow wording, and trimmed the text back under the gate at 984 characters.
## How to run
`python3 main.py` writes the winning formula to `/output/entry.txt` (or `$OUTPUT_PATH`), verifies it round-trips, checks the 1–1000 character gate, and checks its sha256 before printing.
