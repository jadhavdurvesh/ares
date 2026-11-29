# ARES Polyglot Monorepo Strategy

| Language | Module | Responsibility |
|---|---|---|
| TypeScript | frontend | Interactive ATLAS interface |
| Python | backend | Canonical OLYMPUS transitions and CHRONICLE persistence |
| Rust | crates/ares-sim | Deterministic read-only nation and relationship analysis |
| Go | services/go-event-gateway | Bounded concurrent event fan-out, replay and SSE |
| Java 21 | services/java-agent-coordinator | LEGION policy candidate generation, conflict resolution and explainable ranking |
| C++20 | native/terrain-renderer | Native relationship graph analytics |
| Julia | research/julia | Offline experiment statistics |

## Integration rules
- HTTP/JSON first; introduce gRPC/Protobuf only where justified.
- Version cross-language message schemas.
- Keep one canonical state-transition implementation at a time.
- Add golden tests before migrating behavior between languages.
- Keep Go, Java and C++ independently testable.
- Julia remains offline research tooling.
- No language without ownership, tests, build instructions and measurable value.
- Go is auxiliary in-memory transport; CHRONICLE remains durable history.
- LEGION proposes fictional civic and diplomatic policies; it does not execute external actions.
- GitHub Linguist measures source bytes; never add filler to force percentages.