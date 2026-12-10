# Changelog

All formal **software/research-artifact releases** follow [Semantic Versioning 2.0.0](https://semver.org/). The version is independent of the scholarly manuscript and research protocol IDs. The PATCH component has no arbitrary upper bound; backward-compatible features still require MINOR and incompatible public API changes require MAJOR.

## [Unreleased]

- Phase 1C.1: independently qualified lexical/vector, episodic, and temporal knowledge-graph baselines; see issue #9. **Planned, not implemented.**
- Full real-model confirmatory results and formal publication review remain pending; no performance advantage is claimed.

## [1.0.0] — Initial formal publication

### Added
- Agent-internal Cortical-Column Memory model, structured memory/reference frames, typed observations and relationships, bounded recall, context assembly, evidence acquisition, and explicit reconciliation.
- Dependency-free Python reference implementation with declared public API and reproducible deterministic symbolic smoke controls.
- Durable SQLite per-agent/per-column memory with transactional, temporal and bitemporal state, late-arrival and future-effective supersession handling.
- Evaluator-only versus model-visible boundaries, negative leakage tests, registered-runner fail-closed gate, exact-head local validation and permanent raw/log evidence.
- Research manuscript, bibliography, independent scholarly dating, historical registration and prospective CCM-EMP-002 evaluation protocol; code and manuscript licenses.

### Corrected
- Memory-first/one-agent conceptual framing (columns are not agents; orchestration and TPAA are not prerequisites).
- Legacy symbolic oracle leakage for empirical paths; historical-state/supersession consistency; incorrect future-effective supersession behavior.
- Broken canonical repository links and original preregistration runner instructions. Software-version identifiers are excluded from the manuscript and compiled PDF.

### Qualification
- All eight local regression stages, including 90 tests, passed at the final Phase 1B source commit `552962ec4c99efe771fdb24e6db009b9bb3d1f75`. Publication metadata and the manuscript require an additional candidate-release validation before tagging.
- **Not empirical performance evidence.** Independent baselines, real-model pilot, prospective freeze and confirmatory runs remain unfinished.

## Historical development: September–October 2026 (untagged)

The initial proposal and subsequent research revisions sometimes called themselves `v0.1.0`; the prospective empirical protocol is numbered `0.2.0`. Neither software version was actually published as a GitHub Release or Git tag. These historical identifiers remain in archival research records. They do **not** establish retroactive software releases. For a complete commit-by-commit classification, see [`docs/commit-audit.md`](docs/commit-audit.md).
