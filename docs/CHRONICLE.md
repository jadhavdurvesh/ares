# CHRONICLE — Persistence and historical intelligence

## Data model
- `chronicle_runs`: latest serialized world state and run metadata
- `chronicle_snapshots`: one restorable serialized state per simulation turn
- `chronicle_events`: ordered event records
- `chronicle_councils`: persisted LEGION agent memory, proposals and decisions

SQLite is the local default. Set `ARES_DATABASE_URL` for PostgreSQL and install the `postgres` extra for psycopg 3.

## Replay
A snapshot is captured at creation (turn 0) and after every simulation turn. Same-turn actions refresh that turn's snapshot. Replay restores a saved state; it does not re-execute old simulation code.

## Live stream
WebSocket clients receive a complete world snapshot when the turn changes. The initial implementation polls the shared database every second, allowing multiple API workers to observe changes but with polling overhead.

## Operational caveats
- SQLAlchemy creates initial tables automatically; use Alembic before production schema evolution.
- SQLite is for local/single-process development; PostgreSQL is recommended for cloud and concurrent deployments.
- WebSocket messages are full snapshots, not deltas.
- THEATRE and legacy strategy endpoints remain in-memory in this release; OLYMPUS and LEGION are persisted.
- Authentication and tenant isolation are not included. Do not expose this development API publicly with private data.
