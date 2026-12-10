# Software and research-artifact versioning

This repository follows [Semantic Versioning 2.0.0](https://semver.org/) for the **software and GitHub release artifacts**, not the scholarly manuscript or the study protocols.

## Version contract

- `MAJOR.MINOR.PATCH` is recorded in `VERSION`, `pyproject.toml`, `ccm.__version__`, and `CITATION.cff` and is checked for consistency by `python3 scripts/check_version.py`.
- A Git tag is named `vMAJOR.MINOR.PATCH` (the leading `v` belongs to the tag, not the SemVer number). Each tagged release is immutable and identifies one source commit and its PDF, GitHub source archives, release notes, and checksums.
- **MAJOR:** incompatible change to the declared supported API in [`public-api.md`](public-api.md) or its serialized contracts.
- **MINOR:** backward-compatible new supported functionality or API deprecation. Also allowed for substantial internal improvements.
- **PATCH:** backward-compatible defect correction or correction to an already released research artifact. Patch may increment to arbitrary positive integers, e.g. `1.0.9` -> `1.0.10`; **new public features cannot be hidden in patch releases**.
- Changes to tests or internal docs that are not part of a published correction may be accumulated under `Unreleased` until the next required version bump. A release uses the highest applicable bump. Reset the lower components when MAJOR/MINOR advances.
- Prerelease identifiers such as `1.1.0-rc.1` may be used for testing before a later stable release. Never overwrite a published version or move a release tag.

## Separate research and software identifiers

The manuscript is a scholarly preprint with its title, author, independent date, and peer-review/evidence status. **It contains no software SemVer number**, including in the compiled PDF. The software release page and GitHub citation metadata carry the version; readers can link to an immutable source tag.

The initial/original research registration and the prospective CCM-EMP-002 study each have their **own historical protocol revision identifiers**. A software patch or minor release does not silently amend a frozen study protocol; changes to hypotheses, endpoints, holdouts, or statistical rules require a documented, explicitly prospective protocol amendment. Do not present tests of a deterministic symbolic model as real-model empirical results.

## Release procedure

1. Determine the public API impact and choose the next correct SemVer. For the **first formal publication**, use `1.0.0`. This does **not** imply completed model-memory effectiveness validation.
2. Record changes in `CHANGELOG.md` and `RELEASE_NOTES.md`; update `VERSION`, package metadata, and `CITATION.cff` together. Keep exact source SHA, test outputs, and artifact checksums.
3. Run `python3 scripts/check_version.py` (and `--pdf paper/build/main.pdf` after recompiling), the complete test suite, negative preflights, source/paper checks, and PDF visual QA.
4. Confirm authorship, IP/publication authorization, accuracy of research claims, and the release checklist. GitHub CI success establishes software tests, **not** legal clearance or scientific effectiveness.
5. Run the **manually dispatched** GitHub release workflow only after clearing IP/independence and reviewing the release candidate. Its approval input is an authorization attestation; it checks source consistency, full software tests, the versionless compiled PDF and tag immutability before tagging the latest default-branch commit and uploading checksums. If release permissions are unavailable, publication remains BLOCKED rather than being claimed complete.
6. Corrections after publication use a new higher version; never rewrite a tag, previously released PDF, or historical study evidence.

## History: no invented releases

The September and October development work used informal `v0.1.0` naming and separately numbered research protocols, but **there were no GitHub Releases and no tags** at the pre-publication audit commit `3146353e4ff4da58d5f9948ca8686fa1140696fa`. These are historical development stages consolidated into the initial formal `1.0.0` release, *not* retroactively released SemVer packages. The complete, auditable source history is in [`commit-audit.md`](commit-audit.md).
