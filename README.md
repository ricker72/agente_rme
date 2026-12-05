<div align="center">

![RME Agente AI](assets/images/rme_agent_ai_banner.png)

# 🧠 RME Agente AI Alpha

**AI-assisted planning, generation and editing platform for OpenTibia maps**

[![Status](https://img.shields.io/badge/status-alpha-FF6B6B?style=for-the-badge)](#-project-status)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](#-languages--technologies)
[![Tibia](https://img.shields.io/badge/tibia-13.20_→_15.33-FFD700?style=for-the-badge)](#-whats-new)
[![MCP](https://img.shields.io/badge/MCP-ready-9C27B0?style=for-the-badge)](#-mcp--cli-certified-core)
[![Secret guard](https://img.shields.io/badge/secret_guard-PASS-00C853?style=for-the-badge)](#-contributions)
[![OTBM](https://img.shields.io/badge/format-OTBM-C96F26?style=for-the-badge)](#-compatibility)

[Developer](https://github.com/ricker72) · [Portfolio & news](https://ricker72.github.io/) · [Desktop app](https://github.com/ricker72/RME-Alpha-AI/releases)

</div>

## What is RME Agente AI

RME Agente AI is a project aimed at creating the AI-assisted successor to Remere's Map Editor workflows. Its goal is **not** to produce approximate drawings or invent IDs: it builds original OpenTibia maps using official materials, real brush rules, transactional editing and OTBM validation.

The project consists of two parts that work together:

- **Agente RME** (this repository): planning, knowledge, materials, brushes, OTBM, render, decoder and quality-control core.
- **RME Workspace / RME Alpha AI** ([releases](https://github.com/ricker72/RME-Alpha-AI/releases)): desktop application that acts as the visual editor and agent interface, with viewport, palettes, history, metadata and reviewable AI proposals.

The project is in **Alpha**. Compatibility, rendering and editing tools continue to evolve and are verified against Canary's Map Editor and its sources.

## ✨ What's new

<details open>
<summary><b>🖥️ Hybrid client support (any <code>appearances-*.dat</code>)</b></summary>

- Accepts the **full client folder** (`client.exe` + `cache/` or `assets/`); the payload is resolved inside `assets/`, `cache/` or subfolders.
- Palettes and brushes are **filtered by the real client**: a brush is shown only if at least one of its IDs exists in the active `appearances-*.dat`; empty tilesets are hidden.
- 🚫 **Zero invented IDs**: without a configured pack, best-effort mode is used.
- Single resolution module in the core: `core/editor/appearances_location.py` (previously paths hard-coded the 15.24 `.dat` name).

</details>

<details open>
<summary><b>🌐 10 dudantas versions supported (13.20 → 15.25)</b></summary>

| Tag | Tag | Tag |
|:---:|:---:|:---:|
| `15.25.0a00a0` | `15.13.02dfc3` | `15.11.c9d1cf` |
| `15.00.249ccc` | `14.12.95abf3` | `14.05.70ce66` |
| `13.40.93b0a1` | `13.32.14520` | `13.21.13839` |
| `13.20.13560` | — | — |

> Source: [dudantas/tibia-client releases](https://github.com/dudantas/tibia-client/releases).  
> Only tag→fallback mapping (base 15.24 + hybrid filter): **no invented hashes or items**; the authoritative version remains the fingerprint of the pack's own `.dat`.

</details>

<details>
<summary><b>🤖 100% hybrid Planner & AIs + AI-built houses</b></summary>

- The planner, AI Studio and semantic materializer resolve against the **hybrid view** of the active pack (`BrushDatabase.version_brush_definitions()`); the planner bridge versions its cache by pack fingerprint (`rebind_pack`) and the agent service exposes `rebind_materials()`.
- New `houses` layer in `apply_semantic_plan`: the AI sends `layers: ["houses"]` + `house: {name, rent?}` and **the core generates the ID** (AI-supplied IDs are rejected: `DIRECT-HOUSE-ID`), with overlap validation, single floor, walkable entrance, audit and full rollback. In the core: `GameplayP1System.create_house()` with the same gates.
- 🐉 **Area respawns**: the core chooses monsters from the official catalogue (`suggest_monster_spawns`) with accessibility validation before applying.

</details>

<details>
<summary><b>🔓 Hybrid decoder + MCP/CLI in the core</b></summary>

- `core/opentibia/assets/client_pack_decoder.py`: inventory and decoding of **any** client pack (fail-closed `BLOCKED` if zero or multiple `.dat`); `AppearanceLoader` accepts modern names without hash.
- `core/mcp/`: contracts for the 14 semantic tools + multi-client guard (`RME-AI-PROPOSAL-OWNED`). STDIO/IPC transport remains in the desktop, which owns the live documents.
- `core/cli/batch_spec.py`: spec validation and safe `.bat` generation with the same limits as the desktop.
- Geometric selection in the core (`select_rect`, `extend_rect`, `subtract_rect`, `select_polygon`) with exact parity to the workspace selector.

</details>

<details>
<summary><b>🏷️ Versioning and automatic updater</b></summary>

```
v1.0.0-alpha.2 → v1.0.1-alpha → v1.0.2-alpha → …
```

- `scripts/bump_version.py <tag> --rev <N> --summary "…"` syncs `CURRENT_RELEASE` and seals the notes; `build_release.py --deploy-user` builds and refreshes users in the same run.
- The updater compares against the published tag, downloads the `.zip` + `.sha256` from the Release and updates only via `RMEUpdater.exe`.

</details>

## Main goal

Allow a person to describe a city, hunt, island, cave or playable region and have the system:

1. Interpret the intent without converting text directly into IDs.
2. Design new, playable geometry through the semantic Planner.
3. Select official materials, grounds, borders, walls and doodads from the active pack.
4. Materialize the design with brushes compatible with RME grammar.
5. Show the construction in an editable viewport with real sprites.
6. Detect visual defects, repetitions and gameplay issues.
7. Apply repairs via transactions with undo and rollback.
8. Export a compact, validated OTBM that opens in Canary/RME.

## Current architecture

```text
Prompt or human editing
        |
        v
Mapper Planner + semantic Scene Graph (hybrid pack view)
        |
        v
Contextual Material Resolver + bridge with pack fingerprint
        |
        v
Ground / Border / Wall / Doodad / House Brush Engines
        |
        v
Editable Map + atomic transactions (+ GameplayP1: houses, spawns, zones)
        |
        v
OTBM lossless + roundtrip validator
        |
        v
Sprite-backed render + Visual QA + Gameplay QA
        |
        v
Human review and export
```

Certified core access points: `WorkspaceAgentService` (`rebind_materials`), `WorkspacePlannerBridge` (`rebind_pack`), `client_pack_decoder`, MCP contracts and CLI kernel. The UI never mutates tiles directly.

### Certified core

- OTBM reading, copy-on-write mutation and serialization
- Preservation of unknown OTBM payloads during editing
- Material catalogue compiled from official definitions
- Contextual resolution of GroundBrush, WallBrush and DoodadBrush against the active hybrid pack
- Certified house creation (`create_house`: name, single floor, no overlap, ground entrance, core-generated ID)
- Hybrid decoder for full client packs with flag evidence
- AutoBorder based on full eight-neighbour mask
- ItemType flags and stacks validated before export
- UI-independent rendering via `rme_rendering`
- Visual QA for missing sprites, black tiles, stacks and draw order

### Planner and controlled learning

- Hierarchical planner for regions, routes, structures and gameplay
- Scene Graph and per-layer semantic masks
- Abstract analysis of reference maps without copying coordinates
- SQLite knowledge base with verifiable provenance
- Ecological Distribution Planner for natural family distribution
- Density Budget to limit saturation and keep walkable zones
- Repetition Critic to detect dominance, repeated patterns and poor separation
- Similarity Guard to protect originality of generated geometry
- Proposal → inspection → repair → human approval cycle

### RME Workspace

- Document and editable-map lifecycle
- Viewport with official sprites, floors, zoom and navigation
- Terrain, doodad, item, house, creature and RAW palettes (filtered by hybrid pack)
- Selection, copy/paste, fill, replace, transactional undo/redo
- Editing of towns, houses, zones, waypoints, spawns, NPCs and properties
- AI Studio panel to generate proposals and review diffs before applying changes
- MCP server (14 semantic tools), safe CLI/batch and action history

## Sources of truth

RME Agente AI does not allow a model to invent materials or IDs. Technical authority is consulted in this order:

1. Canary/RME sources and materials
2. `appearances-*.dat` and `catalog-content.json` of the compatible client (any version)
3. OTB, ItemType flags and OTBM structure
4. Abstract metrics from `world.otbm` and authorized reference maps
5. Planner rules with stored provenance
6. Suggestions from local or cloud models

AI output is semantic intent. Only the Material Resolver and certified Brush Engines may choose concrete items.

## Languages & technologies

| Area | Technologies |
|---|---|
| Core & Planner | Python 3.10+ |
| Desktop application | Python, PySide6 / Qt 6 |
| Persistence | SQLite, SQL, JSON |
| OpenTibia materials | XML, OTB, DAT and JSON catalogues |
| Maps & gameplay | OTBM, XML and Lua |
| Render | Official sprites, Pillow and `rme_rendering` services |
| MCP/CLI contracts | JSON-RPC STDIO, validated JSON specs, generated `.bat` |
| Local web tools | HTML, CSS and JavaScript |
| Automation | PowerShell and shell scripts |
| Reference sources | Canary/RME C++ and audited SharpMapTracker rules in C# |

## 🤖 AI models and responsible use

The local server can orchestrate user-configured providers:

- Ollama (local or cloud)
- OpenRouter
- PaxSenix
- Multi-model consensus mode when hardware and configuration allow

> [!IMPORTANT]
> **AI assists, it does not replace.** Every AI proposal requires human review and approval before touching the map. No model can write an ID directly to the map or bypass validators.
>
> **This project is not and does not include a bot.** It does not automate the game, does not interact with online official clients and does not circumvent technical measures of any service. It is an offline map-editing tool for the OpenTibia ecosystem.
>
> Credentials are not included in the repository. They are obtained via environment variables or a secure OS secret store.

## Compatibility

Development targets OpenTibia flows compatible with:

- OTBM and maps editable in Canary/RME
- Materials and brushes from Canary's Map Editor v4
- Client packs 13.20 → 15.33 via hybrid support (dudantas packs included)
- Official assets provided locally by the user
- OpenTibia servers that consume compatible maps, spawns, NPCs and scripts

Client assets, reference maps, compiled bases and builds are not distributed inside the repository when they exceed GitHub policies or their respective licences.

## Running for development

Clone the repository and prepare a compatible Python environment. Official assets must be selected locally; they are never downloaded or included automatically.

```powershell
# Agente RME interface
python rme_ai_studio_launcher.py

# Available CLI surface
python rme.py --help

# Core diagnostics
python rme.py health
```

Detailed architecture and mandatory rules are in [docs/wiki/README.md](docs/wiki/README.md).

## Project status

**RME Agente AI Alpha** is under active development. It already has a functional base for OTBM reading, hybrid materials, brushes, versioned Planner, pack decoder, render and assisted editing with houses and spawns.

- [x] Hybrid client support (full folder, any version)
- [x] Planner & AIs against active-pack materials
- [x] AI house creation with certified gates
- [x] Area respawns decided by the core
- [x] MCP contracts + CLI kernel in the core
- [ ] Full interactive parity with RME
- [ ] Consistent autonomous generation of professional maps

A feature is not considered finished just because it shows a UI or produces a file. Every block must be tested against official data, open correctly in Canary/RME and pass visual, structural and gameplay validations.

## Development goals

### Short term

- Complete interactive parity of remaining RME menus, shortcuts and tools
- Close contextual orientation of walls, mountains, roofs and doodads
- Strengthen biome generation with coherent families and densities
- Extend hybrid inventories to creatures and outfits per pack

### Medium term

- Generate cities, hunts, caves and small islands with repeatable playable quality
- Complete route, spawn, safe-zone and vertical-connectivity simulation
- Expand the learning cycle with automatic QA and human validation
- Achieve consistent visual comparison between Workspace and Canary/RME

### Vision

Build a modern OpenTibia editor where the user and the AI work on the same map in real time: design, observe, correct, validate and export without leaving the real rules of the RME ecosystem.

## Project principles

- Only functional code backed by OpenTibia sources and the project wiki
- Forbidden to invent IDs, flags, brushes or validation results
- Reference maps teach style and metrics; their geometry is never copied
- Every important mutation must be transactional and reversible
- Every AI proposal requires human approval; no bot or game automation
- Credentials and personal data are never stored in Git
- No normal Git file may reach 95 MiB
- Old builds are replaced when a new valid version is produced

## Development and author

RME Agente AI is created and developed by **Ricker72**.

- GitHub: [github.com/ricker72](https://github.com/ricker72)
- Portfolio: [ricker72.github.io](https://ricker72.github.io/)

Development news, future patches, additional tools and RME Workspace progress will be published on the portfolio.

## Contributions

Before modifying code it is mandatory to read [AGENTS.md](AGENTS.md) and the [technical wiki](docs/wiki/README.md). Every contribution must:

1. Identify the official source that defines the behaviour
2. Work on the active runtime path
3. Avoid invented data and duplicated engines
4. Run real validations of the modified subsystem
5. Pass secret and size controls before publishing

```powershell
python scripts/secret_guard.py --tracked --history
python scripts/github_size_guard.py --tracked --history
```

## Legal notice

- Tibia is a trademark of CipSoft GmbH. RME Agente AI is an independent project for the OpenTibia ecosystem and is not affiliated with or endorsed by CipSoft.
- This software does not distribute official Tibia assets: each user supplies their own local copy of the client.
- AI features are for **offline editing assistance**: they generate proposals that a human reviews and approves. They do not automate the game or interact with online services.

<div align="center">

**Design, observe, correct and export OpenTibia maps with real RME knowledge. 🤖🗺️✨**

</div>
