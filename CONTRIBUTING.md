# Contributing to ARES

Thanks for your interest in ARES.

## Project rules
- Keep scenarios fictional and abstract.
- Keep canonical state transitions inside the deterministic rules engine.
- Treat model/provider output as untrusted proposals.
- Add tests for new state transitions and invariants.
- Preserve reproducibility for a fixed seed and action sequence.
- Give each programming language a clear, measurable responsibility.
- Document public API and cross-language contracts.

## Pull requests
Include a problem statement, design summary, tests, reproducibility notes, and screenshots for interface changes.

## Local checks
- Backend: \`cd backend && pytest\`
- Frontend: \`cd frontend && npm run build\`
- Rust: \`cd crates/ares-sim && cargo test\`
- Go: \`cd services/go-event-gateway && go test ./...\`
