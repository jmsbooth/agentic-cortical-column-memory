# Complete pre-publication commit audit

**Audited branch:** public `main` at immutable commit `3146353e4ff4da58d5f9948ca8686fa1140696fa`. **Count:** 32 ancestor commits, including merges, in Git topological order. This ledger records engineering history and categories, **not separate historical software releases**.

The original September history established the architecture/reference implementation and the revised memory-first paper. October work published the prospective empirical protocol, then qualified evaluator isolation (Phase 1A) and SQLite/bitemporal durability (Phase 1B) with immutable evidence. See the exact commit SHA in Git for each change; category names are editorial classifications, not claims of public API compatibility at the time.

| SHA | Commit date (UTC) | Research milestone | Change type | Exact commit subject |
| --- | --- | --- | --- | --- |
| `3146353` | 2026-10-22 | Phase 1B: durable history | Merge / provenance | Merge Phase 1B exact-head local qualification evidence (#8) |
| `9c8db1a` | 2026-10-22 | Phase 1B: durable history | Validation / evidence | test(ccm): attach qualified Phase 1B exact-head local evidence |
| `e497371` | 2026-10-22 | Phase 1B: durable history | Merge / provenance | Merge CCM-EMP-002 Phase 1B qualified durable memory (#6) |
| `552962e` | 2026-10-22 | Phase 1B: durable history | Defect correction | fix(ccm): retain current state until future-effective supersession |
| `3c660dd` | 2026-10-22 | Phase 1B: durable history | Tooling / operations | chore: enable portable Git bundle export for Phase 1B local exact-head tests |
| `469cc44` | 2026-10-22 | Phase 1B: durable history | Merge / provenance | Merge qualified Phase 1A main into Phase 1B (no overlapping changed paths) |
| `6ad7ea2` | 2026-10-22 | Phase 1A: oracle boundary | Merge / provenance | Merge Phase 1A exact-head local evidence (#7) |
| `238a182` | 2026-10-22 | Phase 1A: oracle boundary | Validation / evidence | test(ccm): attach verified exact-head Phase 1A local regression evidence |
| `06e34ec` | 2026-10-22 | Phase 1A: oracle boundary | Merge / provenance | Merge CCM-EMP-002 Phase 1A exact-head qualified controls (#4) |
| `2222e94` | 2026-10-22 | Phase 1A: oracle boundary | Tooling / operations | chore: enable one-time Git bundle transfer for exact-head offline tests |
| `a78050b` | 2026-10-21 | Phase 1B: durable history | Defect correction | fix(memory): reject unanchored historical assertions and preserve uncertainty |
| `6bfa1f6` | 2026-10-21 | Phase 1B: durable history | Defect correction | fix(memory): tighten supersession validity and extend local crash tests |
| `507b8b6` | 2026-10-21 | Phase 1B: durable history | Validation / evidence | test(memory): add cross-process recovery and oracle isolation validation |
| `9aee6bb` | 2026-10-21 | Phase 1B: durable history | Compatible addition / candidate | feat(memory): expose SQLite memory backend in CCM public API |
| `c18520f` | 2026-10-21 | Phase 1B: durable history | Compatible addition / candidate | feat(memory): inject durable memory across agent invocations |
| `ed19ff8` | 2026-10-21 | Phase 1B: durable history | Compatible addition / candidate | feat(memory): Phase 1B SQLite persistence, temporal state and local validation |
| `2ddc7ec` | 2026-10-21 | Phase 1A: oracle boundary | Defect correction | fix: distinguish expected preflight block from missing/broken test executable [skip ci] |
| `4a0af1f` | 2026-10-21 | Phase 1A: oracle boundary | Validation / evidence | test: add exact-head local regression runner with immutable evidence capture |
| `39479c8` | 2026-10-21 | Phase 1A: oracle boundary | Documentation | docs: reconcile Phase 1A report with committed original logs |
| `ed35aed` | 2026-10-21 | Phase 1A: oracle boundary | Validation / evidence | test: commit original Phase 1A local logs and SHA256 manifest |
| `ee28858` | 2026-10-21 | Phase 1A: oracle boundary | Validation / evidence | test: publish local Phase 1A acceptance results and unqualified gates |
| `c1ebff1` | 2026-10-21 | Phase 1A: oracle boundary | Validation / evidence | test: prove oracle mutation cannot change memory input instructions |
| `96ff9fd` | 2026-10-21 | Phase 1A: oracle boundary | Validation / evidence | test: extend preflight to memory write and recall input plans |
| `90a90da` | 2026-10-21 | Phase 1A: oracle boundary | Compatible addition / candidate | feat: add evaluator-isolated memory input plans |
| `2c4e263` | 2026-10-21 | Phase 1A: oracle boundary | Defect correction | fix: gate run_registered behind CCM-EMP-002 preflight |
| `e0ae01a` | 2026-10-21 | Phase 1A: oracle boundary | Defect correction | fix: reject empirical and registered configs in legacy symbolic runner |
| `6dcb879` | 2026-10-21 | Phase 1A: oracle boundary | Validation / evidence | test: add CCM-EMP-002 oracle isolation contracts and empirical preflight |
| `24bc8ca` | 2026-10-21 | Prospective empirical protocol | Documentation | docs: publish prospective CCM empirical validation protocol v0.2.0 |
| `9ca43aa` | 2026-09-04 | Initial architecture / protocol | Research/architecture bootstrap | PER-346: revise CCM publication around structured memory |
| `7a42b7b` | 2026-09-04 | Initial architecture / protocol | Research/architecture bootstrap | PER-345: refresh smoke release artifacts |
| `795e2ff` | 2026-09-04 | Initial architecture / protocol | Research/architecture bootstrap | PER-345: prepare CCM protocol release v0.1.0 |
| `8a9ce21` | 2026-09-03 | Initial architecture / protocol | Research/architecture bootstrap | Initial commit |

Before the first formal GitHub tag/release, the repository had **zero released SemVer tags**. The `0.1.0` software label in historical files was an untaged development identifier, while the original and prospective research protocols were independently versioned. The **first formal public release target is `1.0.0`**, encompassing this accumulated history; no retroactive tags or fabricated publication dates are introduced.
