# Materials

`preset(kind, name=None, **override)`: car_paint, steel, chrome, gold, copper, dark_metal, rubber,
plastic, ceramic, glass, leather, fabric, skin, foliage, soil, water, lamp.

`material(name, color, rough, metal, emit, transmission, alpha, coat, ior)`; colour is '#RRGGBB'.

Procedural (baked to textures automatically before export):
`noisy(name, a, b, scale, rough, bump, stretch)` for stone, plaster, rust, grass, cloth;
`wood(name, light, dark)`; `brick(name, color, mortar, scale)`.

## Realism
- Metal is 0 or 1. Keep non-metal colours away from pure black and pure white.
- Vary roughness between parts; identical roughness everywhere looks like plastic.
- Reuse one material object for one surface type, so the file stays small.
- Coat, transmission and emission support differs between apps; check in the target.
- Object-space textures use each object's local axes, so wood grain follows local Z.
  Horizontal boards may show cross grain; stretch a separate material for them if it shows.

## Realism helpers
`weathered(name, color, rough, metal, dirt=0.35, wear=0.0)` for almost any real surface (bake it).
`terrain_mat()`, `fur_pattern(mode='stripes'|'spots')`.
Water and glass: `preset('water')`, `preset('glass')`.

## Palette and value tables
Use about 60 % main colour, 30 % supporting, 10 % accent. Values below are starting points for
`material()` / `weathered()`.

### Palette
Define a cohesive palette at the top of `build.py` (converted from hex using `hex_color()`):
- **Primary Color (60%)**: Dominant body/structure color (never pure `#000000` or pure `#FFFFFF`; clamp albedo between `~0.03` and `~0.85` linear so lighting & shadows read properly).
- **Secondary Color (30%)**: Supporting trim, structural accents, interior panels, frames.
- **Accent Color (10%)**: Hardware, buttons, badges, emissive indicators, highlights.

### Surface values
| Material Type | Base Color Idea | Metallic | Roughness | Extra Settings |
|---|---|---|---|---|
| Car Paint (Luxury Gloss) | Metallic red / gold / emerald / matte pearl | `0.15–0.35` | `0.12–0.22` | `Coat Weight = 1.0`, `Coat Roughness = 0.03` |
| Corrugated Tin (`টিন`) | `#9BA3AB` (new) / `#7B6E63` (weathered) | `0.85` | `0.38–0.62` | Noise rust variation + AO darkening |
| Mud / Clay Wall (`মাটির ঘর`) | `#9B7857` / `#8C6848` | `0.0` | `0.88–0.96` | Voronoi + noise bump (`0.22`) |
| Thatched Straw (`খড়ের চাল`) | `#A68D52` | `0.0` | `0.90–0.96` | Stretched directional noise bump |
| Ceramic / Porcelain (Toilet/Plate) | `#EDEFF2` | `0.0` | `0.08–0.16` | `Coat Weight = 0.85`, `Coat Roughness = 0.05` |
| Bamboo (`বাঁশ`) | `#B49B65` / `#8F7A48` | `0.0` | `0.48–0.64` | Stretched grain bump |
| Brushed Steel / Aluminum | `#B8BEC6` | `1.0` | `0.22–0.38` | Directional noise bump |
| Raw Iron / Dark Steel / Grill | `#3A3E44` | `0.92` | `0.45–0.65` | Noise roughness variation + AO darkening |
| Brass / Gold Trim | `#D4AF37` / `#C49A45` | `1.0` | `0.18–0.35` | Subtle smudge roughness |
| Matte ABS Plastic (Fan/Bodna/Bucket) | Bright blue/red/green/cream | `0.0` | `0.35–0.52` | Fine micro-noise bump |
| Rubber / Tire | `#1F2124` (never pure black) | `0.0` | `0.78–0.92` | Fine grain bump |
| Painted / Polished Wood | Warm teak/mahogany/oak | `0.0` | `0.38–0.64` | Stretched wave/noise grain bump |
| Concrete / Brick / Plaster | `#8A8882` / `#9E5340` | `0.0` | `0.78–0.95` | Brick / Voronoi + Noise bump |
| Glass / Lens / Tumbler | `#E8F2F8` (tinted if needed) | `0.0` | `0.02–0.08` | `Transmission Weight = 0.92`, `IOR = 1.50` |
| Fabric / Cloth / Blanket / Sari | Muted or vibrant woven tone | `0.0` | `0.85–0.95` | `Sheen Weight = 0.45`, weave bump |
| Skin (Organic / Human / Character) | Warm/olive/brown/fair undertone | `0.0` | `0.42–0.58` | `Subsurface Weight = 0.18–0.28` |
| Anime Hair / Stylized Fur | Saturated or natural | `0.0` | `0.32–0.48` | Subtle anisotropic sheen / gloss |
| Water (Pond / River / Sea) | `#235D6B` / `#1D4B59` | `0.0` | `0.04–0.10` | `Transmission = 0.65`, wave bump |
| Paddy Grass / Field Terrain | `#4E7A32` / `#6E8C3A` | `0.0` | `0.82–0.94` | Slope/height blend with dirt `#6F5A3E` |
| Emissive Light / LED / Screen | Amber / Cyan / Warm White | `0.0` | `0.20` | `Emission Color` + `Emission Strength = 4.0–12.0` |

## Baking
Node-based colour does not survive GLB, FBX, OBJ or USDZ unless baked; `pipeline.py` bakes colour,
roughness, metallic, normal and emission. Use `--texture 2048` for close-up realism.
