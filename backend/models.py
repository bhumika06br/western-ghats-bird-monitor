"""Database models for the Western Ghats Biodiversity Sound Monitor.

Two tables:
  Species   - the priority species list (loaded from data/species_list.csv)
  Detection - one row per bird call identified in an uploaded recording
"""
import csv
import os
from datetime import datetime, timezone

from extensions import db


def _now_utc():
    """Default value for Detection.detected_at (current time, UTC)."""
    return datetime.now(timezone.utc)


class Species(db.Model):
    __tablename__ = "species"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)               # common name
    scientific_name = db.Column(db.String(160), nullable=False, unique=True)
    iucn_status = db.Column(db.String(40))      # copied from the CSV, never invented
    migrant_type = db.Column(db.String(40))     # copied from the CSV, never invented

    detections = db.relationship("Detection", back_populates="species")

    def __repr__(self):
        return f"<Species {self.name}>"


class Detection(db.Model):
    __tablename__ = "detection"

    id = db.Column(db.Integer, primary_key=True)
    # Nullable on purpose: an 'Unknown' detection has no species in our list.
    species_id = db.Column(db.Integer, db.ForeignKey("species.id"), nullable=True)
    confidence = db.Column(db.Float, nullable=False)
    location = db.Column(db.String(120))
    detected_at = db.Column(db.DateTime, default=_now_utc, nullable=False)
    start_sec = db.Column(db.Float)             # where in the audio the call starts
    source_file = db.Column(db.String(255))
    # True for simulated demo data. Must be shown as "sample data" in the UI.
    is_sample = db.Column(db.Boolean, default=False, nullable=False)

    species = db.relationship("Species", back_populates="detections")

    def __repr__(self):
        return f"<Detection {self.id} species_id={self.species_id}>"


def load_species_from_csv(csv_path):
    """Load data/species_list.csv into the Species table.

    - Safe to run on every startup: species already in the table
      (matched by scientific_name) are skipped, so nothing is duplicated.
    - Values are copied exactly as written in the CSV (IUCN statuses are
      verified by the team there, so we never change or guess them).
    - Returns the number of NEW species added.
    """
    if not os.path.exists(csv_path):
        print(f"[species] WARNING: {csv_path} not found, no species loaded.")
        return 0

    added = 0
    # utf-8-sig also handles CSV files saved from Excel (which add a hidden BOM).
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            name = (row.get("species") or "").strip()
            sci = (row.get("scientific_name") or "").strip()
            if not name or not sci:
                continue  # skip blank or incomplete rows

            if Species.query.filter_by(scientific_name=sci).first():
                continue  # already loaded

            db.session.add(Species(
                name=name,
                scientific_name=sci,
                iucn_status=(row.get("iucn_status") or "").strip(),
                migrant_type=(row.get("migrant_type") or "").strip(),
            ))
            added += 1

    db.session.commit()
    print(f"[species] loaded {added} new species from {csv_path}")
    return added
