# Initial formal publication checklist — 1.0.0

SemVer belongs to **the GitHub release, source package, metadata, and tag**, not the manuscript or its PDF. The research artifact is an architecture-and-protocol preprint, not an effectiveness study.

## Authorship, evidence and interpretation
- [x] Paper distinguishes agent-internal columns from agents and TBT inspiration from biology.
- [x] Paper/README distinguish real-model results from deterministic software smoke tests.
- [x] Protocol revision history preserved; prospective CCM-EMP-002 draft is not represented as a frozen/executed study.
- [ ] Confirm formal publication authority, IP ownership, and any required employer independence/publication reviews; do not infer clearance from a passing test.
- [ ] Manually review final PDF for layout, citations, diagrams, no software SemVer, and research claims.

## Source and compatibility
- [x] 32 ancestral commits at pre-publication `main` audited with exact SHAs.
- [x] `VERSION`, Python package metadata, code module and `CITATION.cff` agree.
- [x] Versioning, public API compatibility boundary and independent protocol versioning documented.
- [ ] Confirm all updated source links and reproduction steps using a fresh checkout.
- [ ] CI and fresh **release-candidate exact-head** unit, negative, smoke, paper and PDF checks pass.
- [ ] Record final diff review and GitHub release evidence/manifests.

## GitHub publication
- [ ] Publish immutable annotated `v1.0.0` tag at the qualified release commit.
- [ ] Publish GitHub Release `1.0.0` with paper PDF, release notes, source archives and checksums.
- [ ] Verify the GitHub Release assets and checksum after publication.
- [ ] Consider a permanent DOI/Zenodo archive and site link separately.

The unchecked administrative and human-review items are **not** automatically satisfied by CI; they remain visible gates even when automated release mechanics are configured.
