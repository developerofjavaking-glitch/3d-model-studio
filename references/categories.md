# Category Blueprints: Maps, Vehicles, Architecture & More

Use these domain blueprints during **Phase 2 (Plan)** and **Phase 3 (Build)** for authentic proportions, rich sub-parts, and automatic shaders/textures. For Bangladeshi/Indian household & bathroom props, see `references/deshi_props.md`. For characters, anime, cartoons, animals, fish, and birds, see `references/characters_creatures.md`.

## 1. Bangladesh & India Rural Maps (`গ্রাম, ক্ষেত, মাঠ, টিনের ঘর, মাটির বাড়ি, বস্তি`)
- **Terrain & Fields (`ক্ষেত ও মাঠ`)**:
  - Wide terrain grid with subtle elevation ripples (`terrain()`), shallow dug pond (`পুকুর`) filled with rippled water shader + brick/mud steps (`ঘাট`).
  - **Paddy fields (`ধান ক্ষেত`)**: Subdivided rectangular plots separated by raised mud bunds (`আইল`, `0.25–0.4 m` wide, `0.2 m` high), alternating lush green, flooded sky-reflecting shallow water, and golden harvest tones.
  - **Dirt roads (`কাঁচা রাস্তা`)**: Slightly sunken curving paths with wheel-rut tracks, grass borders, and small bamboo/concrete culverts.
- **Tin Houses (`টিনের ঘরবাড়ি`)**:
  - Raised mud/brick plinth (`ভিটা`, `0.35–0.6 m` high, resting at `Z=0`).
  - Bamboo/wooden corner posts, framed timber door, barred wooden shutter windows (`জানালা + গ্রিল`).
  - **Real corrugated tin walls & pitched gable/hip roof (`চালা`)** built with `corrugated()` — add overhanging eaves (`0.4–0.6 m`), ridge cap, front veranda (`বারান্দা`) with thinner support posts, slight weathered rust variation.
- **Mud / Clay Houses (`মাটির বাড়ি`)**:
  - Thick battered earthen walls (`0.45–0.6 m` thick), gently rounded corners, recessed small windows with wooden lintels, arched/paneled wooden door.
  - Thick overhanging thatched straw roof (`খড়ের চাল`) or corrugated tin roof, raised mud courtyard (`উঠান`) with haystack (`খড়ের গাদা`) and earthen stove (`মাটির চুলা`).
- **Slum Clusters (`বস্তি`)**:
  - Tightly packed, slightly irregular single/two-story patchwork shanties along narrow alleys (`0.8–1.5 m` wide).
  - Mix corrugated tin sheets, faded brick, painted wood scraps, blue/orange tarpaulin roofs held with tires/bricks, overhanging electrical cables (`wire()`), clotheslines, water barrels, and roadside drains.
- **Village Vegetation (`গাছপালা ও ঘাস`)**:
  - **Instanced** prototypes: Coconut/Palm trees (curved ringed trunk + arched fan fronds), Banana plants (broad curved green leaves), Mango/Banyan trees (forked branches + layered multi-sphere/displaced foliage clusters), Bamboo clumps, and dense instanced grass tufts (`grass()`).

## 2. Deshi Towns & Bazaars (`দেশি শহর ও বাজার`)
- **Street Grid**: Paved asphalt road with dusty brick shoulders, concrete drains with slab covers, curb edges.
- **Shophouses & Market Stalls**: Ground-floor shops with recessed interior bays, rolling steel shutters (half-open or open), corrugated/fabric awnings, painted Bengali/English signboards, counter tables, stocked shelves (see `deshi_props.md`).
- **Overhead Infrastructure**: Concrete/RCC electric poles (`কারেন্টের খাম্বা`), cross-arms, ceramic insulators, cylindrical transformers, drooping sagging wire bundles (`wire()`), cobra-head sodium/LED street lamps (`রোড লাইট`).

## 3. Foreign / International City Maps (`বিদেশি শহর`)
- **Modular Urban Blocks**: Asphalt multi-lane avenues with raised concrete sidewalks, crosswalk stripes, lane markings, curbs, drainage grates, traffic light poles with cantilevered arms, pedestrian signals, bus shelters, benches, bollards, and planters.
- **Buildings**:
  - **Modern Skyscrapers**: Stepped/tapered glass curtain walls with recessed vertical mullions, structural spandrel bands, ground-floor lobby canopy, rooftop HVAC units, antennas, helipad.
  - **European / Classic Townhouses**: Stone plinth, brick/plaster facades, recessed arched windows with sills/cornices, wrought-iron balconies, dormer roofs, shopfront awnings.
  - **Parks & Plazas**: Fountain basin, tiled walkways, instanced manicured trees, warm/cool evening street lamps.

