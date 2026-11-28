"""Flask backend for the Western Ghats Biodiversity Sound Monitor.

Run from the backend/ folder:
    python app.py
"""
import os

from flask import Flask, jsonify
from flask_cors import CORS

from extensions import db

# Folder that contains this file (backend/)
BASE_DIR = os.path.abspath(os.path.dirname(__file__))


def create_app(test_config=None):
    """Create and configure the Flask app (the 'app factory' pattern).

    Using a function lets our tests create a fresh app with a separate
    test database instead of touching the real one.
    """
    app = Flask(__name__)

    # --- Configuration ---------------------------------------------------
    # SQLite database file stored at backend/biodiversity.db
    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "sqlite:///" + os.path.join(BASE_DIR, "biodiversity.db")
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Tests can override any setting above.
    if test_config:
        app.config.update(test_config)

    # --- CORS ------------------------------------------------------------
    # Allow only our React dev server to call the API from the browser.
    CORS(app, origins=["http://localhost:5173"])

    # --- Database --------------------------------------------------------
    db.init_app(app)
    with app.app_context():
        # Creates tables for every model that has been imported.
        # (Models are added in Step 2.)
        db.create_all()

    # --- Routes ----------------------------------------------------------
    @app.route("/api/health")
    def health():
        """Simple check that the server is running."""
        return jsonify({"status": "ok"})

    return app


# Used by `python app.py` and by `flask run`.
app = create_app()

if __name__ == "__main__":
    # debug=True reloads the server when you edit code (development only).
    app.run(host="127.0.0.1", port=5000, debug=True)
