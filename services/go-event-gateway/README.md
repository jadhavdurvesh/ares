# ARES Go Event Gateway

A standard-library Go service for bounded concurrent event fan-out to ARES observers. It is auxiliary transport; Python remains authoritative for OLYMPUS transitions and CHRONICLE persistence.

## Run
```bash
go test -race ./...
go run .
```
Default port: 8081; override with `PORT`.

## API
- `GET /health` — service status and subscriber count.
- `GET /metrics` — in-memory subscriber, replay and drop counters.
- `POST /publish` — publish one JSON event; returns HTTP 202 and monotonic sequence.
- `GET /events?after=0&limit=100` — bounded event replay.
- `GET /stream` — Server-Sent Events; use `Last-Event-ID: 42` to replay events newer than sequence 42 before live delivery.

Example:
```bash
curl -X POST http://localhost:8081/publish -H 'Content-Type: application/json' -d '{"run_id":"demo","turn":1,"category":"diplomacy","title":"Treaty signed","detail":"A fictional treaty entered into force.","severity":"info"}'
curl -N http://localhost:8081/stream
```

## Delivery limits
- In-memory bounded history (512 events); restart clears it.
- Bounded subscriber queues (64 events).
- Slow consumers never block publishers; oldest queued messages are dropped and counted.
- Monotonic IDs support replay within the retained history.
- No durable delivery, authentication, TLS termination or multi-instance coordination yet. Place behind an authenticated gateway before public deployment.
