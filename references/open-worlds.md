# Open worlds

- **World Partition:** grid-based streaming cells; Data Layers for variations (day/night, events);
  One File Per Actor for collaboration.
- **HLOD:** merged/simplified proxies for distant cells — essential for skylines seen from far.
- **Fast Geometry Streaming** (plugin, improved in 5.8) for large static geometry.
- **Sky and atmosphere:** Sky Atmosphere + Volumetric Clouds + Exponential Height Fog; time of day
  by rotating the directional light; desert haze via fog density/colour.
- **Night:** many lights → MegaLights (5.8+), emissive windows with variation, light functions.
- **Traversal-driven design:** for driving games, road widths and sightlines; for swinging games,
  building heights and spacing that keep anchors in range; test with the real movement early.
