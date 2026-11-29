# ARES
**Autonomous Strategic Simulation**

ARES is an open-source fictional strategic simulation and multi-agent research platform. It combines deterministic world simulation, national systems, geopolitical relationships, diplomacy, humanitarian outcomes and explainable policy experiments.

ARES is an abstract research sandbox, not a real-world targeting, weapons-control or operational military planning system.

## Modules
- **THEATRE:** regional simulation foundation
- **OLYMPUS:** fictional nations, geopolitics, diplomacy, economic dependencies and humanitarian systems
- **LEGION:** independent explainable national policy agents
- **CHRONICLE:** persistent worlds, event ledger, historical snapshots, replay and export

## Quick start
Backend (Python 3.11+):
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
uvicorn ares_api.main:app --reload
```
Frontend (Node 20+):
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. API docs: http://localhost:8000/docs.

## Persistence
Default local DB: `backend/ares_chronicle.db` when started from the backend directory.
For PostgreSQL set `ARES_DATABASE_URL=postgresql+psycopg://user:password@localhost:5432/ares` and install `pip install -e ".[postgres]"`.

## CHRONICLE API
- `GET /api/chronicle/runs`
- `GET /api/chronicle/{run_id}/snapshots`
- `GET /api/chronicle/{run_id}/events`
- `GET /api/chronicle/{run_id}/replay/{turn}`
- `GET /api/chronicle/{run_id}/export`
- `WS /api/chronicle/{run_id}/stream`

See `docs/CHRONICLE.md` and `docs/ROADMAP.md`.
