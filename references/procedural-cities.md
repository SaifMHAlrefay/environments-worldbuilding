# Procedural cities and buildings

## Layout hierarchy
1. Road network (highway spine → arterials → local streets) — major roads first.
2. Blocks between roads; parcels (plots) by subdividing blocks.
3. Zoning: height and use bands (towers near the spine/waterfront, low-rise behind, parks).
4. Buildings per plot: footprint (setback from plot edge), podium + tower, roof, facade modules.
5. Street furniture and life: lamps, signs, trees, cars, people.

## Building generator inputs (Geometry Nodes or PCG)
Footprint, floor count, floor-to-floor height (residential ≈3.0–3.3 m, office ≈3.6–4.2 m),
bay width (e.g. 1.5–3 m modules), facade module set (window, spandrel, balcony, solid), corner
treatment, roof/crown type, material palette, random seed.

## Style recipes
| Style | Rules |
|---|---|
| Modern Gulf skyline | Tall glass towers clustered on a corridor, podiums with setbacks, mullion grids, shading fins, crown lights, wide roads, desert haze |
| European/Gothic old town | Irregular narrow streets, 4–7 storeys, steep roofs, dormers, chimneys, spires, buttresses, arcades, wet stone |
| Suburban villa district | Low walls, courtyards, flat roofs, palms, consistent setbacks |
| Industrial | Large footprints, sheds, tanks, pipes, fences, cranes |

## Blender
GN: grid → split → instance building node groups with attributes; Blender 5.2 lists/bundles help
pass per-building parameters. `scripts/city_blocks.py` makes a quick blockout city to iterate on.

## Unreal
PCG graphs for rule-based placement (production-ready 5.7); combine with hand-placed landmarks.
