# Western Ghats Bird Sound Monitor

AI-powered biodiversity sound monitor for the Western Ghats (WIE CODE 2K26, team Stack tribe).
Identifies bird species from forest audio, alerts on threatened species, shows monthly detection
trends and migratory arrival/departure timing. No hardware: audio comes from uploaded clips.

## Folders
| Folder | Owner | What is inside |
| --- | --- | --- |
| `ml/` | Member A | Audio preprocessing, BirdNET/CNN inference, species filter |
| `backend/` | Member B | Flask API, database, alerts, trends, migration logic |
| `frontend/` | Member C | React dashboard |
| `data/` | Member A | Species list, sample clips (raw downloads are not tracked) |
| `docs/` | All | API contract, species list notes |

## Git rules
- Never push to `main`. Merge finished work into `dev` through pull requests.
- Branch names: `feature/<area>-<task>`, for example `feature/ml-preprocess`.
- Commit small and often, for example `ml: add noise reduction`.

## Run (fill in as each part is built)
- ML: `cd ml && pip install -r requirements.txt`
- Backend: `cd backend && pip install -r requirements.txt && python app.py`
- Frontend: `cd frontend && npm install && npm run dev`
