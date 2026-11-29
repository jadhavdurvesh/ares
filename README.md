# ARES

**Autonomous Strategic Simulation**

ARES is an open-source, fictional strategic simulation and multi-agent research platform. It combines a deterministic world engine, competing autonomous faction policies, event history, analytics, and a dark theatre-oriented command interface.

> ARES is a fictional sandbox for simulation science, game theory, multi-agent systems, and explainable AI research. It is not designed for real-world targeting, weapons control, or operational military planning.

## Current release: v0.2.0 foundation

- Tactical-style command interface with a central abstract theatre map
- Region selection, faction registry, simulated asset panel, chronicle and telemetry
- Deterministic seeded world generation
- Three autonomous rule-based faction policies
- Abstract economy, prosperity, stability, morale, influence and research indicators
- FastAPI backend and React/TypeScript frontend
- Polyglot monorepo boundaries for Rust, C++20, Go, Java 21, Python, TypeScript and Julia

Some polyglot components are scaffolds and are not yet connected to the runtime. The Python implementation is the current executable reference engine.

## Quick start

### Backend (Python 3.11+)
\`\`\`bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
uvicorn ares_api.main:app --reload
\`\`\`

### Frontend (Node 20+)
\`\`\`bash
cd frontend
npm install
npm run dev
\`\`\`

Open http://localhost:5173. API docs: http://localhost:8000/docs.

## Monorepo structure

\`\`\`text
ares/
├── frontend/                    # React + TypeScript command console
├── backend/                     # Python reference engine + FastAPI
├── crates/ares-sim/              # Rust deterministic-kernel boundary
├── native/terrain-renderer/      # C++20 geometry/rendering boundary
├── services/go-event-gateway/    # Go event transport scaffold
├── services/java-agent-coordinator/ # Java LEGION coordinator scaffold
├── research/julia/               # Julia numerical research module
├── docs/                         # Architecture, roadmap, language strategy
└── .github/workflows/            # CI
\`\`\`

## Design invariants

1. The simulation engine owns canonical world state.
2. AI providers propose bounded, schema-validated decisions; they do not mutate state.
3. State changes pass through deterministic rules and are recorded as events.
4. Identical seed, configuration, and action sequence must reproduce the same result.
5. Model providers are optional; deterministic baseline policies always work offline.
6. Every module must justify its language and maintain a tested boundary.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), and [docs/POLYGLOT_MONOREPO.md](docs/POLYGLOT_MONOREPO.md).

## License

Apache-2.0. See [LICENSE](LICENSE).
