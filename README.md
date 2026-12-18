# Environments and Worldbuilding

**Terrain, scattering, modular kits, procedural cities (modern skylines and gothic old towns), open-world streaming and believable set dressing.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(3D environments). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS. Unreal feature status dated December 2026.

## What's inside

```
environments-worldbuilding/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/foliage-scattering.md` | Foliage and scattering |
| `references/modular-kits.md` | Modular kits |
| `references/open-worlds.md` | Open worlds |
| `references/procedural-cities.md` | Procedural cities and buildings |
| `references/sources.md` | Sources |
| `references/terrain.md` | Terrain |

| Script | What it does |
|---|---|
| `scripts/city_blocks.py` | Seeded blockout city: a grid of blocks split into plots, each with a building whose height |
| `scripts/grid_snap.py` | Snap modular-kit objects to a grid (location and 90-degree yaw) and report off-grid pieces. |
| `scripts/heightmap_terrain.py` | Terrain at real size from a heightmap image (16-bit PNG/EXR preferred) or procedural noise. |
| `scripts/scatter_poisson.py` | Poisson-disk scatter: evenly-natural points with a minimum spacing, dropped onto a terrain by |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/environments-worldbuilding ~/.claude/skills/environments-worldbuilding
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/environments-worldbuilding .claude/skills/environments-worldbuilding
```

**Claude.ai / Claude desktop app**: download [`dist/environments-worldbuilding.skill`](dist/environments-worldbuilding.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Block out a modern skyline city I can iterate on.

> Scatter rocks naturally over this terrain.

> Make terrain from this heightmap at real size.

> How do I stream a big open world in Unreal?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
