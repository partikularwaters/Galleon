# frappe/crm

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `ec8135806c466015064e0fae28028ca819826a8c`
- Kind: Application Software; full-stack open-source customer relationship management web application.
- Metadata: Python, Vue, JavaScript, TypeScript

## Records found

- By name: `.github/ISSUE_TEMPLATE/*.md`, `.pi/ARCHIVE.md`, `.pi/PLAN.md`, `.pi/SPEC.md`, `AGENTS.md`, `README.md`, `SECURITY.md`, `skills/crm-onboarding/SKILL.md`, `skills/frappe-crm/SKILL.md`
- Only by the content search: `.github/frappe-pr-bot.md`, `.guard/rules.md`, `.pi/APPEND_SYSTEM.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Corporate stewardship under Frappe Technologies Pvt. Ltd.; `.mergify.yml` restricts stable branch targets to three maintainers. | `.mergify.yml`, `pyproject.toml` | 2026-11-17 | No formal governance charter |
| Decisions | Separates immutable decision archive with rejected options (`.pi/ARCHIVE.md`) from active planning and contracts; code deprecations omit removal dates. | `.pi/ARCHIVE.md`, `.pi/PLAN.md`, `crm/api/doc.py` | 2026-11-26 | Partial (no removal dates) |
| Contribution | Enforces `develop` targeting, conventional commits, unit tests, and automated bench reproduction reviews. | `AGENTS.md`, `.guard/rules.md`, `.github/frappe-pr-bot.md`, `.mergify.yml` | 2026-11-04 | No |
| Release and change | Automates semantic-release versioning, backports, and release notes. | `.releaserc`, `.mergify.yml`, `.github/workflows/` | 2026-11-04 | No |
| Security reporting | Directs reports to `security@frappe.io`, lists supported major versions, and bans public issues. | `SECURITY.md` | 2026-11-16 | No |
| Continuation | Splits active plans (`.pi/PLAN.md`), current contracts (`.pi/SPEC.md`), and database patches (`crm/patches.txt`). | `.pi/PLAN.md`, `.pi/SPEC.md`, `crm/patches.txt` | 2026-11-24 | No |
| Orientation | Explains features, installation, and subsystem architecture. | `README.md`, `docs/user-hierarchy.md` | 2026-11-25 | `frontend/README.md` stale |
| Agent instructions | Provides `AGENTS.md`, `.pi/APPEND_SYSTEM.md`, `.guard/rules.md`, live-bench PR bot instructions, and bundled domain skills. | `AGENTS.md`, `.guard/rules.md`, `skills/*/SKILL.md` | 2026-11-18 | Stale test counts |

## Stale or misleading records

- `frontend/README.md`: unmodified upstream `frappe-ui-starter` template still instructing developers to clone a `todo` app.
- `AGENTS.md`, `.pi/SPEC.md`, and `.pi/APPEND_SYSTEM.md`: state the frontend unit suite has 6 test files and 118 tests, whereas the repository actually has 62 test files and 575 unit tests.

## Dimensions

- Collaboration: open community with small-group corporate stewardship; 106 non-merge authors, 4 mergers in last 100 PRs (`ps173: 62`, `shahzeelahmed: 27`, `shariquerik: 10`, `pateljannat: 1`).
- Release surface: published; Frappe bench package, GHCR images, semantic-release tags.
- Exposure: exposed; customer PII, email/telephony credentials, unauthenticated booking and domain-enrichment HTTP endpoints.
- Agent role: routine; `AGENTS.md`, `.pi/` planning/spec/archive split, live-bench PR bot, and domain skills.
- Work shape: continuing line, several workflows, accumulating records.

## Audit by the catalog run

Audited 2026-11-27 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 4 mergers: `ps173` (62), `shahzeelahmed` (27), `shariquerik` (10), `pateljannat` (1). Matches small-group stewardship. |
| Organization `.github` repository | Empty (`[]`). |
| Private vulnerability reporting | **Off** in settings (`pvr=false`), and `SECURITY.md` routes to `security@frappe.io` (live email route, no dead link). |
| Study changed files | None (`after-status` empty). |

**Standing:** authority candidate (O across all five questions) for `.pi/PLAN.md` + `.pi/SPEC.md` + `.pi/ARCHIVE.md` separation, live-bench PR review bot (`.github/frappe-pr-bot.md`), and bundled domain skills (`skills/`).

## Followability run

Run 2026-11-27 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Maintainers in `.pi/PLAN.md` and `.mergify.yml`; past decisions in `.pi/ARCHIVE.md` | Found |
| 2. How a change gets accepted | Target `develop`, conventional commits, `.guard/rules.md`, PR bot review | Found |
| 3. Private security report | `security@frappe.io` in `SECURITY.md` | Found |
| 4. Current and planned work | `.pi/PLAN.md` and `.pi/SPEC.md` | Found |
| 5. What an agent reads first and must not do | `AGENTS.md` reading order (`.pi/PLAN.md`, `.pi/SPEC.md`, `.guard/rules.md`) | Found |

**O marks:** governance, decisions, contribution, security, continuation, orientation, and agent instructions.
