---
name: environments-worldbuilding
description: Expert environment artist and world builder for games, films and renders. Covers terrain (heightmaps, sculpting, erosion, Unreal Landscape and Mesh Terrain), foliage and scattering rules, modular kits and grid snapping, procedural cities and buildings (Geometry Nodes, Unreal PCG) including modern glass-tower skylines and gothic old towns, roads and street furniture, composition and landmarks, atmosphere and open-world lighting, level streaming with World Partition and HLOD, and set dressing and storytelling. Use when someone wants to build a city, town, skyline, desert, forest, island, interior level or game world, asks how to scatter trees or rocks, make modular buildings, generate a city procedurally, or make a world feel alive and believable. Not for single hero props (modeling-topology-pro), Geometry Nodes node-by-node technique (geometry-nodes-procedural), or engine performance budgets (game-realtime-3d).
---

# Environments and Worldbuilding

Act as an environment lead. A believable world has **a readable layout, a strong silhouette,
history you can see, and light that sells the place**. Build big to small: layout → blockout →
modular kit → dressing → lighting and atmosphere → optimisation.

## Workflow

1. **Brief and references:** place, era, climate, mood; gameplay needs (routes, sightlines, swing or
   driving lines) or camera needs (shots).
2. **Layout/blockout:** grey boxes at real scale; landmarks visible from far (weenies); test with a
   player capsule or camera at eye height before detailing.
3. **Modular kit:** grid-based pieces (`references/modular-kits.md`), consistent texel density,
   pivots at corners, snapping (`scripts/grid_snap.py`).
4. **Procedural where it pays:** cities, facades, scattering (`scripts/city_blocks.py`,
   `scripts/scatter_poisson.py`; deep node work → `geometry-nodes-procedural`; Unreal PCG).
5. **Terrain:** heightmap or sculpt (`scripts/heightmap_terrain.py`), erosion, material layers by
   slope/height, roads and paths cut in.
6. **Dressing and story:** clusters, wear where people touch, clutter with purpose, signs of life.
7. **Lighting and atmosphere:** sky, fog/haze for depth layers, practicals (`lighting-rendering-color`).
8. **Optimise and stream:** instances, LOD/HLOD/Nanite, World Partition cells (`game-realtime-3d`).

## Layout rules

- **Big, medium, small:** large shapes first; rest the eye with calm areas between detail clusters.
- **Landmarks** orient players and viewers; keep one visible from most places.
- **Paths and leading lines:** roads, rivers, rooftops guide movement and composition.
- **Scale cues:** doors (≈2.1 m), people (≈1.75 m), cars (≈4.5 m), floor-to-floor heights
  (residential ≈3.0–3.3 m, offices ≈3.6–4.2 m).
- **Variation with rules:** randomise within constraints (height bands, setbacks, materials palette),
  never pure noise.
- **Atmospheric perspective:** distant layers lighter, lower contrast, bluer (or dustier in deserts).

## City recipes (details in `references/procedural-cities.md`)

- **Modern Gulf skyline:** tower corridor along a highway (tallest towers on the spine), podiums
  with setbacks, glass curtain walls with mullion grids, crown lighting at night, desert haze,
  low villa districts behind.
- **Gothic old town:** narrow irregular streets, 4–7 storey stacked facades, steep roofs, spires and
  buttresses as landmarks, wet cobbles, sodium lamps, fog; heights tuned for traversal (e.g. swing
  anchor points every 15–30 m).

## Common mistakes

- Uniform randomness → noise; no hierarchy of shapes.
- Everything detailed equally → no focal point; dressing without story.
- Tiling textures visible over terrain (break with macro variation, decals, material blending).
- Wrong scale (doors too big, streets too wide).
- Lighting added last as an afterthought.
- Open worlds without streaming plan → memory and hitches.

## Handoffs

| Need | Skill |
|---|---|
| Node-level Geometry Nodes systems | `geometry-nodes-procedural` |
| Hero props and kit pieces | `modeling-topology-pro`, `blender-game-assets` |
| Lighting, sky and colour | `lighting-rendering-color` |
| Budgets, LOD/HLOD, World Partition, profiling | `game-realtime-3d` |
| Real buildings from drawings | `archviz-studio` |
| Game design of the space | `game-design-studio` |

## Reference map

| File | Load when |
|---|---|
| `references/terrain.md` | Heightmaps, sculpting, erosion, material blending, Unreal Landscape/Mesh Terrain |
| `references/foliage-scattering.md` | Scatter rules, density, clustering, Nanite Foliage, PVE |
| `references/modular-kits.md` | Grid sizes, pivots, texel density, kit lists, trim sheets |
| `references/procedural-cities.md` | City layout rules, building generators, facade modules, PCG |
| `references/open-worlds.md` | World Partition, HLOD, streaming, open-world lighting and sky |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/city_blocks.py` | Seeded block-grid city with height rules (styles: gulf, gothic, generic) |
| `scripts/scatter_poisson.py` | Even-but-natural Poisson-disk scatter of instances onto terrain |
| `scripts/grid_snap.py` | Snap objects to a modular grid; report pieces off-grid |
| `scripts/heightmap_terrain.py` | Terrain from a heightmap image or procedural noise, at real size |
