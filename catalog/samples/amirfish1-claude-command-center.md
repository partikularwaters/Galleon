# amirfish1/claude-command-center

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `d1aa20198376d81d1e11ea81e40ce2edc906bbe3`
- Kind: Application Software; local web server and desktop dashboard for orchestrating coding agent sessions and on-call tickets.
- Metadata: Python, JavaScript, HTML, Swift, Shell

## Records found

- By name: `.github/PULL_REQUEST_TEMPLATE.md`, `AGENTS.md`, `CHANGELOG.md`, `changelog.d/README.md`, `CLA.md`, `CLAUDE.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `docs/agent-rules.md`, `docs/RELEASING.md`, `docs/roadmap.md`, `README.md`, `SECURITY.md`
- Only by the content search: `.claude/rules/restart-matrix.md`, `.claude/commands/lean-commit.md`, `docs/community.md`, `docs/linux-support-plan.md`, `docs/watchtower-migration-state.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes single-maintainer stewardship (`@amirfish1`) with non-binding community votes. | `CONTRIBUTING.md`, `CLA.md`, `docs/community.md`, `docs/roadmap.md` | 2026-11-06 | No |
| Decisions | Records accepted/rejected capabilities and platform boundaries in `docs/roadmap.md` and `docs/linux-support-plan.md`, plus code-level deprecations without dates. | `docs/roadmap.md`, `docs/linux-support-plan.md`, `server.py` | 2026-11-25 | Partial |
| Contribution | Guides newcomers on setup, CLA, PRs, and zero-dependency rules. | `CONTRIBUTING.md`, `CLA.md`, `.github/PULL_REQUEST_TEMPLATE.md` | 2026-11-06 | Contradiction on changelog |
| Release and change | Uses SemVer and `changelog.d/` fragments to avoid concurrent agent edit conflicts, plus macOS Sparkle notarization. | `CHANGELOG.md`, `changelog.d/README.md`, `docs/RELEASING.md` | 2026-11-25 | No |
| Security reporting | Explains the local loopback + on-call threat model, but directs reporters to `LICENSE` for the contact handle, where none exists. | `SECURITY.md`, `LICENSE` | 2026-11-23 | Yes (**dead route**) |
| Continuation | Uses `docs/roadmap.md` (stale since 2026-05-19) and `changelog.d/` fragments; active plans live in a private repo. | `docs/roadmap.md`, `changelog.d/README.md` | 2026-11-21 | Yes |
| Orientation | Introduces capabilities, quickstart, channels, and architecture. | `README.md`, `docs/architecture.md` | 2026-11-26 | No |
| Agent instructions | Prescribes strict verification-first rules, path-by-path staging (`lean-commit`), and restart matrices. | `AGENTS.md`, `CLAUDE.md`, `docs/agent-rules.md`, `.claude/rules/` | 2026-11-22 | No |

## Stale or misleading records

- `SECURITY.md` line 93: directs vulnerability reporters to check `LICENSE` for the contact handle, but `LICENSE` contains only a copyright notice with no email or handle, and GitHub private vulnerability reporting is **off** (`pvr=false`), leaving a dead route.
- `docs/roadmap.md`: last updated 2026-05-19; items listed as in-progress have already shipped, yet the reader reported them as current work.
- `.github/PULL_REQUEST_TEMPLATE.md` vs `changelog.d/README.md`: the PR template asks contributors to edit `CHANGELOG.md` directly, contradicting `changelog.d/README.md`, `AGENTS.md`, and `CLAUDE.md`.
- `CONTRIBUTING.md`: lists `server.py` as ~3,800 lines when it is 54,282 lines, and states Linux is out of scope despite `docs/linux-support-plan.md`.

## Dimensions

- Collaboration: solo; 12 authors in git log, Amir Fish authored 7,939 of 8,428 commits and merged 100 of the last 100 pull requests.
- Release surface: published; signed macOS DMG via Sparkle, Homebrew tap, curl installer.
- Exposure: exposed; On-call module ingests untrusted external webhooks/emails and feeds them to local agents.
- Agent role: routine; 1,634 commits from `Amir Fish (watchtower)` and extensive `.claude/` rules.
- Work shape: continuing line, several workflows, ordered pipeline, accumulating records.

## Audit by the catalog run

Audited 2026-11-26 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 100 of 100 merged by `amirfish1`. Confirms solo decision authority. |
| Organization `.github` repository | None (`404`). |
| Private vulnerability reporting | **Off** in settings (`pvr=false`), and `SECURITY.md` points to `LICENSE` which has no contact handle (dead route). |
| Study changed files | None (`after-status` empty). |

**Standing:** counter-example for dead security routes (`SECURITY.md` -> `LICENSE` with no handle and `pvr=false`) and stale roadmaps (`docs/roadmap.md` from May 2026); illustration for conflict-free `changelog.d/` fragments for concurrent agents.

## Followability run

Run 2026-11-26 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Sole maintainer Amir Fish (`@amirfish1`), non-binding community votes | Found |
| 2. How a change gets accepted | `CONTRIBUTING.md`, CLA, PR template | Found (repeated PR template vs `changelog.d/` contradiction) |
| 3. Private security report | Passed on `SECURITY.md` instruction to check `LICENSE` for contact handle | **Misled** (dead route; `LICENSE` has no handle and PVR is off) |
| 4. Current and planned work | Reported `docs/roadmap.md` items as in-progress | **Misled** (roadmap stale since May 2026) |
| 5. What an agent reads first and must not do | `AGENTS.md`, `CLAUDE.md`, `docs/agent-rules.md`, `lean-commit`, restart matrix | Found |

**O marks:** governance, contribution, orientation, and agent instructions (failed security and continuation).
