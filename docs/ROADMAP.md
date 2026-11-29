# ARES Roadmap

## v0.2 — Foundation and theatre command
- [x] Deterministic seeded world generator
- [x] Abstract factions, regions, resources and indicators
- [x] Turn-based simulation engine
- [x] Rule-based faction policies
- [x] FastAPI endpoints
- [x] Map-first command interface
- [x] Region selection, chronicle and telemetry panels
- [x] Polyglot monorepo scaffolds

## v0.3 — LEGION agent framework
- [ ] Agent interface: observe -> propose -> evaluate
- [ ] Independent faction decision loops
- [ ] Typed and validated policy proposals
- [ ] Agent memory and explainability records
- [ ] Opposing policy baselines and tournament runner
- [ ] Agent isolation and timeout handling

## v0.4 — CHRONICLE and persistence
- [ ] Append-only event log
- [ ] Deterministic replay
- [ ] PostgreSQL run persistence
- [ ] Scenario manifests and exports
- [ ] WebSocket event stream

## v0.5 — ORACLE research layer
- [ ] Forecast interfaces and confidence intervals
- [ ] Monte Carlo experiment runner
- [ ] Multi-policy comparison
- [ ] Scenario batch evaluation
- [ ] Reproducibility reports

## v0.6 — Rich theatre visualization
- [ ] Interactive region overlays and filters
- [ ] Timeline scrubbing
- [ ] Asset and sensor simulation views
- [ ] Three.js terrain renderer
- [ ] Exportable telemetry and reports

## v1.0 — Open research platform
- [ ] Stable public API and Python SDK
- [ ] Plugin/provider contracts
- [ ] Documentation and reproducible benchmarks
- [ ] CI quality gates for every language
- [ ] Release and contribution process

## Quality gates
- Same seed and action sequence reproduce the same result.
- Invalid proposals cannot mutate state.
- Agent failures cannot corrupt runs.
- Provider outages do not disable deterministic simulation.
- CI covers tests, type checking, and production builds.
