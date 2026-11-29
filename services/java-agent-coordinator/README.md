# ARES LEGION — Java Agent Coordinator

LEGION is a deterministic, explainable policy-proposal coordinator for fictional ARES scenarios. It evaluates national civic indicators and ranks proposals for humanitarian support, economic stabilization, governance reform, diplomatic engagement, resilience investment or status quo.

This is simulation decision support only. It does not execute actions or control real-world systems.

## Requirements
- Java 21+
- Maven 3.9+

## Build and test
```bash
mvn test
mvn -q package
java -cp target/classes org.ares.Coordinator --self-test
```

## Design
- Validates finite indicator values in [0,100].
- Generates candidates using transparent thresholds.
- Resolves candidates to one proposal per nation.
- Applies deterministic priority and tie-break ordering.
- Produces immutable decision batches, evidence and rationales.
- Rejects duplicate nation identifiers.
- Has no runtime dependencies.

## Contract and limitations
Each signal contains a nation ID and normalized stability, economy, food-security and diplomatic-trust metrics. A versioned JSON contract and OLYMPUS integration are future work. Thresholds are illustrative scenario heuristics, not validated forecasts or prescriptions.