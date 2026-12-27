# Character, Anime, Cartoon & Creature Blueprints

Use these blueprints during **Phase 2 (Plan)** and **Phase 3 (Build)** so human characters, anime heroes, cartoons, farm/wild animals, fish, and birds all have authentic proportions, silhouettes, and shaders.

## 1. Universal Humanoid Character Proportions
Always build strictly symmetric with a `mirror()` for paired parts, standing cleanly on `Z = 0` facing `-Y`:
- **Heroic / Realistic Adult**: `7.5–8` heads tall (`H ≈ 1.70–1.82 m` male, `1.60–1.70 m` female).
- **Stylized / Anime Adult**: `6.5–7.5` heads tall (slightly narrower waist, longer legs, larger expressive eyes, sleek stylized hands).
- **Cartoon Comedy / Stylized** (e.g., chunky/lanky duo proportions): `3.5–5.5` heads tall (oversized expressive head, bold silhouette contrast — round barrel belly vs very thin tall frame).
- **Anatomy Checklist**: Head, neck, clavicle/shoulders, ribcage, tapered waist, pelvis, upper/lower arms, wrists, hands (palm + separate thumb + fingers), thighs, calves, ankles, feet with sculpted heels & toes.
- **Armature Rig**: Root → Pelvis → Spine → Chest → Neck → Head; L/R Clavicle → UpperArm → Forearm → Hand; L/R Thigh → Shin → Foot → Toe. Parent with automatic weights and test one natural pose.

## 2. Anime-style characters (original designs)
- **Face & Head**: Crisp slightly triangular stylized jaw, smooth cheek planes, small pointed nose bridge, subtle parted/curved lips, angled expressive brow ridges.
- **Anime Eyes (Critical!)**: Deep-set curved eye sockets with **large oval/almond glossy eyes**: white sclera, **multi-stop vertical gradient colored iris**, dark crisp pupil, bright offset white specular catchlight dots, thick arched upper eyelash mesh, subtle lower lid rim, shaped eyebrows.
- **Anime Hair**: **Never** use a single round sphere! Build **layered sculpted curved hair locks/spikes/strands** using tapered `CURVE` bevel ribbons or extruded `bmesh` spikes sweeping radially from the crown/parting line (front bangs framing forehead/eyes, side tufts past ears, dynamic back spikes or flowing ponytails/long strands for female characters).
- **Iconic Outfit Layering**: Use `SOLIDIFY` and layered shells for headbands with metal plates, high-collar jackets/zippers, vests, flowing capes/cloaks, sashes/belts, woven straw hats, blindfolds, shorts/trousers with rolled cuffs, wraps/bandages, gloves, and open-toe sandals or chunky boots.
- **Shader Look**: Smooth clean PBR colors (`Subsurface = 0.15` warm skin, `Roughness = 0.45–0.55`), glossy eyes (`Roughness = 0.03`), subtle hair sheen (`Roughness = 0.35–0.45`). Optionally add a subtle dark **inverted-hull outline** mesh when anime/cel look is requested (skip for `.stl`/3D print).

## 3. Cartoon characters (original designs)
- Exaggerated readable silhouette: large rounded/oval heads, prominent ears, expressive floating/thick curved eyebrows, stylized sculpted mustache/beard if applicable, bright wide glossy cartoon eyes.
- Bold saturated clothing (tunics/kurtas, vests, dhotis/pants, shoes) with clean `SUBSURF` rounded edges and minimal high-frequency noise so the toy/animation aesthetic pops.
- Clean 4- or 5-finger rounded hands, thick tubular cartoon limbs with gentle joint tapers.

## 4. Real-World Humans & Public Figures (Likeness Workflow)
When the user asks for a **real person** (e.g., creators, leaders, athletes, actors):
- **Permission and honesty**: Model a real person only when the user is that person or has their permission. Code alone gives a stylized likeness, not a photoreal face; for that suggest a licensed base mesh, sculpting or image-to-3D.
- **Key likeness anchors to research first**: Head shape ratio, forehead height, brow arch, nose width/bridge, jawline/chin, cheekbone fullness, hair volume/parting/facial hair, eyewear, signature garment color & silhouette (e.g., saree border/drape + glasses, hoodie + logo color block, blazer).
- Never create harmful, deceptive, or non-consensual depictions of real individuals.

## 5. Domestic & Farm Animals (`গরু, ছাগল, মহিষ, কুকুর, বিড়াল`)
Build with `MIRROR` symmetry + `SUBSURF` / lofted `bmesh` body rings + distinct joint anatomy:
- **Cow (`গরু` — Deshi/Zebu or Dairy)**: Deep rectangular barrel torso, **distinct shoulder hump (`কুঁজ`)** for Deshi breeds, hanging throat **dewlap (`গলকম্বল`)**, broad squared muzzle with nostrils, swept curved horns, drooping leaf-like ears, udder (female), slender legs ending in **cloven hooves**, long thin tail with bushy tuft. Color: white/cream/brown/black-piebald patches.
- **Goat (`ছাগল`)**: Lean compact body, slim angled neck, triangular pointed ears (or drooping ears for Jamnapari), swept ribbed horns, small **chin beard tuft**, stubby upturned tail, delicate cloven hooves.
- **Water Buffalo (`মহিষ`)**: Heavy wide muscular barrel, low-set thick neck, **massive sweeping flat-ribbed crescent horns**, broad wet dark-slate snout, thick sparse-haired dark grey/charcoal hide (`#2B2C2F`, slightly glossy `Roughness=0.58`).
- **Dog (`কুকুর`)**: Deep ribcage tapering to narrow waist, articulated digitigrade hind legs (high hock joint), tapered muzzle with wet black nose pad, triangular/floppy ears, expressive dark eyes, curved/wagging tail, padded paws with toes.
- **Cat (`বিড়াল`)**: Lithe flexible S-curved spine, rounded skull, large forward-facing **triangular ears**, subtle whiskers (`tube()` thin hairlines), vertical-slit glossy eyes, sleek long tail, compact digitigrade legs.

