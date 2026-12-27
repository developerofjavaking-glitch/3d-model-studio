# plan.md Template

Complete `plan.md` **after** `research.md` and **before** writing `build.py`.

## 1. Goal, Style, Format & Budgets
- **Subject**: Exact name, region/variant & era
- **Category**: Map/Environment / Character / Animal-Fish-Bird / Vehicle / Architecture / Deshi-Interior-Prop
- **Style**: Realistic / Stylized / Anime-Cel / Cartoon / Low-poly / Hard-surface / Architectural
- **Target Use**: Web/AR / Game Hero / Mobile / Showcase Render / 3D Print
- **Export Formats**: `all` OR specific list (`.glb`, `.fbx`, `.gltf`, `.usdz`, `.obj`, `.stl`, `.blend`) — confirmed by user
- **Triangle Budget**: Target min–max tris (note instanced count separately for maps)
- **Texture Resolution**: `1024` / `2048` / `4096`

## 2. Overall Size & Proportions
- Total dimensions: Width (X) × Depth (Y) × Height (Z) in meters
- Base unit ratio (e.g., `H = 1.0`, head-height ratio for characters, wheelbase ratio for cars)
- Ground plane contact: lowest point sits exactly at `Z = 0.0`
- Forward direction: `-Y`

## 3. Six-View Breakdown
For each view (**Front**, **Back**, **Left**, **Right**, **Top**, **Bottom**), record:
- Overall silhouette shape
- Visible sub-parts & recessed/protruding features
- Key widths/heights/depths
- Reference status (`verified` or `inferred`)

## 4. Cross-View Dimension Check
Verify matching X/Y/Z measurements across all views so nothing clips, floats, or shifts disproportionately.

## 5. Part Table (Macro → Medium → Micro)
| Part Name | Collection | Method (studio function) | Size (X, Y, Z m) | Position (m) | Modifiers | Material & Color (Hex) | Est. Tris |
|---|---|---|---|---|---|---|---|

Always include:
- **Primary silhouette parts**
- **Secondary structural parts** (frames, trim, panels, supports, hinges, glass, interiors, roof eaves, limbs/fins/wings)
- **Tertiary detail parts** (bolts, rivets, screws, vents, seams, handles, piping, cables, catenary wires, corrugated waves, switch toggles, grass tufts, decals, bevels)

## 6. Color Palette & Material Sheet
- **Primary (60%)**: Name, Hex, Metallic, Roughness, Procedural pattern
- **Secondary (30%)**: Name, Hex, Metallic, Roughness, Procedural pattern
- **Accent (10%)**: Name, Hex, Metallic, Roughness, Emission/Coat/Subsurface/Sheen

## 7. Topology, UV, Instancing & Rig Notes
- Non-manifold & watertight strategy (required for 3D print)
- Smooth shading / weighted normals / sharp angle threshold
- UV unwrap & baking margin
- Instancing plan for maps (trees, grass, poles, houses, shops, streetlamps)
- Armature / hierarchy / pivot points (if rigged or interactive)

## 8. Build Order
1. Constants, dimensions & palette setup
2. Material library creation
3. Primary forms blockout (or terrain & roads for maps)
4. Secondary forms & cutouts/recesses (or buildings/furniture/clothing)
5. Tertiary micro-details, wires, fasteners & foliage
6. Bevels, weighted normals, transform apply
7. UV unwrap & packing
8. Render review & iteration

## 9. Self-Critique (Minimum 5 Weaknesses + Concrete Fixes)
1. Weakness: ... → Fix: ...
2. Weakness: ... → Fix: ...
3. Weakness: ... → Fix: ...
4. Weakness: ... → Fix: ...
5. Weakness: ... → Fix: ...

## 10. Checkable Acceptance Criteria
- [ ] Online research completed and cited in `research.md`
- [ ] Silhouette matches all 6 views
- [ ] Zero floating or unintended interpenetrating parts
- [ ] Real micro-detail present (bevels, seams, corrugated waves, fasteners, trim, wires)
- [ ] All meshes have named PBR materials (no default grey); bare STL/PLY excepted
- [ ] Passes the checklist in `realism.md`
- [ ] Textures baked and embedded into exported files
- [ ] `check_model.py` reports zero critical errors and stays within triangle budget
- [ ] `verify.py` passes for every requested format (including `all` when selected)
