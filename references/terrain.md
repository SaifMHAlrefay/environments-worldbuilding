# Terrain

## Sources
Real elevation data (SRTM/DEM converted to 16-bit heightmaps), sculpting, procedural noise +
erosion (Gaea, World Machine, Houdini HeightFields, Blender GN), or a mix.

## Rules
- Real scale: decide metres per pixel and max height before sculpting (e.g. 2 km × 2 km at 1 m/px).
- 16-bit heightmaps avoid terracing; 8-bit only for tiny relief.
- Layer materials by slope (rock on steep), height (snow/sand), curvature (dirt in crevices), and
  painted masks; macro variation textures break tiling.
- Cut roads with splines; flatten under buildings.
- Dunes: wind direction consistent; ripples on the windward side, steep slip faces leeward.

## Unreal
- Landscape (heightmap-based) with layer painting and Runtime Virtual Texturing for blending.
- 5.8 added experimental **Mesh Terrain** (mesh-based terrain supporting overhangs) — check maturity.
- Landscape sizes follow component/section rules; use recommended sizes from Epic docs.

## Blender
- Subdivided grid + Displace modifier with the heightmap (non-destructive), or GN with volume/SDF
  nodes (5.0+) for caves/overhangs. Adaptive subdivision (Cycles) for renders.
