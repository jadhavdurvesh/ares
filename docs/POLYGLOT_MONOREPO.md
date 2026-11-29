# Polyglot Monorepo Strategy

ARES uses multiple languages because each has a defined engineering boundary, not to decorate GitHub's language chart.

| Language | Module | Real responsibility |
|---|---|---|
| TypeScript | frontend | Interactive ATLAS cartography and command interface |
| Python | backend | Canonical OLYMPUS world transitions, API and persistence |
| Rust | crates/ares-sim | Validated deterministic indicator and network metrics |
| Go | services/go-event-gateway | Concurrent event fan-out using server-sent events |
| Java 21 | services/java-agent-coordinator | Deterministic, side-effect-free LEGION proposal ranking |
| C++20 | native/terrain-renderer | Native relationship graph analytics boundary |
| Julia | research/julia | Offline experiment statistics and correlation |

## Integration rules
- HTTP/JSON first; introduce gRPC/Protobuf only where justified.
- Version cross-language message schemas.
- Keep one canonical state-transition implementation at a time.
- Add golden tests before migrating behavior from Python to Rust.
- Keep Go, Java and C++ independently deployable/testable.
- Julia remains offline research tooling.
- Do not add a language without ownership, tests, build instructions and measurable value.

## Why GitHub language shares can remain uneven
GitHub Linguist measures source-code bytes, not language count, project ambition or feature importance. A small but useful Rust kernel may still occupy less than 10% of a repository dominated by the UI and reference backend. We should not add filler code just to force a chart. Language share should follow real module size.
