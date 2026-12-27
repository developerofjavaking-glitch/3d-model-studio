---
name: 3d-model-studio
description: Build real, downloadable 3D models and scenes with Blender Python (props, furniture, vehicles, buildings, Bangladeshi/South Asian village and town scenes, characters, animals, robots, 3D maps, printable objects) and deliver exactly the file format asked for (GLB, glTF, FBX, OBJ, STL, PLY, USDZ, BLEND, PNG render, MP4 turntable). Use whenever the user asks for a 3D model, asset, character, animal, scene, map or printable object, or mentions those formats, even in a short prompt like "make a car" or "টিনের ঘরের 3D মডেল বানাও". Asks all questions once, including the format, then builds and renders without further questions.
compatibility: Python with the bpy module, or Blender 4.5 LTS or newer. scripts/setup_blender.py --install fetches bpy when the network allows.
---

# 3D Model Studio

Flow: **one round of questions → build → render → review → deliver the files asked for.**
Reply in the user's language.

## Step 0: intake (one time only)
Read `references/intake.md`. Send one message with every open question, format first, then wait.
If the prompt already answers everything, or says "don't ask", skip to Step 1.
"You choose" / "তুমি ঠিক করো" means use the defaults.

After the answer, work straight through to delivery. Do not stop to ask for plan approval or to
confirm choices; make a sensible decision and list it at the end. Stop only if the build is truly
impossible (no Blender, a format that cannot be produced), and say why with the closest alternative.

For a change request ("make it red", "also give STL"), edit `build.py` or the format list and rerun;
do not repeat the intake.

## Step 1: setup
`python scripts/setup_blender.py --install`. Run all later commands with the Python it prints
(`READY python: ...`). If Blender cannot be obtained, say so and give the build script instead.
Never claim a file exists that was not exported and verified.

## Step 2: research and plan
Search for real dimensions, views of each side, parts and materials (`references/research.md`);
without web access, label sizes as estimates. Write a short `brief.md` (the intake answers, size,
budget) and a part table with sizes and positions (`references/planning.md`). For a simple prop
keep this to a few lines. Read only the blueprint that fits:
- `references/categories.md`: maps, village, bazaar, city, vehicles, buildings, furniture
- `references/deshi_props.md`: Bangladeshi household, bathroom, electronics, street items
- `references/characters_creatures.md`: people, anime and cartoon, animals, fish, birds

## Step 3: build
Copy `scripts/build_template.py` to `build.py`. Use the `studio` library (`references/modeling.md`,
`references/materials.md`): one function per part, metres, Z up, front faces -Y, ground at z = 0,
sizes as named constants. Start from the closest file in `examples/` (`chair.py`, `sports_car.py`,
`cottage.py`, `tin_house.py`, `robot.py`).

Every visible part gets a deliberate colour and material. Work in passes: blockout, main forms,
detail, materials. Read `references/realism.md` before the detail pass.

## Step 4: review, then run
While iterating, use the quick steps:
```
python scripts/run.py build.py work/model.blend
python scripts/check_model.py -- work/model.blend --budget 100000
python scripts/render_views.py -- work/model.blend work/renders --size 512
```
**Open `work/renders/hero.png`, `sheet_color.png` and `sheet_clay.png` and look at them.** Score 1-5:
silhouette, proportions, detail, materials, construction, realism. Fix floating or intersecting
parts, flat colour, wrong scale. Repeat until all are 4+ (at most 5 rounds). A passing check is not
a visual review; if images cannot be viewed, say so.

Then produce the final files with the user's formats:
```
python scripts/pipeline.py build.py --formats glb,fbx,png --name tin_house --out work --texture 2048
```
`--formats` accepts glb, gltf, fbx, obj, stl, ply, usdz, blend, png, mp4, all (model formats).
The pipeline builds, checks, renders, bakes, exports, re-imports to verify, and fills `work/deliver/`.
`mp4` is the slowest step: `turntable.py` pauses before a time limit and continues when rerun
(the pipeline prints the exact commands). If another step hits a time limit, run the pipeline's
steps one by one. With a `blender` binary: `blender -b --python-exit-code 1 --python <script> -- <args>`.

## Step 5: deliver
Copy `work/deliver/*` to the place the user can download from and present them with the
file-presenting tool if there is one. Only the requested formats, plus `hero.png` as a preview.
Report briefly: triangle count, real size, choices made for them, and any weak point.
Problems: `references/troubleshooting.md`.

## Rules
- Downloaded assets only under CC0 or CC-BY with credit. Never rip models.
- No trademarked characters, logos or a real person's likeness without permission; offer an original design.
- STL and PLY carry no colour; say so when chosen.
- Code modelling is strong for hard-surface, architecture and stylized work and weak for photoreal
  faces and animals. Say so in the intake message when it applies.