## 4. Cars (everyday, supercar, luxury). Original designs, no brand logos or badges
- **Universal Core**: Real-world wheelbase, track width, ground clearance, roof height, `MIRROR` symmetry, crisp panel gap grooves (`BEVEL` + inset seams), separate treaded rubber tires, multi-spoke alloy rims, brake discs & colored calipers, tinted windows with black gaskets, visible interior (bucket seats, dash, steering wheel, console), recessed headlights/taillights with glass lenses & emissive LEDs, side mirrors, door handles, wipers, license plates, exhaust tips.
- **Wedge supercar**: Low dramatic wedge profile (`H ≈ 1.13–1.18 m`, `L ≈ 4.5–4.8 m`), sharp nose with deep front intakes and splitter, slim angular running lights of your own design, raked windshield, large side intake scoops, rear engine louvers, diffuser with centre exhausts, rear wing.
- **Ultra-luxury sedan**: Upright, long proportions (`L ≈ 5.5–5.8 m`, `H ≈ 1.55–1.65 m`), tall vertical-slat chrome grille of your own design, slim headlights, long sculpted hood, thick C-pillar, large multi-spoke polished rims, two-tone clearcoat.
- **Sport sedan / coupe**: Dynamic stance (`L ≈ 4.7–4.8 m`), sculpted split grille of your own design, deep lower intakes, angular LED lights, hood power dome, flared fenders, quad exhausts, lip spoiler.

## 5. Motorcycles, Bicycles & Helicopters
- **Motorcycle / Bike (`বাইক / মোটরসাইকেল`)**:
  - Tubular trellis/diamond frame, sculpted fuel tank with knee cutouts & cap, ribbed stepped seat, detailed finned engine block & exhaust header + muffler pipe (`tube()`).
  - Front telescopic forks, angled handlebars with grips/levers/mirrors/digital instrument cluster, round/angular headlight housing + emissive lens, rear swingarm, chain sprocket, dual coil springs/monoshock, mudguards, treaded rubber tires on spoked/alloy rims with brake discs, kick-stand resting at `Z=0`.
- **Bicycle (`সাইকেল`)**:
  - Crisp diamond tube frame (`tube()`), fork, curved/flat handlebars with rubber grips & brake levers, bell, front basket (optional), sprung leather saddle on seat post.
  - Chainring + crank arms + pedals + chainstay, thin spoked wheels (`24–32` radial thin spokes + hub + rim + tire), front/rear mudguards, rear carrier rack, kickstand.
- **Helicopter (`হেলিকপ্টার`)**:
  - Streamlined aerodynamic fuselage (`Subsurf` + sculpted nose), wrap-around tinted cockpit canopy with structural mullions & visible twin pilot seats/control panel.
  - Raised engine cowling with side intake grilles & exhaust nozzles, mast assembly with swashplate, control rods, and **4 (or 2/5) tapered airfoil main rotor blades**.
  - Tapered tail boom with horizontal stabilizers, vertical fin, spinning tail rotor assembly, and twin curved tubular landing skids with cross-struts resting at `Z=0`.

## 6. Architecture, Buildings & Interiors
- Give walls real thickness (`0.2–0.35 m`), floor slabs, roofs with overhangs/eaves/fascia/gutters, foundations at `Z=0`.
- Recessed windows with frames, sills, mullions, security grills (for South Asian buildings), and glass panes.
- Paneled doors with frames, hinges, thresholds, handles.
- Furnish interiors using blueprints from `references/deshi_props.md`.


## 7. Robots, mechanical and 3D printing
- Robots: separate part per moving segment, visible joints, one bone per segment, `bind_rigid`.
- Printing: union all parts, walls at least 1.2 mm, check overhangs, flat base, verify size in millimetres.
- Real places: use elevation data and OpenStreetMap (credit "© OpenStreetMap contributors"), extrude footprints with `prism(axis='Z')`.

## 8. Quick measurements
- Furniture: seat 0.45 m, table 0.75 m, kitchen counter 0.90 m. Show joints, aprons, feet, hardware, cushion seams.
- Buildings: floor about 3 m, door 2.1 x 0.9 m, window sill 0.9 m; plinth, reveals, frames, roof overhang, gutters, steps.
