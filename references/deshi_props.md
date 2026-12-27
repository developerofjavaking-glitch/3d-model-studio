# Deshi Household, Bathroom, Electronics & Street Props Blueprints

Use these exact structural recipes so everyday Bangladeshi/South Asian home items, bathroom fixtures, electronics, and bazaar infrastructure look genuinely recognizable and finely crafted.

## 1. Ceiling Fan (`সিলিং ফ্যান`)
- Upper ceiling canopy bell (lathed), vertical steel downrod tube (`0.3–0.5 m`), lower motor canopy bell, stepped circular **motor housing** (`Ø 0.22–0.28 m`) with decorative metallic band & cooling slots.
- **3 angled aerodynamic blades** (`0.52–0.62 m` long each, `~8–12°` pitch tilt, slightly flared curved tips) bolted to stamped metal blade brackets with visible hex screws.
- Colors: Cream/ivory `#EAE4D7`, mint/brown trim `#6B4C35`, brass/gold rings `#CFA348`, dark steel downrod.

## 2. Bangladeshi Bathroom & Toilet Fixtures
- **Squat Toilet / Bangla Pan (`বাংলাদেশি পাইখানা`)**:
  - Raised ceramic floor slab surround (`0.70 × 0.55 m`) with sloped inner bowl, recessed circular drain trap collar at bottom rear, and **two raised anti-slip ribbed footrest treads** angled symmetrically left/right.
  - Optional flush tank or low wall water bib tap with curved spout & handle. Glossy porcelain shader (`#EDEFF2`, `Coat=0.85`).
- **Western Commode (`কমোড পায়খানা`)**:
  - Sculpted pedestal base meeting `Z=0`, deep egg-shaped bowl with thick rounded rim, rear **cistern tank** with rounded lid & dual chrome flush button on top.
  - Separate hinged seat ring + slightly arched closed/open lid, side water inlet valve, optional hand-held health faucet/jet spray on flexible coiled hose (`tube()`).
- **Bodna (`বদনা`)**:
  - Use `lathe()` for the iconic bulbous pear-shaped vessel (`H ≈ 0.20–0.24 m`, flared bottom foot ring, wide rounded belly, narrow neck, rolled pouring rim).
  - Smoothly curved tapering **spout** (`tube()`) angling upward from lower belly to above rim level, plus arched D-shaped ergonomic **handle** opposite the spout.
  - Material: Bright glossy blue/green/red molded plastic OR polished brass/stainless steel.
- **Bucket (`বালতি`) & Mug (`মগ`)**:
  - Bucket: Tapered lathed frustum (`H ≈ 0.30–0.38 m`) with 2–3 horizontal stiffening rim ribs near top, side ear lugs, pivoted arched wire/plastic bail handle with thicker grip sleeve.
  - Mug: Cylindrical slightly tapered lathed cup (`H ≈ 0.12–0.14 m`) with pointed pouring lip, ribbed base, curved side handle.

## 3. Bedroom & Living Room Furniture
- **Bed (`বিছানা / খাট`)**: Elevated corner posts with decorative turned finials, carved arched wooden headboard & footboard, side rails, recessed wooden slat platform, plump beveled mattress (`H ≈ 0.16–0.20 m`).
- **Blanket (`কম্বল`) & Pillows (`বালিশ`)**: Pillows built from subdivided beveled cubes pinched at corners & puffed in center with subtle crease wrinkles; blanket draped organically over mattress foot/sides with soft wave ripples (`DISPLACE`/noise) and fabric sheen (`Sheen=0.45`).
- **Sofa (`সোফা`)**: Timber frame/legs, wide padded armrests, distinct segmented seat cushions & angled back cushions with piped edge seam trim, 2–3 accent throw pillows.
- **Almirah / Wardrobe (`আলমারি`)**: Tall steel or wooden cabinet (`0.9–1.2 m W × 0.50 m D × 1.80–1.95 m H`), stepped base plinth/feet, recessed double doors with thin center seam gap, vertical metallic handles, keyhole plate, optional recessed oval/rectangular mirror panel on one door, crown lip on top.
- **Alna / Clothes Rack (`আলনা`)**: Two upright shaped side frames joined by bottom tie rail, 3–4 horizontal wooden/steel hanging bars at stepped heights, optional draped cloth/towel mesh over a bar.
- **Shoe Rack (`জুতা রাখার র‍্যাক`)**: Open upright frame with 3–4 slightly tilted slatted/wire shelves and front lip bar so shoes rest securely.
- **Doors (`দরজা`) & Windows (`জানালা`)**: Outer jamb frame + threshold, recessed multi-panel leaf, 3 barrel hinges, lever/knob handle & lockplate. Windows: outer sill + frame + **security iron grill (`গ্রিল`)** (flat vertical/horizontal/patterned rods) + inner glass/wooden shutter panes with latches.

