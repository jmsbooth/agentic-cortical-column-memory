# Declared public API for the initial formal release

Semantic Versioning governs the supported source/serialization contracts listed here. This is a **reference research implementation**, not a claim of production hardening or comparative effectiveness.

## Supported interfaces

- **Data:** `ccm.schemas.models` and the top-level exports `ActionResult`, `ColumnState`, `EvidenceAction`, `Hypothesis`, `Observation`, `Prediction`, `Relation`, `ReferenceFrame`, `State`, `Transition`, and `Vote`. Documented field names/meaning and serialization methods are compatibility-sensitive.
- **Memory:** `ccm.memory.MemoryStore`, `MemoryConflict`, `SQLiteMemoryStore` and its documented public operations (`write`, `write_many`, `get`, `retrieve`, `historical`, `current`, `supersede`, `all`, `recall`, `trace`, `snapshot_digest`, `stats`), including bitemporal and namespace behavior in [`durable-memory.md`](durable-memory.md). The SQLite storage schema has **its own `PRAGMA user_version` migration policy**, not the package SemVer.
- **Agent integration:** `ccm.orchestration.engine.CCMEngine` and its explicit `memory_factory` injection; `ccm.recall` context assembly, public memory query/context types, reference-frame transition validation, and the documented column contract.
- **Empirical boundary:** published `ModelVisibleCase` vs evaluator-only access contracts and public preflight behavior. The legacy symbolic runner is retained for software smoke tests, not real-model empirical claims.

Compatible additions and bug fixes follow MINOR and PATCH respectively. Removing/changing a supported call, serialized field, or its contract in an incompatible way requires a MAJOR bump after `1.0.0`. Changes to internal helpers and tests that do not change this contract are not automatically breaking API changes.

## Explicitly not guaranteed by this API

Private implementation methods, fixture/task generator internals, synthetic strategy implementations, research outcomes, specific runtime performance numbers, hosted model adapters, cross-provider behavior, SQLite file portability beyond documented schema rules, and a future model provider's output. The reference backend does **not** guarantee encryption-at-rest, cross-user enforcement, or distributed replication. Research protocol revisions are governed by preregistration amendment rules instead.

No GitHub release or tagged version is inferred merely because a number appears in source metadata: **the source tag and release record are authoritative for actual publication**.
