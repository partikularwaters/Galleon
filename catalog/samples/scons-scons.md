# SCons/scons

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `3c2504e00927cc31d5dcafe98103a6c688a4197a`
- Kind: Software Tools; a software construction tool written in Python that analyzes source dependencies and invokes build commands.
- Metadata: Python

## Records found

- By name:
  - `AGENTS.md`
  - `CONTRIBUTING.rst`
  - `README.rst`
  - `README-package.rst`
  - `README-SF.rst`
  - `RELEASE.txt`
  - `ReleaseConfig`
  - `CHANGES.txt`
  - `.github/PULL_REQUEST_TEMPLATE.md`
  - `.github/ISSUE_TEMPLATE/feature_request.md`
  - `.github/ISSUE_TEMPLATE/bug_report.md`
  - `.github/ISSUE_TEMPLATE/config.yml`
  - `.github/FUNDING.yml`
  - `NEWS.d/changes/4306.bugfix`
  - `NEWS.d/changes/NNNN.bugfix`
- Only by the content search:
  - `bench/README.txt`
  - `bin/xml_export-README`
  - `template/RELEASE.txt`
  - `test/Removed/README.md`
  - `test/Removed/Copy-Method/README.md`
  - `test/Removed/SourceCode/README.md`
  - `test/Removed/SourceSignatures/README.md`
  - `test/Removed/TargetSignatures/README.md`
  - `testing/docker/docker.rst`
  - `testing/framework/test-framework.rst`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Designate project ownership under The SCons Foundation, document historical authoring by Steven Knight and co-management by Bill Deegan and Gary Oberbrunner, list core team maintainers, and identify financial sponsorship recipients. | `README.rst`, `CONTRIBUTING.rst`, `.github/FUNDING.yml`, `pyproject.toml` | 2026-11-20 | Formal bylaws, voting procedures, and charter documents are not present in the tree. |