## 6. Wildlife & Big Cats / Mega-Fauna (`সিংহ, বাঘ, চিতা, প্যান্থার, হাতি`)
- **Lion (`সিংহ`)**: Broad muscular shoulders & chest, wide powerful paws, squared snout, tufted tail tip, **sculpted layered multi-lock mane** framing head, jaw, and chest (golden-brown darker toward tips).
- **Tiger (`বাঘ`)**: Heavy muscular build, cheek ruffs, broad skull, thick long banded tail; **procedural orange-to-cream base with dark wavy stripes** (`fur_pattern(..., mode='stripes')`).
- **Cheetah (`চিতা`)**: Sleek aerodynamic greyhound-like waist, deep chest, long slender legs, small rounded head with dark **tear-streak lines** from inner eyes to mouth; **golden tan coat with dark Voronoi spots**.
- **Black Panther (`প্যান্থার`)**: Sleek muscular leopard anatomy in deep satin charcoal (`#1C1D21`, never flat pure black) with subtle sheen so muscle contours stay clearly visible and glossy amber/green eyes.
- **Elephant (`হাতি`)**: Massive domed skull, huge **ribbed fan-like ear flaps**, **long curved tapered segmented trunk** with flared nostril tip, **curved ivory tusks** (`#EAE0C8`, glossy bone), heavy arched spine, thick **columnar pillar legs** with broad flat padded feet & visible toenails, tufted short tail. Wrinkled slate-grey skin bump.

## 7. Aquatic & Semi-Aquatic Creatures (`তিমি, হাঙ্গর, কুমির`)
- **Whale (`তিমি`)**: Streamlined hydrodynamic torpedo body, massive blunt/curved head, long curved **pectoral flippers**, tiny dorsal fin/ridge, pleated ventral throat grooves (for baleen whales), tapering peduncle ending in a **broad horizontal tail fluke**. Countershaded slate-blue back + pale grey-white belly.
- **Shark (`হাঙ্গর`)**: Torpedo fuselage, pointed conical snout, recessed underside jaw with visible triangular teeth rows, **5 angled gill slit recesses** per side, **tall curved triangular dorsal fin**, sweeping pectoral fins, smaller pelvic/anal fins, **vertical crescent caudal tail fin** (upper lobe taller). Countershaded steel-grey top + white underside.
- **Crocodile (`কুমির`)**: Low armored sprawling profile, elongated flattened V-shaped snout with protruding interlocking teeth along jagged jawline, raised eye/nostril ridges, **dorsal rows of raised bony scutes/osteoderms** running down back & tail, muscular splayed clawed legs, long powerful **laterally flattened serrated tail**. Dark olive-brown rough scaly bump shader.

## 8. Birds (`মুরগি, দোয়েল, কোয়েল, টিয়া, হাঁস`)
- **Chicken / Rooster (`মুরগি`)**: Plump rounded body, curved neck, **red scalloped crest comb & hanging throat wattles**, sharp curved beak, layered folded wing shells, arched layered tail plume feathers, thin scaly legs with **3 forward + 1 rear splayed toes**.
- **Magpie-Robin (`দোয়েল`)**: Sleek small songbird, slender straight black beak, glossy **iridescent jet-black head/back/throat** sharply contrasting with **bright white belly & white wing-bar stripe**, signature **long upturned cocked tail**.
- **Quail (`কোয়েল`)**: Compact round low-slung body, short fine beak, tiny stubby tail, mottled warm-brown/buff/cream speckled feather shader.
- **Parrot (`টিয়া`)**: Slender upright posture, vivid emerald-green plumage, **strong curved bright-red hooked beak**, distinctive thin rose/black neck collar ring (for Rose-ringed Parakeet / টিয়া), long sharply tapered blue-green tail feathers, zygodactyl gripping toes.
- **Duck (`হাঁস`)**: Buoyant boat-shaped body, graceful curved S-neck, broad **flattened rounded orange bill**, glossy waterproof feathers (emerald-green head option for male mallard or pure white/brown), tucked wings, upturned short tail, **broad orange webbed feet**.


## Building organic bodies
Block out torso, neck, head and limbs with overlapping `sphere`, `tube` (use `taper`) and `loft`, then call `organic(name, parts, mat, voxel=...)` to fuse them into one skin. Add eyes, horns, claws, hair locks and clothing afterwards as separate parts. Rig the skin with `bind_auto`.
