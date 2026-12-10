#!/usr/bin/env python3
"""Validate CCM's release SemVer, matching package metadata and versionless paper.

Only source-level software metadata carries SemVer. The paper is independently
identified by title/date and must not contain a software version number.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEMVER = re.compile(r'^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)'
                    r'(?:-((?:0|[1-9]\d*|\d*[A-Za-z-][A-Za-z\d-]*)'
                    r'(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][A-Za-z\d-]*))*))?'
                    r'(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$')
PAPER_VERSION = re.compile(r'(?<![\w.])v?(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?(?![\w.])')


def parse_version(value: str) -> tuple[int, int, int]:
    m = SEMVER.fullmatch(value)
    if not m:
        raise ValueError(f'invalid SemVer 2.0.0: {value!r}')
    return tuple(int(m.group(i)) for i in (1, 2, 3))


def bump(value: str, kind: str) -> str:
    major, minor, patch = parse_version(value)
    if '-' in value or '+' in value:
        raise ValueError('bump only from a stable MAJOR.MINOR.PATCH; finalize prereleases separately')
    if kind == 'major':
        return f'{major+1}.0.0'
    if kind == 'minor':
        return f'{major}.{minor+1}.0'
    if kind == 'patch':
        return f'{major}.{minor}.{patch+1}'
    raise ValueError(f'unsupported version bump: {kind}')


def read_version(root: Path = ROOT) -> str:
    value = (root / 'VERSION').read_text(encoding='utf-8').strip()
    parse_version(value)
    return value


def check(root: Path = ROOT, pdf: Path | None = None) -> list[str]:
    errors = []
    try:
        version = read_version(root)
    except (OSError, ValueError) as exc:
        return [str(exc)]
    metadata = {
        'pyproject.toml': (r'^version\s*=\s*"([^"]+)"\s*$', 1),
        'ccm/__init__.py': (r'^__version__\s*=\s*"([^"]+)"\s*$', 1),
        'CITATION.cff': (r'^version:\s*(\S+)\s*$', 1),
    }
    for path, (pattern, group) in metadata.items():
        try:
            text = (root / path).read_text(encoding='utf-8')
            match = re.search(pattern, text, re.MULTILINE)
            if not match or match.group(group) != version:
                errors.append(f'{path} version does not match VERSION {version}')
        except OSError as exc:
            errors.append(f'{path}: {exc}')
    if not re.search(r'^\*\*Release candidate version:\*\* `'+re.escape(version)+r'`',
                     (root / 'README.md').read_text(encoding='utf-8'), re.MULTILINE):
        errors.append('README version is missing or inconsistent')
    repo_url = 'https://github.com/jmsbooth/agentic-cortical-column-memory'
    if repo_url not in (root / 'CITATION.cff').read_text(encoding='utf-8'):
        errors.append('CITATION.cff repository URL differs from actual public repository')
    # Input paper source is independently dated; don't remove or amend the
    # archival *protocol* version fields in preregistration/.
    paper = root / 'paper'
    for path in [paper / 'main.tex', *(paper / 'sections').glob('*.tex'), *(paper / 'tables').glob('*.tex')]:
        s = path.read_text(encoding='utf-8')
        if m := PAPER_VERSION.search(s):
            errors.append(f'software SemVer found in manuscript source {path.relative_to(root)}: {m.group(0)}')
        if '\\releaseversion' in s:
            errors.append(f'deprecated release version macro in manuscript: {path.relative_to(root)}')
    if pdf is not None:
        path = pdf if pdf.is_absolute() else root / pdf
        if not path.exists():
            errors.append(f'PDF does not exist: {path}')
        elif not shutil.which('pdftotext'):
            errors.append('pdftotext unavailable; cannot verify compiled paper text')
        else:
            res = subprocess.run(['pdftotext', '-layout', str(path), '-'],
                                 capture_output=True, text=True)
            if res.returncode != 0:
                errors.append(f'PDF extraction failed: {res.stderr.strip()}')
            elif m := PAPER_VERSION.search(res.stdout):
                errors.append(f'Software SemVer in compiled PDF: {m.group(0)}')
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf', type=Path, help='Also inspect the compiled PDF (requires pdftotext)')
    parser.add_argument('--suggest', choices=['major', 'minor', 'patch'], help='Suggest next version without modifying files')
    args = parser.parse_args()
    errs = check(pdf=args.pdf)
    if errs:
        for error in errs:
            print('FAIL:', error, file=sys.stderr)
        return 1
    value = read_version()
    print(f'VERSION CHECK OK: {value}; paper text has no software SemVer')
    if args.suggest:
        print(f'NEXT {args.suggest.upper()}: {bump(value,args.suggest)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