| Decisions | Establish a structured deprecation warning class hierarchy, define the minimum and deprecated Python versions in a centralized configuration, keep horse-race benchmark harnesses that recorded implementation choices, and verify removed interfaces fail cleanly. | `ReleaseConfig`, `SCons/Warnings.py`, `bench/README.txt`, `test/Removed/README.md` | 2026-10-13 | Architecture Decision Records (ADRs) or meeting minutes outside commit and change logs are not stored in the repository. |
| Contribution | Require pre-screening all bug reports and feature ideas on the mailing list or Discord server before opening GitHub issues (blank issues disabled), mandate test suite additions for PRs, require Signed-off-by commit messages, and establish coding conventions. | `CONTRIBUTING.rst`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/ISSUE_TEMPLATE/config.yml`, `testing/framework/test-framework.rst` | 2025-12-26 | None. |
| Release and change | Record per-contributor change summaries, collect pending news items in news fragment files, prepare upcoming release notes from a standardized template, and automate release metadata updates across the tree. | `RELEASE.txt`, `ReleaseConfig`, `CHANGES.txt`, `NEWS.d/changes/4306.bugfix`, `NEWS.d/changes/NNNN.bugfix`, `template/RELEASE.txt`, `bin/update-release-info.py` | 2026-11-22 | None. |
| Security reporting | Provide standard bug submission forms that route bug reports through public mailing lists and Discord channels, without defining a private reporting channel or security disclosure policy. | `.github/ISSUE_TEMPLATE/bug_report.md`, `CONTRIBUTING.rst` | 2025-12-26 | Dedicated security disclosure instructions, contacts, and advisories are absent from tree records; whether GitHub Private Vulnerability Reporting is active is not visible locally. |
| Continuation | Accumulate pending pull request summaries and feature removals under an unreleased heading in the change log, draft forthcoming release notes, and preserve pending news fragments awaiting the next release cycle. | `CHANGES.txt`, `RELEASE.txt`, `NEWS.d/changes/4306.bugfix`, `NEWS.d/changes/NNNN.bugfix` | 2026-11-22 | Project roadmaps, sprint schedules, and milestone trackers are not tracked in tree files. |
| Orientation | Explain software capabilities, list runtime and installation dependencies, detail in-place development usage without packaging, describe repository directories, and map documentation build concepts. | `README.rst`, `README-package.rst`, `README-SF.rst`, `CONTRIBUTING.rst`, `doc/overview.rst` | 2026-08-24 | None. |
| Agent instructions | Define repository layout, execution commands for building and testing, documentation update constraints, lint and type checks, policy for AI-generated contributions (including required git trailers), and provide a generator for an AI-tailored manpage. | `AGENTS.md`, `CONTRIBUTING.rst`, `bin/scons-man-to-ai.py` | 2026-09-09 | None. |

## Practices worth noting

1. AI contribution policy and instructions (`CONTRIBUTING.rst` and `AGENTS.md`): Defines clear expectations for AI-assisted contributions, requiring the human submitter to take full legal and technical responsibility, mandate disclosure via an `Assisted-by:` trailer in signed commits, and supply an `AGENTS.md` guide detailing exact test, lint, and formatting workflows.
2. AI-condensed documentation tool (`bin/scons-man-to-ai.py`): Parses the complete DocBook XML documentation sources to produce `scons-ai.md`, stripping styling, cross-references, and narrative examples while retaining all CLI flags, builders, and construction variables to reduce token consumption for agent context windows.
3. Centralized release configuration (`ReleaseConfig`): Defines release versions, Python deprecation thresholds, and copyright years in a single Python configuration file, which the utility `bin/update-release-info.py` reads to synchronize code, documentation, and packaging metadata.
4. Dedicated negative tests for removed features (`test/Removed/README.md`): Preserves test suites specifically confirming that removed APIs raise appropriate exceptions (such as `AttributeError` or `NameError`) rather than silently succeeding, while parking obsolete functional test scripts in subdirectories marked by `sconstest.skip`.
5. Retained implementation horse-racing benchmarks (`bench/README.txt`): Checks in timing harnesses and microbenchmarks used during code reviews to choose between specific language constructs, ensuring future maintainers can reproduce and re-evaluate those performance decisions on newer Python interpreters.

## Stale or misleading records

- `README-SF.rst`: Claims that examples will show the `bootstrap.py` approach, but `bootstrap.py` does not exist in the repository (verified by `ls bootstrap.py` returning exit code 1).
- `CONTRIBUTING.rst`: Contains a directory listing section with an entry describing `README.rst` as "What you're looking at right now", reflecting text copied verbatim from `README.rst`.
- `bin/xml_export-README`: Describes `xml_export` as a utility for downloading project data from SourceForge DocManager, but `CONTRIBUTING.rst` notes that `xml_export` is obsolete because the project migrated from SourceForge to GitHub and PyPI.
- `README.rst` and `README-SF.rst`: State that the last release supporting Python 3.7 or Python 3.8 is 4.11.0, but `CHANGES.txt` states that the last release supporting Python 3.7 or Python 3.8 is 4.11.1, which corresponds to an existing git tag in the repository (verified by `git tag | grep -E "4\.11\."`).

## Dimensions

- Contribution breadth: many. The repository records 188 authors across git history (`git shortlog -s -n HEAD | wc -l`), with 17 distinct authors committing over the past year (`git shortlog -s -n --since="1 year ago" HEAD | wc -l`).
- Decision authority: a small group. Maintenance is co-managed by Bill Deegan and Gary Oberbrunner according to `README.rst`, with project sponsorships channeled to two accounts in `.github/FUNDING.yml`. Recent merge commit activity reflects concentrated operational review, with 47 of the last 50 merge commits authored by William Deegan (`git log --merges -n 50 --format="%an <%ae>" | sort | uniq -c`).
- Release surface: published. The software is distributed as standalone packages and published to PyPI as wheels and source tarballs (configured via `pyproject.toml` and built via `scripts/scons.py`).
- Exposure: low. SCons operates locally or in CI environments executing user-provided build scripts (`SConstruct` and `SConscript`). It is not a network daemon, does not process untrusted multi-tenant inputs, and does not require elevated system privileges.
- Agent role: bounded. The project maintains an explicit policy for AI tools in `CONTRIBUTING.rst`, checks in machine-readable developer instructions in `AGENTS.md`, and includes a custom script to generate AI-oriented documentation from source XML (`bin/scons-man-to-ai.py`).
- Work shape: accumulating records. Each accepted change is recorded under author headings in `CHANGES.txt`, staged in `RELEASE.txt`, added as individual news fragments in `NEWS.d/changes/`, and tracked across a linear progression of 10,247 commits (`git rev-list --count HEAD`).

## Gaps

- GitHub repository settings: Webhook integrations, branch protection rules, required CI checks, and GitHub Private Vulnerability Reporting status cannot be inspected from local workspace files.
- Steering discussions: Community discussions, design debates, and triage conversations occurring on external platforms (the SCons Discord server and Python.org mailing lists referenced in `.github/ISSUE_TEMPLATE/config.yml` and `CONTRIBUTING.rst`) are not archived inside this repository.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 2,443 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| `CONTRIBUTING.rst` allows AI help with conditions and an `Assisted-by:` trailer | lines 592 to 615 | Confirmed. The human takes responsibility; significant AI use must be disclosed; the example trailer names a tool only |
| `bin/scons-man-to-ai.py` builds an agent-oriented manual from the DocBook sources | `ls`, header | Confirmed as present; output not inspected |
| `README-SF.rst` describes `bootstrap.py`, which no longer exists | `ls`, `grep` | Confirmed |
| `README.rst` says 4.11.0 was the last release for Python 3.7 and 3.8; `CHANGES.txt` says 4.11.1 | `grep` | Confirmed |
| `CONTRIBUTING.rst` copies a README line ("what you're looking at") | read | Confirmed. Minor |
| 188 authors; 47 of the last 50 merges by William Deegan | `git log`, GitHub API | Confirmed, and 96 of the last 100 merged pull requests were merged by `bdbaddog` |
| Decision authority: a small group | GitHub API | **Corrected:** two people co-manage on paper, but one merges nearly everything. Set to **one person** in practice |
| No security route | GitHub API | Confirmed gap. Private reporting is **off** |
| The study changed no files | `git status` | Confirmed |

**Standing:** illustration for the AI-contribution-policy entry (permitted
with disclosure) and for agent instructions (a guide plus a tool that makes
the manual agent-sized). Release practice (news fragments, one release
config file) repeats dateutil's. Held for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit, with the new answers-only
rule (no format leak this time). Status SUCCESS, no file changes. About 118,200 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | Co-managed by two named people under the SCons Foundation; design docs in `doc/design/`; no charter | Found as written. The files do not show that one of the two merges almost everything |
| 2. How a change gets accepted | Discuss first on Discord, the mailing list, or Discussions; branch, tests, sign-off, AI disclosure | Found |
| 3. Private security report | Not in the files | Correct gap |
| 4. Current and planned work | The unreleased 4.11.2 alpha from `ReleaseConfig`, with its changes from `RELEASE.txt`, `CHANGES.txt`, and news fragments | Found. Running release notes answer "now" |
| 5. What an agent reads first and must not do | `AGENTS.md`, the AI policy in `CONTRIBUTING.rst`, and the generated agent-sized manual | Found |

**O marks:** contribution, agent instructions, and continuation (running
release notes). Governance is found as written but understates practice.
