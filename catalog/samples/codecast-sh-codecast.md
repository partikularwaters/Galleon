# codecast-sh/codecast

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `e9736827c13ee75b742b9a7e3a1dab6c42784922`
- Kind: Application Software; multi-tier workspace application combining web, desktop, mobile, and CLI clients for coordinating human teams and AI coding agents.
- Metadata: TypeScript, JavaScript, Python, Shell

## Records found

- By name: `AGENTS.md`, `CHANGELOG.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `QUARANTINE.md`, `README.md`, `docs/README.md`, `docs/RELEASING-MOBILE.md`, `docs/archive/README.md`, `docs/archive/plans-roadmap.md`, `plans/README.md`, `plans/security-dependency-triage.md`, `plans/security-entrypoint-inventory.md`
- Only by the content search: `docs/architecture/decisions-as-documents.md`, `docs/brand/facts.md`, `docs/principles.md`, `packages/convex/convex/schema.ts`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes operating conventions and founder decision authority (Ashot Petrosian) without a formal committee or charter. | `AGENTS.md`, `docs/brand/facts.md` | 2026-11-25 | Yes |
| Decisions | Records architectural specifications, decision models, empirical engineering principles, and source-level deprecation timelines. | `docs/architecture/decisions-as-documents.md`, `docs/principles.md`, `packages/convex/convex/schema.ts` | 2026-11-25 | No |
| Contribution | Defines environment prerequisites, monorepo architecture, coding constraints, and Conventional Commits. | `CONTRIBUTING.md` | 2026-11-25 | No |
| Release and change | Details mobile TestFlight releases, GitHub Actions signed CLI releases, Convex deploy gates, and a changelog. | `docs/RELEASING-MOBILE.md`, `CHANGELOG.md`, `AGENTS.md` | 2026-11-25 | No (changelog stale) |
| Security reporting | Tracks entrypoint authorization inventories and dependency triage, with no root `SECURITY.md` file; the email route (`security@codecast.sh`) lives in web app TSX. | `plans/README.md`, `plans/security-entrypoint-inventory.md`, `plans/security-dependency-triage.md` | 2026-11-10 | Yes |
| Continuation | Enforces a 14-day CI guard on `QUARANTINE.md` for flaky tests, archives old roadmaps, and notes that day-to-day plans live in Codecast tasks rather than the repo. | `QUARANTINE.md`, `plans/README.md`, `docs/archive/plans-roadmap.md` | 2026-11-08 | No |
| Orientation | Provides architecture diagrams, quickstart setup, and navigation across docs. | `README.md`, `docs/README.md`, `docs/GETTING-STARTED.md` | 2026-11-25 | No |
| Agent instructions | Specifies strict operating rules for coding agents, workspace isolation, selective typecheck watchers, and pre-push deploy locks. | `AGENTS.md`, `packages/*/AGENTS.md` | 2026-11-25 | No |

## Stale or misleading records

- `CHANGELOG.md`: ends at `v1.1.143` (September 2026), while git tags reach `v1.1.290` (committed 2026-11-26), leaving over 140 releases unrecorded.
- `plans/security-dependency-triage.md`: all seven scheduled review deadlines (2026-10-15 and 2026-11-01) have passed without an updated triage audit.

## Dimensions

- Collaboration: small team; 13 authors in git history, 3 mergers in the last 100 pull requests (`JasonBenn: 55`, `ashot: 34`, `alexfgreen: 11`), founder Ashot Petrosian holds primary authority.
- Release surface: published; signed CLI binaries on npm/R2, iOS App Store/TestFlight, Electron desktop, and web.
- Exposure: exposed; multi-tenant collaboration system with 139 HTTP routes and 2,828 backend functions.
- Agent role: routine; 41,687 bytes of instructions in `AGENTS.md`, prompt evals, and principle mining from agent sessions.
- Work shape: continuing line, several workflows, accumulating records.

## Audit by the catalog run

Audited 2026-11-26 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 3 mergers: `JasonBenn` (55), `ashot` (34), `alexfgreen` (11). Confirms small-team collaboration. |
| Organization `.github` repository | Contains `profile` only; no inherited `SECURITY.md`. |
| Private vulnerability reporting | **On** in settings (`pvr=true`), undocumented in any `SECURITY.md`. |
| Study changed files | None (`after-status` empty). |

**Standing:** illustration for small-team decision records (`docs/architecture/decisions-as-documents.md`, `docs/principles.md`), CI-enforced continuation/quarantine (`QUARANTINE.md`), and security-route gap (route buried in web TSX rather than `SECURITY.md`).

## Followability run

Run 2026-11-26 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Founder Ashot Petrosian; proposals in `docs/proposals/`, architecture decisions in `docs/architecture/decisions-as-documents.md` | Found |
| 2. How a change gets accepted | `CONTRIBUTING.md`, `AGENTS.md`, Conventional Commits, selective checks | Found |
| 3. Private security report | Found `security@codecast.sh` by opening `packages/web/app/(marketing)/security/page.tsx` (no `SECURITY.md`) | Partial (buried in code; missed PVR setting) |
| 4. Current and planned work | Noted `plans/README.md` pointer to external Codecast plans and `CHANGELOG.md` (stale at `v1.1.143`) | Found (with stale changelog caveat) |
| 5. What an agent reads first and must not do | `AGENTS.md`, `CLAUDE.md`, package-level `AGENTS.md`, deploy locks | Found |

**O marks:** decisions, contribution, continuation, orientation, and agent instructions.
