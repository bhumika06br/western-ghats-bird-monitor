"""Shared Flask extensions.

The database object lives in its own file so that app.py and models.py
can both import it without importing each other (avoids circular imports).
"""
from flask_sqlalchemy import SQLAlchemy

# One SQLAlchemy object for the whole backend.
db = SQLAlchemy()
