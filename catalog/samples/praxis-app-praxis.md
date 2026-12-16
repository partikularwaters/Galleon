# praxis-app/praxis

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `6539684146d95ce5fc49eacabbcb068110e7c02e`
- Kind: Application Software; web-based collaborative decision-making and chat application with video calling support.
- Metadata: Rust, TypeScript

## Records found

- By name: `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `DEPLOY.md`, `README.md`, `SECURITY.md`, `docs/README.md`, `docs/deployment/deployment.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/bug_report.md`
- Only by the content search: `docs/project-proposals/praxis-chat-app-proposal.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Refers to "project maintainers" without naming individuals or defining a charter. | `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md` | 2026-09-22 | Yes |
| Decisions | Preserves the original V1 proposal as a historical baseline; no active ADRs or decision log. | `docs/project-proposals/praxis-chat-app-proposal.md`, `docs/README.md` | 2026-10-03 | Yes |
| Contribution | Guides contributors on issue selection, toolchain setup, 8 contribution tracks, tests, and PR steps. | `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md` | 2026-09-22 | No |
| Release and change | Details Docker Compose deployment and prebuilt artifact checksum checks; no changelog or release calendar. | `DEPLOY.md`, `docs/deployment/deployment.md` | 2026-09-21 | Yes |
| Security reporting | Directs reporters to GitHub private security advisories or email, reinforced by bug-template warnings. | `SECURITY.md`, `.github/ISSUE_TEMPLATE/bug_report.md` | 2026-09-22 | No |
| Continuation | Notes experimental status and planned CLI subcommands without an active roadmap. | `README.md`, `cli/README.md` | 2026-09-21 | Yes |
| Orientation | Introduces architecture, runtime dependencies, local startup, and doc indices. | `README.md`, `docs/README.md` | 2026-10-03 | No |
| Agent instructions | None. | None | None | Yes |

## Stale or misleading records

- `docs/project-proposals/praxis-chat-app-proposal.md`: describes an Express/Node/TypeORM backend and excludes video calling, while the actual codebase uses Rust (Axum/SeaORM) and includes LiveKit video calling. Marked in `docs/README.md` as intentionally preserved as written, but its architecture section is stale.

## Dimensions

- Collaboration: solo; 4 distinct authors in history, Forrest Wilkins authored 3,016 of 3,033 commits and merged all 100 of the last 100 pull requests.
- Release surface: deployed; Docker Compose deployment without package registry publishing.
- Exposure: exposed; multi-user auth, encrypted channel messages, WebSockets, and media uploads.
- Agent role: none.
- Work shape: continuing line.

## Audit by the catalog run

Audited 2026-11-26 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 100 of 100 merged by `forrestwilkins`. Confirms solo decision authority. |
| Organization `.github` repository | None (`404`). |
| Private vulnerability reporting | **On** in settings (`pvr=true`), matching `SECURITY.md`. |
| Study changed files | None (`after-status` empty). |

**Standing:** illustration for solo security reporting (`SECURITY.md` + bug template diversion + live PVR) and counter-example for preserved historical proposals drifting from actual architecture.

## Followability run

Run 2026-11-26 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | "Project maintainers" unnamed; only original proposal preserved, no ADRs | Found (correct gap on names) |
| 2. How a change gets accepted | `CONTRIBUTING.md`, PR template, tests, Code of Conduct | Found |
| 3. Private security report | GitHub security advisories link and email from `SECURITY.md` | Found |
| 4. Current and planned work | Correctly noted experimental status and absence of an active roadmap | Found (correct gap) |
| 5. What an agent reads first and must not do | Correctly reported no agent instruction files exist | Found (correct gap) |

**O marks:** contribution, security, and orientation.
