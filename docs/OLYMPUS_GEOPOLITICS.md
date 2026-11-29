# OLYMPUS — Geopolitical World Model v0.4

ARES models a fictional, abstract geopolitical system for strategic studies and multi-agent research. It does not use real-world geography, force deployment, targeting, weapon systems, or operational advice.

## Entities
- Nations: government stability, public support, economic health, infrastructure resilience, food and energy security, social cohesion, diplomatic trust, humanitarian capacity, domestic pressure and displacement index.
- Bilateral relationships: trust, trade dependency, tension and optional alliance membership.
- Alliances: members and cohesion.
- Treaties: trade, humanitarian, climate, non-aggression and reconstruction frameworks with compliance.
- Economic restrictions: issuer, target and abstract intensity; costs flow through modeled trade dependency and affect both sides.
- Political crises: public-confidence stress events.
- Peace processes: parties, mediator, progress and outcome.
- Events: bounded world chronicle.

## Dynamics
Deterministic turns apply global market and climate shocks, relationship drift, treaty compliance, reciprocal trade effects, domestic policy, humanitarian stress and peace-process progress. All values are heuristic 0–100 scenario indicators, not empirical forecasts.

## API
POST /api/geopolitics; GET /api/geopolitics/{run_id}; POST /api/geopolitics/{run_id}/advance; POST /api/geopolitics/{run_id}/alliances; POST /api/geopolitics/{run_id}/treaties; POST /api/geopolitics/{run_id}/sanctions; POST /api/geopolitics/{run_id}/peace-processes; PUT /api/geopolitics/{run_id}/policy; POST /api/geopolitics/{run_id}/recommend/{nation_id}.

World state is currently in memory and resets on API restart. Persistence and WebSockets remain future work.
