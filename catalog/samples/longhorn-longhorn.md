# longhorn/longhorn

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `0321ced5c16eeace7babad218efaca7a98ef5d0d`
- Kind: System Software; distributed block storage system for Kubernetes (umbrella repository).
- Metadata: YAML, Shell, Python (component implementations in external Go repositories)

## Records found

- By name: `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/*.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/mergify.yml`, `ADOPTERS.md`, `CHANGELOG/CHANGELOG-*.md` (36 files), `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `MAINTAINERS`, `README.md`, `SECURITY.md`, `support-versions.txt`
- Only by the content search: `enhancements/YYYYMMDD-template.md` (and 106 proposals in `enhancements/`), `chart/README.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Mandates consensus, maintainer voting, and vendor neutrality across 10 maintainers from 4 organizations (7 SUSE, 1 ByteDance, 1 Naver, 1 yasker.org). | `GOVERNANCE.md`, `MAINTAINERS`, `.github/CODEOWNERS` | 2026-09-16 | Roster pointer mismatch (`OWNERS.md` missing) |
| Decisions | Governs major changes via Longhorn Enhancement Proposals (LEPs) in `enhancements/` (106 proposals) and records CRD deprecations without removal versions. | `enhancements/`, `chart/templates/crds.yaml` | 2026-11-24 | No |
| Contribution | Requires umbrella issues first, Conventional Commits, DCO sign-offs, and a stale-PR adoption workflow preserving original author credit. | `CONTRIBUTING.md`, `.github/PULL_REQUEST_TEMPLATE.md` | 2026-08-19 | No |
| Release and change | Splits Release Captain and QA Captain duties, enforces a 1–2 week feedback window before marking releases stable, and uses Mergify with 2 approvals. | `.github/ISSUE_TEMPLATE/release.md`, `.github/mergify.yml`, `CHANGELOG/` | 2026-11-06 | No |
| Security reporting | Directs reports to private email, requires a working PoC exploit to filter AI noise, and mandates disclosing AI tool and model usage. | `SECURITY.md`, `.github/ISSUE_TEMPLATE/fix-cve-issues-for-release.md` | 2026-06-18 | No |
| Continuation | Defines 1-year support terms, tracks stable lines in `support-versions.txt`, and lists 6 adopters in `ADOPTERS.md`. | `README.md`, `support-versions.txt`, `ADOPTERS.md` | 2026-11-20 | `support-versions.txt` lags `README.md` |
| Orientation | Maps 7 component repositories under the umbrella and links to sizing/docs. | `README.md`, `CONTRIBUTING.md` | 2026-11-26 | No |
| Agent instructions | No `AGENTS.md`, though `SECURITY.md` regulates AI reports, `.github/mergify.yml` bounds bots, and `copilot-swe-agent[bot]` has 11 co-authored commits. | `SECURITY.md`, `.github/mergify.yml` | 2026-04-27 | Yes |

## Stale or misleading records

- `GOVERNANCE.md` (lines 39, 67): points to `OWNERS.md`, which does not exist; the roster is in `MAINTAINERS`.
- `.github/CODEOWNERS`: assigns all paths to `@longhorn/dev` despite `GOVERNANCE.md` describing area-specific reviewers.
- `support-versions.txt`: lists `v1.11.3` and `v1.12.2`, while `README.md` lists `1.13*` and `1.12*` as active.

## Dimensions

- Collaboration: multi-organization; 181 authors on HEAD, 10 maintainers across 4 organizations (SUSE, ByteDance, Naver, yasker.org), vendor neutrality policy in `GOVERNANCE.md`; in practice, `derekbit` (SUSE) merged 89 of the last 100 PRs.
- Release surface: published; Helm charts, container images, GitHub tarballs.
- Exposure: exposed; privileged Kubernetes DaemonSets, raw disk/host mounts, NFS/gRPC sync.
- Agent role: bounded; Mergify bot rules, 11 `copilot-swe-agent[bot]` commits with human co-authors, AI disclosure rule in `SECURITY.md`.
- Work shape: several workflows, accumulating records, continuing line.

## Audit by the catalog run

Audited 2026-11-26 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 4 mergers: `derekbit` (89), `c3y1huang` (9), `PhanLe1010` (1), `longhorn-github-bot` (1). One SUSE maintainer merges nearly everything despite 4-org governance. |
| Organization `.github` repository | Contains `LICENSE` only; no inherited `SECURITY.md`. |
| Private vulnerability reporting | **On** in settings (`pvr=true`); `SECURITY.md` routes to private email. |
| Study changed files | None (`after-status` empty). |

**Standing:** illustration for multi-organization governance (`GOVERNANCE.md` vendor neutrality + `MAINTAINERS` across 4 orgs, with the 89-of-100 merge caveat), enhancement-proposal decision registers (`enhancements/`), and AI-spam defense in security reporting (`SECURITY.md` PoC + AI tool/model disclosure).

## Followability run

Run 2026-11-26 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Consensus-based maintainers in `GOVERNANCE.md` and `MAINTAINERS` (noted `OWNERS.md` missing) | Found |
| 2. How a change gets accepted | Umbrella issue, DCO, Conventional Commits, 2 maintainer approvals via Mergify | Found |
| 3. Private security report | Private email in `SECURITY.md`, PoC requirement, AI disclosure | Found |
| 4. Current and planned work | `README.md`, `CHANGELOG-1.13.0.md`, `support-versions.txt` | Found |
| 5. What an agent reads first and must not do | Correctly noted no `AGENTS.md`, cited `CONTRIBUTING.md` and `SECURITY.md` AI rules | Found (correct gap) |

**O marks:** governance, decisions, contribution, release, security, continuation, and orientation.
