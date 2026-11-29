# ARES Architecture

## Planes

### Command and control plane
ARES Core owns run lifecycle, configuration, plugin contracts, and scenario orchestration. FastAPI currently exposes the prototype API. A future event gateway will provide ordered asynchronous events.

### Simulation plane
The World Model contains fictional regions, terrain classes, ownership, prosperity and stability. Factions hold abstract resources, morale, influence, and policy settings. The Rules Engine is the sole authority for state transitions.

### Intelligence plane
LEGION schedules independent faction policies. ORACLE evaluates trends and forecasts with uncertainty. NEMESIS supplies competing baseline policies. NVIDIA and other model providers are optional proposal generators, never authorities over state.

### Observability plane
ARGUS tracks service and simulation telemetry. CHRONICLE stores append-only event history. Replay reconstructs a run from the seed, configuration, and ordered events.

### Presentation plane
ARES Command provides a map-first theatre view, region inspection, asset registry, faction status, chronicle, and telemetry.

## Decision lifecycle
1. Initialize a run from a seed and scenario configuration.
2. Build canonical world state.
3. Ask each faction policy for a structured proposal.
4. Validate proposal schema, constraints, and resource availability.
5. Apply accepted proposals through deterministic simulation rules.
6. Append domain events and calculate metrics.
7. Publish a snapshot and event delta to the interface.

## Core invariants
- AI output never directly mutates canonical state.
- Fixed seed + fixed config + fixed action sequence yields reproducible state.
- A provider outage cannot stop deterministic baseline simulation.
- Events record meaningful transitions and can be replayed.
- Simulation code remains isolated from UI presentation.

## API roadmap
- POST /api/v1/runs
- GET /api/v1/runs/{run_id}
- POST /api/v1/runs/{run_id}/ticks
- GET /api/v1/runs/{run_id}/events
- GET /api/v1/runs/{run_id}/metrics
- GET /api/v1/providers

The current prototype uses a small /api surface and in-memory run storage. PostgreSQL persistence, versioned contracts, and WebSockets are planned.
