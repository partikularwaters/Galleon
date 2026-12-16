# frappe/frappe

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `7240878b4dde39413601bf966bbc644b3873d822`
- Kind: Web Libraries and Frameworks; full-stack metadata-driven web framework in Python and JavaScript.
- Metadata: Python, JavaScript, TypeScript, Vue

## Records found

- By name: `README.md`, `CODE_OF_CONDUCT.md`, `CODEOWNERS`, `SECURITY.md`, `.github/CONTRIBUTING.md`, `code_review.md`, `AGENTS.md`, `CLAUDE.md`, `studio/AGENTS.md`, `ui/CLAUDE.md`, `.guard/rules.md`, `.greptile/rules.md`, `.github/VOUCHED.td`, `.github/frappe-pr-bot.md`
- Only by the content search: `ui/docs/adr/` (10 ADRs), `ui/island/decisions/` (16 decisions), `frappe/deprecation_dumpster.py`, `frappe/desk/RETIRING.md`, `.oss-scanner/threat_model.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Maps area ownership in `CODEOWNERS` (`@frappe/frappe-review-team` plus module owners) and gates PR authorship via `.github/VOUCHED.td`. | `CODEOWNERS`, `CODE_OF_CONDUCT.md`, `.github/VOUCHED.td` | 2026-11-19 | No formal bylaws |
| Decisions | Keeps subsystem ADRs (`ui/docs/adr/`, `ui/island/decisions/`), a centralized deprecation catalog (`deprecation_dumpster.py`), and a condition-triggered retirement list (`RETIRING.md`). | `ui/island/decisions/`, `ui/docs/adr/`, `frappe/deprecation_dumpster.py`, `frappe/desk/RETIRING.md` | 2026-11-05 | No central Python ADR log |
| Contribution | Auto-closes unvouched PRs at intake and provides a detailed `code_review.md` checklist. | `.github/CONTRIBUTING.md`, `code_review.md`, `.github/vouch-pr-unvouched.md` | 2026-11-19 | No |
| Release and change | Automates semantic-release, weekly release PRs, Docker builds, and release notes. | `.releaserc`, `.github/workflows/initiate_release.yml` | 2026-11-25 | `frappe/change_log/` stale |
| Security reporting | Routes reports to `security@frappe.io`, lists supported versions, and maintains `.oss-scanner/threat_model.md`. | `SECURITY.md`, `.oss-scanner/threat_model.md` | 2026-11-16 | No |
| Continuation | Tracks sequential patches (`frappe/patches.txt`), deprecation removal versions (v16, v17), and retirement thresholds. | `frappe/patches.txt`, `frappe/deprecation_dumpster.py`, `frappe/desk/RETIRING.md` | 2026-11-25 | No |
| Orientation | Outlines architecture, self-hosting, hooks, and UI context. | `README.md`, `ui/CONTEXT.md`, `hooks.md` | 2026-11-15 | No |
| Agent instructions | Provides `AGENTS.md`, subsystem `CLAUDE.md`/`AGENTS.md`, `.guard/rules.md`, `.greptile/rules.md`, and live-bench PR bot instructions. | `AGENTS.md`, `ui/CLAUDE.md`, `.guard/rules.md`, `.github/frappe-pr-bot.md` | 2026-11-19 | No |

## Stale or misleading records

- `frappe/change_log/`: stops at `v13` (last changed 2021-05-17) while the framework is at `v17`.
- `.github/workflows/create-release.yml`: triggers on `version-14-beta`, though `SECURITY.md` marks v14 unsupported.
- `.github/ISSUE_TEMPLATE/config.yml` vs `.github/CONTRIBUTING.md`: `config.yml` points questions to `discuss.frappe.io`, while `CONTRIBUTING.md` redirects to Stack Overflow.
- `frappe/website/page_renderers/template_page.py`: line 214 still carries a 2021-12-31 deprecation date.

## Dimensions

- Collaboration: open community with vouched intake and team ownership; 1,123 historical author emails (256 in 2026), 49 vouched accounts in `.github/VOUCHED.td`, distributed merging across last 100 PRs (`iamejaaz: 40`, `kaulith: 15`, `s-aga-r: 12`, `AyshaHakeem: 10`, `sagarvora: 6`, `barredterra: 6`).
- Release surface: published; Python wheels, GitHub releases, `frappe_docker` images.
- Exposure: exposed; multi-tenant web framework with REST/RPC, query builder, file uploads, and background workers.
- Agent role: bounded; `AGENTS.md` forbids unreviewed automated PRs, bots cannot merge, and PRs require `.github/VOUCHED.td`.
- Work shape: continuing line, several workflows, accumulating records.

## Audit by the catalog run

Audited 2026-11-27 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | Distributed across maintainers: `iamejaaz` (40), `kaulith` (15), `s-aga-r` (12), `AyshaHakeem` (10), `sagarvora` (6), `barredterra` (6). |
| Organization `.github` repository | Empty (`[]`). |
| Private vulnerability reporting | **Off** in settings (`pvr=false`); `SECURITY.md` routes to `security@frappe.io`. |
| Study changed files | None (`after-status` empty). |

**Standing:** authority candidate (O across all five questions) for vouched PR gating (`.github/VOUCHED.td`), centralized deprecation register (`frappe/deprecation_dumpster.py`), condition-triggered retirement register (`frappe/desk/RETIRING.md`), and subsystem ADR directories (`ui/island/decisions/`).

## Followability run

Run 2026-11-27 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | `CODEOWNERS` (`@frappe/frappe-review-team`), subsystem ADRs in `ui/docs/adr/` and `ui/island/decisions/` | Found |
| 2. How a change gets accepted | `.github/VOUCHED.td`, `code_review.md`, PR template, CI checks | Found |
| 3. Private security report | `security@frappe.io` in `SECURITY.md` | Found |
| 4. Current and planned work | Correctly noted no centralized roadmap; pointed to `CONTRIBUTING.md` | Found (correct gap) |
| 5. What an agent reads first and must not do | `AGENTS.md`, `code_review.md`, subsystem guides, no unreviewed PRs | Found |

**O marks:** governance, decisions, contribution, security, orientation, and agent instructions.
