# Foliage and scattering

## Rules of natural distribution
- Cluster, don't sprinkle: big plants with smaller ones around (hero → secondary → tertiary).
- Minimum spacing (Poisson-disk) prevents overlaps; vary scale (±10–30%) and rotation (random Z,
  small tilt).
- Density by masks: slope, height, distance to water/road, shade, painted zones.
- Edges and transitions: grass thins near rock; debris gathers at slope bases.
- Deserts: sparse shrubs in wadis and leeward dune sides, palm clusters near water/settlements.

## Tools
- Blender: Geometry Nodes (Distribute Points on Faces → Instance on Points) with Poisson-disk mode,
  or `scripts/scatter_poisson.py` for quick placement.
- Unreal: Foliage tool, procedural foliage spawner, PCG graphs (production-ready in 5.7), Procedural
  Vegetation Editor and Nanite Foliage (experimental in 5.7), Megaplants assets (5.8).

## Performance
Instances (not copies), LODs/impostors for distance, cull distances, Nanite for dense static
foliage where supported; masked materials are expensive (overdraw).
