# Intake: one round of questions, then build

Ask everything in ONE message, in the user's language. Skip any question the prompt already answers.
After the reply, ask nothing more: fill gaps with the defaults and start building.

| # | question | options | default |
|---|---|---|---|
| 1 | File format (multi-select) | GLB, glTF, FBX, OBJ, STL, PLY, USDZ, BLEND, PNG image, MP4 turntable, ALL | GLB |
| 2 | Where will it be used? | web/AR, game, render/video, 3D print, Blender editing | from format |
| 3 | Style | realistic, stylized/cartoon, anime, low-poly | realistic (low-poly for mobile games) |
| 4 | Detail | light, medium, high | medium |
| 5 | Size | exact measurement, or real-world size | real-world size |
| 6 | Colour / material | user's choice, or designer's choice | designer's choice |
| 7 | Animation | none, turning parts, walk/idle | none |

Ask 7 only for things that can move; ask print size instead of 7 for 3D printing.

## Bengali message template
> বানানোর আগে একবারে জেনে নিই (যেমন লিখুন: `1: GLB+FBX, 2: game, 3: realistic`):
> 1. কোন ফরম্যাট? GLB / glTF / FBX / OBJ / STL / PLY / USDZ / BLEND / PNG ছবি / MP4 ঘূর্ণন ভিডিও / সব
> 2. কোথায় ব্যবহার করবেন? ওয়েব-AR / গেম / রেন্ডার / 3D প্রিন্ট / Blender এ এডিট
> 3. স্টাইল? বাস্তবের মতো / কার্টুন / অ্যানিমে / লো-পলি
> 4. ডিটেইল? হালকা / মাঝারি / বেশি
> 5. সাইজ? মাপ দিন, না হলে বাস্তব মাপ
> 6. রং? আপনার পছন্দ, না হলে আমি ঠিক করব
> 7. অ্যানিমেশন লাগবে?
>
> "তুমি ঠিক করো" লিখলেই আমি শুরু করে দেব।

With a tappable-choice tool that allows only a few questions, ask format, style and use there;
take the defaults for the rest and say so.

## Detail levels
| level | triangles | texture |
|---|---|---|
| light | 5k-30k | 1024 |
| medium | 30k-120k | 2048 |
| high | 120k-500k | 4096 for close-ups, else 2048 |

## Format notes to mention only when chosen
STL: no colour, millimetres. PLY: geometry only. MAX, MA, C4D, SKP, STEP: not produced; offer FBX/OBJ/GLB.
