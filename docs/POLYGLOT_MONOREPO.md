# Polyglot Monorepo Strategy

ARES is one Git repository with multiple independently testable modules. Language variety is intentional, not decorative.

| Language | Module | Responsibility |
|---|---|---|
| Rust | crates/ares-sim | Memory-safe deterministic simulation kernel |
| C++20 | native/terrain-renderer | Optional high-performance geometry and rendering |
| Go | services/go-event-gateway | Concurrent event transport |
| Java 21 | services/java-agent-coordinator | LEGION agent lifecycle and scheduling |
| Python | backend, research | Reference rules engine, AI adapters, experiments |
| TypeScript | frontend | Interactive command interface |
| Julia | research/julia | Numerical analysis and scientific experiments |

## Integration rules
- HTTP/JSON first; introduce gRPC/Protobuf only where justified.
- Version cross-language message schemas.
- Keep one canonical state-transition implementation at a time.
- Add golden tests before migrating behavior from Python to Rust.
- Do not add a language without ownership, tests, build instructions, and measurable value.

## Migration sequence
1. Stabilize the Python reference engine and define invariants.
2. Port a small deterministic subset to Rust.
3. Verify Rust/Python parity over identical seeded scenarios.
4. Move canonical kernel execution only after parity and benchmark gates.
5. Add Go event transport when async throughput is needed.
6. Add Java coordinator when the agent worker model is mature.
7. Use C++ only for measured geometry/rendering bottlenecks.
8. Keep Julia in offline research and experiment tooling.
