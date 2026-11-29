# ARES Rust analytical kernel

## Responsibility
The Rust crate is a deterministic, read-only analytical layer over OLYMPUS snapshots. Python remains the canonical state-transition engine. Rust does not advance turns, generate random events, or mutate persisted world state.

## Implemented capabilities
- Validated bounded indicator types.
- A compact four-factor composite metric.
- Nine-factor national composite score aligned with the Python reference score.
- Domestic pressure calculation aligned with the OLYMPUS reference formula.
- Weighted bilateral relationship graph metrics.
- Network exposure and diplomatic isolation.
- Per-nation systemic risk assessment and world-level aggregate indicators.
- Input validation for duplicate nations, duplicate/unknown relationships, self-links and invalid numeric values.

## Run
```bash
cargo test --manifest-path crates/ares-sim/Cargo.toml
cargo test --manifest-path crates/ares-sim/Cargo.toml --release
```

## Metric definitions
The nine-factor composite is the arithmetic mean of governance stability, public support, economic health, infrastructure resilience, food security, energy security, social cohesion, diplomatic trust and humanitarian capacity.

Domestic pressure follows the reference OLYMPUS heuristic:
`0.45 × (100 − public support) + 0.25 × (100 − food security) + 0.30 × (100 − economic health)`.

Relationship strength is:
`0.45 × trust + 0.35 × (100 − tension) + 0.20 × trade dependency`.

Network exposure is mean relationship strength over the maximum possible number of bilateral links. Systemic risk is a transparent heuristic combining inverse composite score, domestic pressure, diplomatic isolation and inverse network exposure. It is a simulation indicator, not a real-world forecast or validated prediction.

## Boundary
The API accepts owned Rust snapshot structs. A later integration milestone may add a versioned JSON/FFI boundary and Python/Rust golden parity tests. Until then, Python remains authoritative for all simulation transitions.
