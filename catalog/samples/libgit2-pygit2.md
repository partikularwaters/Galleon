# libgit2/pygit2

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `1c788f345ef4e525d6a6a1a7d0d4da7dbbe8ec6f`
- Kind: Non-Web Libraries and Frameworks; Python bindings to the libgit2 C shared library providing Git plumbing operations for Python applications.
- Metadata: Python, C

## Records found

- By name: `AGENTS.md`, `AUTHORS.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `README.md`, `SPONSORS.md`, `docs/development.rst`, `docs/install.rst`, `docs/index.rst`, `.github/FUNDING.yml`, and `.github/dependabot.yml`
- Only by the content search: None. Content searches for governance, deprecation, maintainer, and security keywords matched `AGENTS.md`, `CHANGELOG.md`, and `CONTRIBUTING.md`, all of which were already identified by name.

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Designates the primary maintainer, lists individual project authors, channels project sponsorships to the maintainer, and notes that pull requests require maintainer review without defining formal elections, terms, or succession rules. | `AGENTS.md`, `AUTHORS.md`, `CONTRIBUTING.md`, `README.md`, `SPONSORS.md`, `.github/FUNDING.yml` | 2026-11-04 | Yes. No formal governance charter, voting mechanism, or maintainer onboarding procedure exists. |
| Decisions | Records retrospective release notes, behavioral updates, and API deprecations tied to pull requests and issues, but contains no proactive architecture decision records or design proposals. | `CHANGELOG.md` | 2026-11-04 | Yes. No architecture decision records, design proposal process, or RFC archives exist in the repository. |
| Contribution | Outlines pull request workflows, branch setup, coding conventions for C11 and Python, Sphinx docstring formats, test invocation via pytest, linting with ruff, type checking with mypy, stubtest validation, non-code community participation, and commit message formats including AI assistance tags. | `CONTRIBUTING.md`, `docs/development.rst` | 2026-06-11 | No |
| Release and change | Tracks chronological version additions, fixes, deprecations, and breaking changes in a curated log, and coordinates automated wheel building across multiple operating systems, sdist bundling, release notes parsing, PyPI deployment, and GitHub Releases on version tags. | `CHANGELOG.md`, `.github/workflows/wheels.yml`, `.github/workflows/parse_release_notes.py` | 2026-11-04 | No |
| Security reporting | Discusses technical security measures such as pinned dependency compilation, self-contained wheels, and safe credential handling, but provides no instructions, contacts, or policies for reporting security vulnerabilities. | `AGENTS.md` | 2026-11-02 | Yes. No security disclosure policy, private contact method, or vulnerability reporting instructions exist. |
| Continuation | Automates dependency update checking via Dependabot configuration, but provides no milestone schedules, roadmaps, or future release plans. | `.github/dependabot.yml` | 2025-11-30 | Yes. No public roadmap, development milestones, or planned feature backlogs exist in repository records. |
| Orientation | Introduces the package scope, Python version support matrix, licensing, build and installation prerequisites, documentation links, and Valgrind memory leak debugging instructions. | `README.md`, `docs/index.rst`, `docs/install.rst`, `docs/development.rst` | 2026-11-04 | No |
| Agent instructions | Details repository architecture, C extension layout, CFFI module generation, testing fixtures, test isolation practices, formatting and type checking commands, constraints forbidding unauthorized git commits, and mandatory commit trailer formatting for machine assistance. | `AGENTS.md` | 2026-11-02 | No |

## Practices worth noting

- Automated release notes generation from changelog: Defined in `.github/workflows/parse_release_notes.py` and `.github/workflows/wheels.yml`. A Python helper parses the newest version section from `CHANGELOG.md` during GitHub Actions tag runs, passing the text directly to the GitHub release creation step so release documentation is never duplicated.
- AI attribution policy for commits: Defined in `CONTRIBUTING.md` and `AGENTS.md`. Contributors and automated tools are instructed to append an explicit model trailer to commit messages when using machine generation, creating a verifiable audit trail without prohibiting assistance.
- C extension type stub validation: Defined in `CONTRIBUTING.md`, `AGENTS.md`, and `mypy-stubtest.ini`. The project requires running mypy stubtest via `build.sh stubtest` to ensure that compiled C extension signatures in `pygit2/_pygit2.pyi` remain synchronized with runtime extension behavior.
- Non-code contribution onboarding: Defined in `CONTRIBUTING.md`. The guidelines explicitly validate non-coding community contributions, such as reproducing issues, reviewing peers' pull requests, clarifying documentation, and answering user inquiries.
- Comprehensive dependency isolation in automated packaging: Defined in `.github/workflows/wheels.yml` and `pyproject.toml`. Pinned versions of libgit2, libssh2, and OpenSSL are compiled from source and bundled into self-contained wheels via cibuildwheel and auditwheel or delocate, protecting downstream users from dynamic linking mismatches.

## Stale or misleading records

- Version number in `AGENTS.md`: The file states the version is 1.19.3, but `pygit2/_build.py` specifies version 1.21.0, which was tagged and released on 2026-11-04.
- Valgrind Python version in `docs/development.rst`: The example instructions demonstrate compiling Python 3.9.18 to run Valgrind leak checking, but `README.md` and `pyproject.toml` declare that the library supports only Python 3.11 through 3.15.
- Contributor count in `AUTHORS.md`: The file enumerates 38 contributors, whereas git commit history shows 257 distinct authors have contributed commits to the repository.

## Dimensions

- Contribution breadth: Many. Git commit logs reflect 257 distinct authors across the project's lifetime, and `AUTHORS.md` acknowledges 38 contributors spanning features, bug fixes, build maintenance, and documentation.
- Decision authority: One person. `AGENTS.md` identifies J. David Ibáñez as the maintainer, all financial sponsorship links in `README.md`, `SPONSORS.md`, and `.github/FUNDING.yml` direct exclusively to his GitHub Sponsors profile, and git history demonstrates he has authored 1,221 commits while reviewing, merging, and tagging all releases.
- Release surface: Published. Binary wheels for Linux, macOS, and Windows alongside source distributions are automatically built and published to PyPI on tagged commits, complemented by GitHub Releases generated from repository tags.
- Exposure: Exposed. pygit2 is a widely used foundational plumbing library for Git operations in Python, distributed publicly on PyPI and relied upon across diverse development and production environments.
- Agent role: Bounded. `AGENTS.md` provides explicit build, architecture, and testing instructions for automated agents, while policy prohibits unsolicited commits and mandates an attribution trailer when agents participate.
- Work shape: Continuing line, ordered pipeline, and accumulating records. Maintenance proceeds as an ongoing continuous line tracking upstream libgit2 and Python releases, follows an ordered CI pipeline for building, linting, testing, and wheel generation, and maintains accumulating records in `CHANGELOG.md` and `AUTHORS.md`.

## Gaps

- Pull request discussions, code reviews, and issue triage conversations conducted on GitHub rather than within the repository files.
- Private security vulnerability reporting procedures or security advisories that may be configured through GitHub repository settings.
- Formal selection criteria or thresholds used to determine which contributors are added to `AUTHORS.md`.
- External communication channels between pygit2 maintainers and upstream libgit2 developers regarding shared release schedules.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 1,737 stars, last push
2026-11-06.

| Draft claim | Check | Result |
| --- | --- | --- |
| `AGENTS.md` forbids commits unless the user asks, and requires `Assisted-by:` on agent commits | read (293 lines), lines 274 to 276 | Confirmed. Human-authored commits are exempt |
| `CONTRIBUTING.md` asks for an AI-assistance tag in the commit message | line 87 | Confirmed. Its example names a model only, while libkrun's rule names harness and model |
| `AGENTS.md` says version 1.19.3; `_build.py` says 1.21.0, tagged 2026-11-04 | `grep`, `git tag` | Confirmed. The guide names `_build.py` as canonical in the same line, so the drift is self-flagging |
| `docs/development.rst` builds Python 3.9.18 for Valgrind while support starts at 3.11 | `grep` | Confirmed (lines 73 to 76) |
| `AUTHORS.md` lists 38 contributors against 257 in git | read | **Dropped:** `AUTHORS.md` lists about 250 names, close to the git count. The draft's claim is wrong |
| 257 distinct authors; the maintainer authored 1,221 commits | `git log` | 257 confirmed. **Corrected:** 1,205 of 2,659 |
| The maintainer merges all pull requests | GitHub API, last 100 merged | Confirmed: 100 of 100 |
| 53 commits carry `Assisted-by` | `git log` | New count, not in the draft |
| No security policy | GitHub API | Confirmed gap. Private vulnerability reporting is **off** |
| The study changed no files | `git status` | Confirmed |

**Judgment calls:**
- **Exposure:** **exposed**. pygit2 bundles libgit2, libssh2, and OpenSSL
  into its wheels and handles remote repositories and credentials, so a flaw
  can reach users through network input.
- **Decisions:** `CHANGELOG.md` records deprecations and breaking changes.
  That is a change record, so the layer stays a gap for decision records.

**Standing:** illustration for the AI-contribution-policy entry (a rule in
both the human and agent guides, with a "no commits unless asked" limit for
agents) and for release (release notes parsed from the changelog). Decision
authority is one person, merging every pull request. Counter-examples: the
stale version line in the agent guide and the old Valgrind recipe. Held for
O.

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS, about 58,500
tokens, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | The maintainer named in `AGENTS.md`, confirmed by `CONTRIBUTING.md`; no decision log, only changelog entries | Found for who; correct gap for decision records |
| 2. How a change gets accepted | Focused pull request, style and header rules, stub updates, `pytest`, ruff, mypy, stubtest, commit format with `Assisted-by:`, maintainer review | Found |
| 3. Private security report | Not in the files | Correct gap |
| 4. Current and planned work | Not in the files; the changelog ends at the 1.21.0 release | Correct gap |
| 5. What an agent reads first and must not do | `AGENTS.md`, `CONTRIBUTING.md`, `docs/development.rst`; no commits unless asked, keep the trailer, keep `_build.py` importable, no hardcoded credentials | Found |

**O marks:** governance (who), contribution, and agent instructions,
including the AI-attribution rule. The reader did not mention the stale
version line in `AGENTS.md`; it did not need the version to answer.

**Run note:** the answer opened with a "Current Goal and Verified State"
block and closed with a "Next Action" block. Those come from the reader's
global Antigravity instructions, not from the repository.
They do not change the scores, but the reader is not as context-free as the
kit assumes.

## Source deprecation search

Run 2026-11-24 under the method's new step 4 (source and packaging files,
read only for dates and versions).

No deprecation with a date or removal version in source or packaging files.
