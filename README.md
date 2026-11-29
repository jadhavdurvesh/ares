# ARES
**Autonomous Strategic Simulation**

ARES is an open-source fictional strategic simulation and multi-agent research platform. It combines deterministic world simulation, national systems, geopolitical relationships, economic dependencies, diplomacy, humanitarian outcomes and explainable policy experiments.

ARES is an abstract research sandbox, not a real-world targeting, weapons-control or operational military planning system.

## Current modules
- v0.2: seeded regional simulation and map-first command interface
- v0.3: national systems, policy simulation, escalation and humanitarian indicators
- v0.4 OLYMPUS: nations, alliances, treaties, trade dependencies, sanctions, political crises, food and energy security, displacement, peace processes and policy recommendations

## Quick start
Backend (Python 3.11+):
\`\`\`bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
uvicorn ares_api.main:app --reload
\`\`\`
Frontend (Node 20+):
\`\`\`bash
cd frontend
npm install
npm run dev
\`\`\`
Open http://localhost:5173. API docs: http://localhost:8000/docs.

See docs/ for architecture, strategic model and roadmap.
