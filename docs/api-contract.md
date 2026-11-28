# API contract

All responses are JSON. Frontend, backend and ML all build to this.

| Method and path | Purpose | Returns |
| --- | --- | --- |
| `POST /api/analyze` | Upload audio file + location name | List of detections: `species`, `scientific_name`, `confidence`, `start_sec`, `status`, `migrant_type` |
| `GET /api/summary` | Top card numbers | `species_detected`, `threatened_count`, `migratory_count`, `unknown_count` |
| `GET /api/alerts` | Recent detections of threatened species | List: `species`, `iucn_status`, `confidence`, `location`, `detected_at` |
| `GET /api/trends/<species>` | Monthly counts for one species | `species`, `months` (12 labels), `counts` (12 numbers), `trend` (`declining`, `stable`, `increasing`) |
| `GET /api/migration` | Months each migratory species is heard | List: `species`, `months_present` (12 booleans) |
| `GET /api/species` | Priority species list | List: `species`, `scientific_name`, `iucn_status`, `migrant_type` |

ML function used by the backend (`ml/classify.py`):

```python
def identify(audio_path: str) -> list[dict]:
    # [{species, scientific_name, confidence, start_sec}, ...]
    # low-confidence sounds -> species = "Unknown"
```
