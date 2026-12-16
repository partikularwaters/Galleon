# chaos-mesh/chaos-mesh

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `394c75611132fdcf1c68a88bd35963d2dfe92b89`
- Kind: System Software; cloud-native fault injection and chaos engineering platform for Kubernetes and Linux hosts.
- Metadata: Go, TypeScript, Shell, C

## Records found

- By name: `.github/pull_request_template.md`, `ADOPTERS.md`, `AGENTS.md`, `CHANGELOG.md`, `CLAUDE.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `MAINTAINERS.md`, `README.md`, `ROADMAP.md`, `SECURITY.md`
- Only by the content search: `controllers/README.md`, `controllers/common/desiredphase/README.md`, `controllers/common/pipeline/README.md`, `workflow/docs/design.md`, `workflow/docs/why-do-we-not-use-argo.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Defines Contributor/Member/Committer/Maintainer ladder, 6-month inactivity offboarding, 2 approvals to merge, and 2/3 maintainer supermajority for governance/RFCs. | `GOVERNANCE.md`, `MAINTAINERS.md`, `CODE_OF_CONDUCT.md` | 2026-11-20 | Active list unpruned |
| Decisions | Mandates an external RFC repository (`chaos-mesh/rfcs`) for major changes; keeps subsystem design notes in-tree. | `GOVERNANCE.md`, `workflow/docs/why-do-we-not-use-argo.md`, `controllers/README.md` | 2026-11-20 | RFCs live externally |
| Contribution | Guides contributors on forks, DCO, Conventional Commits, narrow Ginkgo tests, and required changelog updates. | `CONTRIBUTING.md`, `.github/pull_request_template.md` | 2026-11-20 | No |
| Release and change | Uses Keep a Changelog (`CHANGELOG.md`) enforced by CI (`must_update_changelog.yml`) and cherry-pick checkboxes. | `CHANGELOG.md`, `.github/pull_request_template.md` | 2026-11-26 | No |
| Security reporting | Routes reports to `chaos-mesh-security@lists.cncf.io` and uses temporary private forks for fixes across 2 minor versions. | `SECURITY.md`, `security-insights.yml` | 2026-11-20 | No |
| Continuation | Tracks active unreleased work in `CHANGELOG.md` and medium-term items in `ROADMAP.md` (partially stale). | `ROADMAP.md`, `CHANGELOG.md` | 2026-11-26 | `ROADMAP.md` stale |
| Orientation | Explains architecture, Killercoda sandbox, community calls, and 16 adopters + 3 cloud vendors in `ADOPTERS.md`. | `README.md`, `ADOPTERS.md` | 2026-11-20 | No |
| Agent instructions | Provides `CLAUDE.md` (symlinked by `AGENTS.md`) and `.github/workflows/claude.yml` for `@claude` mentions. | `CLAUDE.md`, `AGENTS.md`, `.github/workflows/claude.yml` | 2026-11-08 | No |

## Stale or misleading records

- `MAINTAINERS.md`: lists 5 active maintainers, but 3 PingCAP maintainers last committed in 2022, 2024, and 2025 despite `GOVERNANCE.md`'s 6-month inactivity rule; `security-insights.yml` lists only 2 active admins (`g1eny0ung` and `STRRL`).
- `ROADMAP.md`: lists OIDC dashboard auth as open even though PR 4427 shipped it in `CHANGELOG.md`, and keeps cancelled v2.0 items unchecked under Medium term.
- `CHANGELOG.md`: lists `Remove install.sh` under `### Deprecated` even though `install.sh` is already deleted.

## Dimensions

- Collaboration: multi-organization (by charter and adopters; 253 commit authors, 16 end-user orgs, 3 cloud vendors); in practice, `g1eny0ung` merged 97 of the last 100 pull requests and `STRRL` merged 3.
- Release surface: published; Helm charts, container images, 4 Go modules, GitHub releases.
- Exposure: exposed; privileged DaemonSet mounting host container sockets, `tc`, `iptables`, `ptrace`.
- Agent role: routine; `CLAUDE.md`/`AGENTS.md` + automated `@claude` GitHub Action.
- Work shape: accumulating records, ordered pipeline, several workflows.

## Audit by the catalog run

Audited 2026-11-26 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 2 mergers: `g1eny0ung` (97), `STRRL` (3). Shows heavy concentration despite multi-org CNCF governance. |
| Organization `.github` repository | Contains `profile`, `README.md`, `.editorconfig`, `.gitignore`; no inherited `SECURITY.md`. |
| Private vulnerability reporting | **On** in settings (`pvr=true`); `SECURITY.md` routes to `chaos-mesh-security@lists.cncf.io`. |
| Study changed files | None (`after-status` empty). |

**Standing:** illustration for CNCF governance with external RFCs (`chaos-mesh/rfcs`), CI-enforced `CHANGELOG.md`, and `@claude` agent workflow; counter-example for unpruned `MAINTAINERS.md` rosters and stale `ROADMAP.md` checkboxes.

## Followability run

Run 2026-11-26 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | `GOVERNANCE.md`, `MAINTAINERS.md` (repeated unpruned 5-maintainer list), external `chaos-mesh/rfcs` | Found as written |
| 2. How a change gets accepted | `CONTRIBUTING.md`, 2 approvals, DCO, changelog check | Found |
| 3. Private security report | `chaos-mesh-security@lists.cncf.io` and private fork disclosure in `SECURITY.md` | Found |
| 4. Current and planned work | Active `[Unreleased]` in `CHANGELOG.md` + `ROADMAP.md` (passed on stale roadmap items) | Partial (repeated stale `ROADMAP.md`) |
| 5. What an agent reads first and must not do | `AGENTS.md`/`CLAUDE.md`, `controllers/README.md`, narrow Ginkgo tests | Found |

**O marks:** governance (as written), decisions, contribution, security, orientation, and agent instructions.
