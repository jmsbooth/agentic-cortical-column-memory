# 1.0.0 — Initial formal architecture-and-protocol publication

When published, this will be the first formal Semantic Versioning release of the **Cortical-Column Memory (CCM)** research artifact and dependency-free Python reference implementation. Previous September/October development and research-protocol identifiers were **not** GitHub releases or Git tags.

### Included

- Agent-internal bounded memory/modeling columns, explicit reference frames, typed observations, bounded recall, context assembly, contradiction-preserving reconciliation, optional active evidence, and a provider-neutral adapter contract.
- SQLite durable memory: cross-session persistence, bitemporal current/historical views, late-arrival and supersession behavior, provenance, namespace boundaries and transactional safety.
- Evaluator/agent input isolation and fail-closed empirical preflights to prevent the symbolic test harness from being presented as a real-model comparison.
- Full local software validation: 90 tests and eight exact-head regression stages qualified at commit `552962ec4c99efe771fdb24e6db009b9bb3d1f75`; original logs and SHA-256 evidence are preserved in the repository. Subsequent release-metadata edits require fresh validation against the release candidate commit.
- The manuscript, source, historical research protocol and the prospective, **unfrozen** CCM-EMP-002 empirical plan.

### Research status and limitations

**Architecture and evaluation-protocol preprint, not peer reviewed.** There are **no qualifying real-model comparative effectiveness results**, and no claim that CCM outperforms vector, episodic, temporal graph or other agent-memory systems. The independent empirical baselines and ablations are planned in Issue #9. Do not cite symbolic smoke results as evidence of a performance advantage.

Software SemVer applies to the GitHub release/package and declared public API; it does not appear inside the paper/PDF. The original and prospective study protocol identifiers remain separate and immutable as historical records.
