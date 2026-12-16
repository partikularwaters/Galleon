# mitaku/andon

Drafted by: Antigravity (gemini-3.8-flash-high). Audited by: Antigravity (Gemini 4 Hydrogen).

- Commit: `c1603c49fe166240c6e728e9f68ba11839f22ef3`
- Kind: Software Tools; CLI and container infrastructure for operating an autonomous one-person software factory with AI coding agents.
- Metadata: Go

## Records found

- By name: `AGENTS.md`, `CHANGELOG.md`, `README.ja.md`, `README.md`, `REVIEW.md`, `SECURITY.md`, `docs/adr/README.md`, `docs/decisions.md`
- Only by the content search: `docs/adr/` (66 ADRs), `docs/decisions/` (151 one-file-per-decision logs), `docs/design.md`, `docs/operate.md`, `docs/vision.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes sole-owner authority over five non-delegable decision classes while scoping bounded delegation to autonomous agent roles. | `README.md`, `README.ja.md`, `docs/design.md` | 2026-11-26 | No |
| Decisions | Records choices in immutable, append-only one-file-per-decision logs (`docs/decisions/YYYY-MM-DD-*.md`) and numbered ADRs (`docs/adr/`), with superseded entries counter-referenced. | `docs/decisions.md`, `docs/decisions/`, `docs/adr/README.md`, `docs/adr/` | 2026-11-26 | No |
| Contribution | States clearly that the repository is a personal tool and does not accept outside pull requests. | `README.md`, `README.ja.md` | 2026-11-26 | No |
| Release and change | Details user-facing changes, breaking changes, and container upgrade steps. | `CHANGELOG.md`, `docs/operate.md` | 2026-11-26 | No |
| Security reporting | Directs reporters to GitHub Private Vulnerability Reporting, or an issue asking for a private channel if disabled. | `SECURITY.md` | 2026-11-21 | No |
| Continuation | Tracks unreleased in-flight work in `CHANGELOG.md` and backlog gaps in ADRs. | `CHANGELOG.md`, `docs/adr/0007-interim-gap-inventory.md` | 2026-11-26 | No |
| Orientation | Explains the factory architecture with diagrams, quickstart commands, and doc indices in English and Japanese (verified in CI). | `README.md`, `README.ja.md`, `docs/design.md` | 2026-11-26 | No |
| Agent instructions | Prescribes strict rules, test isolation sentinels, schema checks, commit metadata, and a two-brand independent review checklist. | `AGENTS.md`, `REVIEW.md` | 2026-11-26 | No |

## Stale or misleading records

- `docs/vision.md` and inline tables in `docs/decisions.md` (§1–§22) are explicitly marked as frozen snapshots as of 2026-11-07, pointing readers to `docs/design.md`, `docs/decisions/`, and `docs/adr/`.

## Dimensions

- Collaboration: solo; all 646 commits by a single owner (`mitaku` / Takumi MIURA), all 100 of the last 100 PRs merged by `mitaku`, outside PRs closed by policy.
- Release surface: published; 15 version tags (`v0.0.1` to `v0.0.15`) and container images on GHCR.
- Exposure: low; personal single-tenant local container environment.
- Agent role: routine; autonomous agents implement, review (two-brand cross-model reviews), and log decisions.
- Work shape: continuing line, ordered pipeline, accumulating records.

## Audit by the catalog run

Audited 2026-11-26 by Antigravity (Gemini 4 Hydrogen) against the pinned commit and the GitHub API.

| Check | Result |
| --- | --- |
| Merge record (last 100 PRs) | 100 of 100 merged by `mitaku`. Confirms solo operation. |
| Organization `.github` repository | None (`404`). |
| Private vulnerability reporting | **On** in settings (`pvr=true`), matching `SECURITY.md`. |
| Study changed files | None (`after-status` empty). |

**Standing:** authority candidate (O across all applicable layers) for solo/agent-heavy decision logging (one-file-per-decision `docs/decisions/YYYY-MM-DD-*.md` to avoid merge conflicts), `[Unreleased]` continuation in `CHANGELOG.md`, and two-brand agent review rules.

## Followability run

Run 2026-11-26 with Antigravity (`gemini-3.8-flash-high`) at the pinned commit. Status SUCCESS, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Owner holds five non-delegable classes; Chief Engineer/Staff/Gate scoped; decisions in `docs/adr/` and `docs/decisions/` | Found |
| 2. How a change gets accepted | Correctly noted outside PRs are not accepted (`README.md`) | Found |
| 3. Private security report | GitHub Private Vulnerability Reporting in `SECURITY.md` | Found |
| 4. Current and planned work | Unreleased changes in `CHANGELOG.md` and backlog gaps | Found |
| 5. What an agent reads first and must not do | `AGENTS.md`, `REVIEW.md`, test isolation, commit tagging | Found |

**O marks:** governance, decisions, contribution (closed-PR policy), security, continuation, orientation, and agent instructions.
