# Strategic Model v0.3

ARES models a fictional conflict as a coupled national-systems simulation. It is a strategic research sandbox, not a tactical planner.

## State dimensions

Each fictional power has:
- legitimacy and institutional cohesion
- economic health, industrial capacity and abstract reserves
- logistics resilience (a national-level index, not routes or movement plans)
- diplomatic capacity and international influence
- information quality (uncertainty and institutional reliability)
- technology maturity
- civilian protection and public morale

The scenario has global climate stress, market stress, escalation pressure and humanitarian risk.

## Policy choices

Policies are intentionally broad public-policy choices: balanced, diplomacy, resilience, civil protection, innovation and mobilization. They change abstract national indicators over time. They do not generate force employment, targeting, tactical maneuvers, or real-world operational recommendations.

## Dynamics

All factors are normalized to 0–100. A deterministic pseudo-random stream keyed by scenario seed and turn makes a run reproducible. Each cycle applies global shocks, baseline institutional drift, policy effects, escalation pressure, humanitarian consequences and event generation.

The current model is illustrative and heuristic, not calibrated to historical data. Indicators are not forecasts.

## API

- POST /api/strategy — create a scenario
- GET /api/strategy/{run_id} — read scenario
- POST /api/strategy/{run_id}/advance — advance one cycle
- PUT /api/strategy/{run_id}/policy — change one faction's policy

All scenarios are currently in-memory and reset when the server restarts.
