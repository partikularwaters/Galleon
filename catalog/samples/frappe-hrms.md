# frappe/hrms

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `b92a561758c1829e25191dee663891a669581212`
- Kind: Application Software; open-source Human Resource Management System and payroll web application on Frappe.
- Metadata: Python, JavaScript, TypeScript, Vue

## Records found

- By name: `CODE_OF_CONDUCT.md`, `README.md`, `SECURITY.md`, `.github/CODEOWNERS`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/*.yaml`
- Only by the content search: None

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Delegates subsystem review to 4 codeowners and restricts stable-branch PRs in `.mergify.yml` under Frappe Technologies Pvt. Ltd. | `CODE_OF_CONDUCT.md`, `.github/CODEOWNERS`, `.mergify.yml` | 2026-07-02 | No formal charter |
| Decisions | Records schema removals in migration patches; no ADRs or decision logs. | `hrms/patches/` | 2026-07-16 | Yes |
| Contribution | Enforces conventional commits, structured bug/feature forms (blank issues disabled), and automated `needs-tests` labeling. | `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/`, `.github/labeler.yml` | 2026-01-30 | Full guide hosted externally |
| Release and change | Schedules weekly Tuesday release PRs, automated backports, and semantic-release tagging. | `.github/workflows/initiate_release.yml`, `.mergify.yml`, `.releaserc` | 2026-10-22 | `.releaserc` stale on `version-14` |
| Security reporting | Directs reports to `security@frappe.io` and lists supported release series (`15.x`, `16.x`). | `SECURITY.md` | 2026-11-16 | `README.md` link disagrees |
| Continuation | Tracks maintenance branches and sequential database migrations (`hrms/patches.txt`); no roadmap. | `SECURITY.md`, `.mergify.yml`, `hrms/patches.txt` | 2026-11-16 | Yes (no roadmap) |
| Orientation | Summarizes modules and Docker/local setup; full docs external. | `README.md` | 2026-01-30 | `TRADEMARK_POLICY.md` missing |
| Agent instructions | None. | None | None | Yes |

## Stale or misleading records

- `README.md`: links to nonexistent `TRADEMARK_POLICY.md` and points security reports to `https://erpnext.com/security`, disagreeing with `SECURITY.md` (`security@frappe.io`).
- `.releaserc` and `.github/workflows/on_release.yml`: configured for `version-14`, which `SECURITY.md` marks as unsupported while `hrms/__init__.py` is at `17.0.0-dev`.
- `.mergify.yml`: still requires `status-success=Sider`, which is no longer configured in any workflow.
- `hrms/hr/README.md`: still lists Payroll under `hr`, though Payroll moved to `hrms/payroll/`.

## Dimensions

- Collaboration: open community with corporate core team; 332 non-merge authors, 4 codeowners, 6 mergers in last 100 PRs (`asmitahase: 57`, `iamkhanraheel: 22`, `deepeshgarg007: 16`, `mergify: 2`, `diptanilsaha: 2`, `ankush: 1`).
- Release surface: published; Python package, GHCR images, semantic-release tags.
- Exposure: exposed; employee PII, payroll, bank details, tax calculations, OAuth endpoints.
- Agent role: none.
- Work shape: continuing line, several workflows, accumulating records.

## Audit by the catalog run

Audited 2026-11-27 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 6 mergers: `asmitahase` (57), `iamkhanraheel` (22), `deepeshgarg007` (16), `mergify` (2), `diptanilsaha` (2), `ankush` (1). |
| Organization `.github` repository | Empty (`[]`). |
| Private vulnerability reporting | **Off** in settings (`pvr=false`); `SECURITY.md` routes to `security@frappe.io`. |
| Study changed files | None (`after-status` empty). |

**Standing:** illustration for automated test-gap labeling (`.github/labeler.yml`) and scheduled weekly release PRs (`.github/workflows/initiate_release.yml`); counter-example for stale automation config (`.mergify.yml` referencing removed `Sider` check and `.releaserc` stuck on `version-14`).

## Followability run

Run 2026-11-27 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Maintainers in `CODE_OF_CONDUCT.md`, `.github/CODEOWNERS`, `.mergify.yml` | Found |
| 2. How a change gets accepted | Target `develop`, PR template, pre-commit, conventional commits | Found |
| 3. Private security report | `security@frappe.io` in `SECURITY.md` | Found |
| 4. Current and planned work | Correctly reported no in-tree roadmap or backlog | Found (correct gap) |
| 5. What an agent reads first and must not do | PR template and pre-commit config (correctly noted no `AGENTS.md`) | Found (correct gap) |

**O marks:** governance, contribution, security, continuation (correct gap), and orientation.
