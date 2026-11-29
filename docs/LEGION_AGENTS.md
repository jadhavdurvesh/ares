# LEGION v0.5 — Agent Council

LEGION is the explainable multi-agent policy layer for fictional ARES worlds.

## Agent contract
Each nation receives an independent agent with:
- a stable personality archetype;
- a seeded priority profile;
- risk-tolerance parameter;
- bounded 12-entry decision memory;
- a proposal record with confidence, evidence and rationale.

## Decision pipeline
1. Observe the national indicators.
2. Score a fixed set of broad civic policy options against agent priorities.
3. Produce a proposal and human-readable explanation.
4. Validate that the policy and confidence are inside the supported contract.
5. Execute only through a separate explicit API operation.

## API
- POST /api/geopolitics/{run_id}/legion/evaluate
- POST /api/geopolitics/{run_id}/legion/execute
- GET /api/geopolitics/{run_id}/legion

Execution applies policies but does not advance the simulation turn. This is intentional separation between recommendation and action.

## Current limitations
This version is deterministic and provider-neutral. It is not yet connected to NVIDIA NIM, hosted LLMs or local models. Personality, priorities and memory are transparent simulation state, not claims of sentience. World/council state remains process-memory only and resets on API restart.
