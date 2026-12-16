# project-copacetic/copacetic

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `40dc9b839e0c3fe057f4dd24ee78b0342d7bac7d`
- Kind: Software Tools; Go CLI for patching container image vulnerabilities with BuildKit.
- Metadata: Go 1.26.11

## Records found

- By name: `.github/copilot-instructions.md`, `.github/pull_request_template.md`, `ADOPTERS.md`, `AGENTS.md`, `CLAUDE.md`, `CODEOWNERS`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `CONTRIBUTOR_LADDER.md`, `GOVERNANCE.md`, `MAINTAINERS.md`, `README.md`, `REVIEWING.md`, `SECURITY.md`, `SUPPORT.md`
- Only by the content search: `website/docs/design.md`, `website/docs/maintainer-guidelines.md`, `website/docs/release.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes a CNCF-based Maintainer Council, contributor ladder with exit/demotion rules, lazy consensus, and voting thresholds (simple majority, 2/3 for charter). | `GOVERNANCE.md`, `MAINTAINERS.md`, `CONTRIBUTOR_LADDER.md`, `CODEOWNERS` | 2026-05-21 | Roster drift (`MAINTAINERS.md` vs `CODEOWNERS`) |
| Decisions | Defines lazy consensus and voting thresholds; documents architectural tradeoffs in `design.md`. | `GOVERNANCE.md`, `website/docs/design.md` | 2025-07-03 | No ADRs/RFCs |
| Contribution | Guides contributors on fork CI approval gates, DCO sign-offs, and separate reviewer checklists. | `CONTRIBUTING.md`, `REVIEWING.md`, `CODE_OF_CONDUCT.md` | 2026-11-26 | No |
| Release and change | Describes SemVer, quarterly cycles, and GoReleaser automation. | `website/docs/release.md`, `website/docs/maintainer-guidelines.md` | 2026-05-04 | `maintainer-guidelines.md` stale |
| Security reporting | Routes reports to GitHub Private Vulnerability Reporting and commits to closed triage meetings. | `SECURITY.md`, `GOVERNANCE.md` | 2025-05-29 | No SLA defined |
| Continuation | Defines current-minor patch support and points roadmap/milestones to GitHub milestones. | `website/docs/release.md`, `SUPPORT.md` | 2026-11-24 | No in-tree roadmap |
| Orientation | Introduces direct patching, quickstart, FAQs, and 8 adopters. | `README.md`, `website/docs/design.md`, `ADOPTERS.md` | 2026-11-26 | No |
| Agent instructions | Maintains `AGENTS.md` symlinked to `CLAUDE.md` and `.github/copilot-instructions.md` with minimal-diff and security invariants. | `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md` | 2026-05-22 | No |

## Stale or misleading records

- `website/docs/maintainer-guidelines.md`: claims `go-semantic-release` and `workflow_dispatch` are used, whereas `.github/workflows/release.yml` triggers on `v*` tags via GoReleaser.
- `MAINTAINERS.md` vs `CODEOWNERS`: `CODEOWNERS` adds `@omercnet` (2026-05-21), who is absent from `MAINTAINERS.md` (4 Microsoft maintainers, last updated 2025-07-14) and `CONTRIBUTOR_LADDER.md`.

## Dimensions

- Collaboration: small group (with CNCF multi-org charter); 63 human authors across 416 human commits; 4 listed maintainers in `MAINTAINERS.md` (all Microsoft), 4 active mergers in last 100 PRs (`omercnet: 53`, `robert-cronin: 33`, `ashnamehrotra: 9`, `sozercan: 5`).
- Release surface: published; GoReleaser binaries and GHCR container images.
- Exposure: exposed; parses untrusted container images/package metadata and runs privileged BuildKit mounts.
- Agent role: bounded; canonical `AGENTS.md` symlinked across three tools.
- Work shape: continuing line, several workflows, ordered pipeline.

## Audit by the catalog run

Audited 2026-11-26 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 4 mergers: `omercnet` (53), `robert-cronin` (33), `ashnamehrotra` (9), `sozercan` (5). Confirms active shared merging, and shows `omercnet` is active despite `MAINTAINERS.md` drift. |
| Organization `.github` repository | None (`404`). |
| Private vulnerability reporting | **On** in settings (`pvr=true`), matching `SECURITY.md`. |
| Study changed files | None (`after-status` empty). |

**Standing:** illustration for CNCF-style governance with exit/demotion rules (`CONTRIBUTOR_LADDER.md`), shared multi-merger practice (53/33/9/5), and 3-way symlinked `AGENTS.md`.

## Followability run

Run 2026-11-26 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Maintainer Council in `GOVERNANCE.md`, `MAINTAINERS.md`, `CODEOWNERS`, `design.md` | Found |
| 2. How a change gets accepted | `CONTRIBUTING.md`, `REVIEWING.md`, fork CI gate, DCO | Found |
| 3. Private security report | GitHub Private Vulnerability Reporting URL in `SECURITY.md` | Found |
| 4. Current and planned work | Correctly noted no in-tree roadmap; work tracked in GitHub milestones | Found (correct gap) |
| 5. What an agent reads first and must not do | `AGENTS.md`, security invariants, `make test`/`make lint` | Found |

**O marks:** governance, contribution, security, continuation (correct gap), orientation, and agent instructions.