## 4. Wall Fittings, Tableware & Personal Items
- **Wall Clock (`দেওয়াল ঘড়ি`)**: Lathed circular rim bezel, recessed clock face, 12 raised hour tick markers (4 bolder cardinal ticks), central pin cap, thin hour/minute/red second hands, subtle glass cover.
- **Wall Switch Board (`সুইচ বোর্ড`)**: Beveled rectangular faceplate (`0.18 × 0.12 m`) with corner screw caps, grid of 4–6 angled toggle rocker switches, 1–2 recessed 3-pin socket holes, rotary fan regulator knob, tiny red neon indicator LED.
- **Plates, Bowls & Glasses (`থালা বাসন, পানির মগ, কাচের গ্লাস`)**: Built via `lathe()` with genuine wall thickness and rolled rims. Ceramic/melamine plates with colored rim stripe; transparent thick-bottomed glass tumbler (`IOR=1.50`, `Transmission=0.92`).
- **Shoes (`জুতা`) & Sandals (`স্যান্ডেল`)**: Sculpted sole with tread grooves & heel lift, curved upper toe box, padded collar, tongue, eyelet rings, crisscross curved laces (`tube()`). Sandals: contoured footbed sole + arched Y-strap (flip-flop) or cross straps + heel strap.
- **Wristwatch (`হাত ঘড়ি`)**: Round/squircle machined metal case, knurled crown knob, lug brackets, recessed dial with ticks & hands, curved segmented metal link band or stitched leather strap with buckle.

## 5. Electronics (`টিভি, ল্যাপটপ, পিসি, মোবাইল, চার্জার`)
- **TV (`টিভি`)**: Ultra-thin beveled display panel, dark emissive/glossy screen inset, twin angled V-feet stand (or wall bracket), rear thickened electronics housing with cooling louver slots & side HDMI/USB recess.
- **Laptop (`ল্যাপটপ`)**: Thin beveled aluminum/matte base, recessed keyboard well with individual instanced/arrayed keycaps, recessed trackpad, rear cylinder hinge, open angled lid (`105–115°`) with slim screen bezel & glowing display.
- **PC Desktop (`পিসি`)**: Tower chassis on rubber feet with perforated mesh front panel, visible glowing/dark internal fan rings, tempered glass side window, top power button/USB ports, rear I/O plate; paired monitor, keyboard, and ergonomic curved mouse.
- **Mobile Phone (`মোবাইল`) & Charger (`চার্জার`)**: Rounded chamfered aluminum edge frame, glossy front screen with notch/punch-hole, rear protruding **camera island bump** with ringed glass lenses + LED flash dot. Charger: rounded plug brick with twin/triple metallic prongs, curved USB cable (`tube()`), tiny USB-C/Micro-USB connector plug.

## 6. Street Poles, Road Lights & Bazaar Goods (`কারেন্টের খাম্বা, রোড লাইট, বাজার ও দোকান`)
- **Electric Pole (`কারেন্টের খাম্বা`)**: Tapered octagonal/round RCC concrete pole (`7–10 m` high, `Z=0` base), galvanized steel cross-arms with diagonal angle braces, stacked ribbed **ceramic insulators**, side-mounted cylindrical **transformer drum** with cooling fins and bushings, **drooping sagging overhead cables** via `wire()`.
- **Road Light (`রোড লাইট`)**: Stepped cast-iron/concrete base collar, tapered pole, gracefully curved swan-neck arm, hooded luminaire reflector head with glowing warm-sodium/cool-LED emissive lens panel.
- **Bazaar Shop (`দোকান ও মালপত্র`)**:
  - Concrete/brick stall bay (`2.5–4.0 m` wide), corrugated/striped fabric rain awning, half-raised ribbed rolling metal shutter, wooden sales counter.
  - Multi-tier rear & side wall shelves densely populated with **instanced jars, oil bottles, soda cans, soap boxes, hanging sachet strips**.
  - Floor-front **burlap/plastic rice & lentil sacks (`চালের বস্তা`)** (bulging rounded closed/open sacks with colored grain heap inside), stacked plastic crates, hanging bananas/vegetables, and a painted top signboard.
