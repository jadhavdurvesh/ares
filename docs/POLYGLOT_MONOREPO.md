# ARES Polyglot Monorepo Strategy

| Language | Module | Responsibility |
|---|---|---|
| TypeScript | frontend | Interactive ATLAS interface |
| Python | backend | Canonical OLYMPUS transitions and CHRONICLE persistence |
| Rust | crates/ares-sim | Deterministic read-only nation and relationship analysis |
| Go | services/go-event-gateway | Bounded concurrent event fan-out, replay and SSE transport |
| Java 21 | services/java-agent-coordinator | Deterministic LEGION proposal ranking |
| C++20 | native/terrain-renderer | Native relationship graph analytics |
| Julia | research/julia | Offline experiment statistics |

## Integration rules
- HTTP/JSON first; introduce gRPC/Protobuf only where justified.
- Version cross-language message schemas.
- Keep one canonical state-transition implementation at a time.
- Add golden tests before migrating behavior from Python to Rust.
- Keep Go, Java and C++ independently testable.
- Julia remains offline research tooling.
- Do not add a language without ownership, tests, build instructions and measurable value.
- Go is currently an auxiliary in-memory transport, not the durable event store; CHRONICLE remains authoritative.
- GitHub Linguist measures source-code bytes; never add filler to force language percentages.
