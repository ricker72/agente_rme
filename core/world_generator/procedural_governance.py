"""Certified procedural contract shared by local and configured AI providers."""

from __future__ import annotations

PROCEDURAL_WORKFLOW = (
    "inspect_reference_map",
    "extract_official_names_ids",
    "resolve_satellites_and_templates",
    "inspect_map_staticmapdata_staticdata",
    "plan_unique_semantic_geometry",
    "plan_floors_0_15_and_vertical_links",
    "validate_water_border_mountain_collisions",
    "materialize_through_certified_core",
)

PROCEDURAL_GOVERNANCE = (
    "Reference evidence precedes generation; ask for a reference path when absent.",
    "Only active appearances.dat, catalog, OTB flags, and certified materials authorize IDs.",
    "Every selected asset must resolve its official satellite/template before placement.",
    "Models provide semantic suggestions only; Planner and Core own material authority.",
    "Generate a new seeded layout; never copy reference coordinates or tile sequences.",
    "Reject objects, houses, spawns, and creatures on water, borders, or mountain interiors.",
)


def governed_objective(objective: str) -> str:
    contract = "PROCEDURAL CONTRACT: " + " ".join(PROCEDURAL_GOVERNANCE)
    return f"{contract}\nWORKFLOW: {' > '.join(PROCEDURAL_WORKFLOW)}\nOBJECTIVE: {objective}"
