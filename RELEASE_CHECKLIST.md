# Architecture preprint release checklist

Historical protocol identifiers are unchanged. Assign the publication tag and actual release date at release; this checklist does not freeze CCM-EMP-002.

## Paper and claims

- [ ] Title and abstract describe the memory-first architecture/protocol release.
- [x] Authorship, date, version, repository, license, and peer-review status are explicit.
- [x] No fabricated registered result is reported.
- [x] TBT, TBP/Monty, HTM, and CCM are distinguished.
- [ ] Column != agent and one-agent/multi-agent composition are explicit.
- [ ] Reference frames, observations, relations, state, hypotheses, predictions, temporal semantics, recall, reconciliation, active evidence, invariants, and termination are defined.
- [ ] Memory baselines M0-M6, CCM ablations, memory tasks, memory metrics, resource controls, statistics, threats, and negative-results policy are registered.
- [ ] `paper/build/main.pdf` compiles from source without overfull/clipped content or unresolved references.

## Repository and validation

- [x] Reference implementation and deterministic task worlds are present.
- [x] Run manifests and provenance-bearing JSONL traces are generated.
- [x] Unit, integration, invariant, regression, and smoke tests are present.
- [x] GitHub Actions runs tests, smoke validation, static compilation, and paper checks.
- [ ] README and reproduction guide document clean-checkout execution and the canonical repository name.
- [x] `CITATION.cff`, code license, paper license, and changelog are present.
- [x] Historical smoke output and Phase 1A/1B evidence are labelled software validation; no empirical results are committed.

## Before publishing the tag

- [ ] Review the generated PDF and the final diff.
- [ ] Run `git diff --cached --check` after staging.
- [ ] Assign the approved publication tag and citation version to the exact reviewed paper/repository commit.
- [ ] Create a GitHub release containing the PDF, source, protocol, configs, smoke output, and checksums.
- [ ] Add a permanent archive DOI in a later manuscript version if one exists.
- [ ] Update the website with status `Architecture and Registered Evaluation Protocol` and `Peer Review: Not peer reviewed`.
- [ ] Verify canonical links and actual release metadata; if the owner elects to rename, update links and local `origin` consistently.
