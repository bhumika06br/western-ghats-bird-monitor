"""Add conservation status and migrant type from data/species_list.csv."""


def enrich(detections: list[dict]) -> list[dict]:
    """Add iucn_status, migrant_type and is_threatened to each detection."""
    raise NotImplementedError
