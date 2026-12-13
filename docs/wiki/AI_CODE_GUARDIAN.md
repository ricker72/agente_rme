# AI Code Guardian

This policy is mandatory before any AI or human-assisted coding in Agente RME AI or RME Workspace.

## Pre-edit proof

1. Read this wiki index and the pages relevant to the requested subsystem.
2. Inspect the current Canary/RME source or official OpenTibia material definition that owns the behavior.
3. Trace the active runtime entry point and consumer in the project being changed.
4. Name the evidence files before editing. If evidence is missing, do not implement a guess.

## Prohibited work

- Invented item IDs, flags, sprite properties, border orientation, brush behavior, OTBM nodes, or material families.
- Name-based classification when exact OTB, appearance, catalog, or material data exists.
- Placeholder success, silent fallbacks, mock engines in production paths, duplicate render/brush/map cores, and speculative compatibility layers.
- Literal tile-for-tile reproduction, reuse of absolute source coordinates, or generation of a substantially identical map. Learning and recombining design ideas, normalized topology motifs, construction order, proportions, flow, material mixtures, transitions, and decoration grammar is explicitly allowed.
- UI code that bypasses certified shared services or writes direct tile stacks.

## Required path

Semantic intent must flow through Planner, contextual material resolution, certified brush engines, atomic transactions, OTBM validation, visual QA, and human approval when applicable. Model output never has authority to write a concrete game ID directly.

## Procedural reference-first contract

Every generation first studies a supplied reference map, or requests its path.
The Planner extracts official names and IDs, resolves satellites/templates, and
may inspect `map-*.dat`, `staticmapdata-*.dat`, and `staticdata-*.dat` as evidence.
It then creates a unique semantic layout across floors 0–15 before materialization.
The certified Core rejects gameplay content crossing water, borders, or mountain
interiors. Local and configured models receive identical workflow and authority limits.

## Completion proof

Run the real entry point and subsystem-specific checks. Do not claim parity or compatibility from syntax checks alone. Update this wiki and the Planner knowledge database only with verified facts and explicit provenance.
