# Azure/azure-dev

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `5538bb9a91dbbacbc47a23b80f58c42790e23868`
- Kind: Software Tools; a developer command-line interface and accompanying extensions designed to model, provision, deploy, and monitor applications on Microsoft Azure.
- Metadata: Go (core CLI under `cli/azd/`), TypeScript and JavaScript (VS Code extension under `ext/vscode/`, automation scripts under `.github/scripts/`, and extension tooling under `.github/extensions/`).

## Records found

- By name: `.github/CODEOWNERS`, `AGENTS.md`, `CONTRIBUTING.md`, `README.md`, `SECURITY.md`, `SUPPORT.md`, `cli/azd/AGENTS.md`, `cli/azd/CHANGELOG.md`, `cli/azd/CONTRIBUTING.md`, `cli/azd/README.md`, `cli/azd/extensions/AGENTS.md`, `cli/shared/foundry/CHANGELOG.md`, `cli/shared/foundry/RELEASING.md`, `docs/guides/releasing-azd.md`, `ext/azuredevops/CHANGELOG.md`, `ext/azuredevops/CONTRIBUTING.md`, `ext/azuredevops/README.md`, `ext/vscode/AGENTS.md`, `ext/vscode/CHANGELOG.md`, `ext/vscode/CONTRIBUTING.md`, `ext/vscode/README.md`
- Only by the content search: `.github/instructions/documentation.instructions.md`, `.github/skills/azd-code-reviewer/SKILL.md`, `.github/skills/changelog-generation/SKILL.md`, `.github/skills/extension-user-contract-review/SKILL.md`, `cli/azd/docs/concurrency-model.md`, `cli/azd/docs/design/azd-update.md`, `cli/azd/docs/extensions/contract-versioning.md`, `cli/azd/docs/extensions/extension-telemetry.md`, `cli/azd/docs/style-guidelines/azd-style-guide.md`, `docs/architecture/adr-001-extension-telemetry-events.md`, `docs/architecture/adr-template.md`, `docs/concepts/feature-stages.md`, `docs/guides/release-canvas.md`, `docs/reference/feature-status.md`, `docs/specs/metrics-audit/audit-process.md`, `docs/specs/metrics-audit/feature-telemetry-matrix.md`, `docs/specs/metrics-audit/privacy-review-checklist.md`, `docs/specs/metrics-audit/telemetry-schema.md`, `NOTICE.txt`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes directory-level review ownership, repository management access, core maintainer privileges, and code of conduct contact channels. | `.github/CODEOWNERS`, `README.md`, `cli/azd/CONTRIBUTING.md` | 2026-11-23 | Yes; no independent governance charter or documented path for non-Microsoft contributors to obtain maintainer status exists in the repository. |
| Decisions | Defines the architecture decision record template, documents the extension telemetry architectural decision, and tracks feature maturity progression and deprecation milestones. | `docs/architecture/adr-template.md`, `docs/architecture/adr-001-extension-telemetry-events.md`, `docs/concepts/feature-stages.md`, `docs/reference/feature-status.md` | 2026-11-19 | Yes; ADR records are rarely created (only ADR-001 is present), with most technical choices recorded instead in issues, PR threads, and component design specs. |
| Contribution | Defines prerequisites, developer environment setup, build workflows, preflight quality gates, coverage requirements, and documentation sync expectations across the CLI and extensions. | `CONTRIBUTING.md`, `cli/azd/CONTRIBUTING.md`, `ext/vscode/CONTRIBUTING.md`, `ext/azuredevops/CONTRIBUTING.md`, `.github/instructions/documentation.instructions.md` | 2026-11-10 | No |
| Release and change | Outlines end-to-end procedures for tagging Go modules, building distribution packages, executing signing workflows, tracking publication across package managers, and managing post-release version bumps. | `docs/guides/releasing-azd.md`, `docs/guides/release-canvas.md`, `cli/shared/foundry/RELEASING.md`, `cli/azd/CHANGELOG.md`, `cli/version.txt` | 2026-11-19 | Yes; live Azure DevOps release pipeline definitions and private release tracking issues in `Azure/azure-dev-pr` reside outside this repository. |
| Security reporting | Channels vulnerability disclosures exclusively to the Microsoft Security Response Center and encrypted email, while defining privacy checklists to avoid customer content collection. | `SECURITY.md`, `docs/specs/metrics-audit/privacy-review-checklist.md` | 2026-11-03 | Yes; repository security advisory settings and GitHub Private Vulnerability Reporting status cannot be inspected from a local checkout alone. |
| Continuation | Records unreleased changelog items, tracks future feature graduation milestones, and details deprecation notices for CLI commands and extension gRPC protocols. | `cli/azd/CHANGELOG.md`, `docs/reference/feature-status.md`, `SUPPORT.md` | 2026-11-19 | Yes; no public roadmap document or long-range feature backlog is committed in the repository files. |
| Orientation | Introduces product architecture, binary download channels, installation across platforms, troubleshooting workflows, and documentation directory layout. | `README.md`, `SUPPORT.md`, `docs/README.md`, `docs/concepts/feature-stages.md` | 2026-11-06 | No |
| Agent instructions | Directs AI agents across repository tiers, enforcing privacy invariants, toolchain preflight execution, Go 1.26 idioms, mandatory extension PR contract reviews, and documentation maintenance. | `AGENTS.md`, `cli/azd/AGENTS.md`, `cli/azd/extensions/AGENTS.md`, `ext/vscode/AGENTS.md`, `ext/vscode/.github/copilot-instructions.md`, `.github/instructions/documentation.instructions.md` | 2026-11-23 | No |

## Practices worth noting

1. Hierarchical, path-routed agent instructions (`AGENTS.md`, `cli/azd/AGENTS.md`, `cli/azd/extensions/AGENTS.md`, and `ext/vscode/AGENTS.md`). Instead of relying on a single top-level prompt, the repository establishes a central routing table that directs agents to subsystem-specific handbooks, coding constraints, and mandatory PR review skills based on the directories touched.
2. Production release incident runbooks with post-mortem logs (`docs/guides/releasing-azd.md`). Combines pipeline stage roadmaps with concrete historical incident records (such as expired tokens and duplicate packaging PR race conditions), documenting symptom matching, mitigations, and safe recovery procedures.
3. Bundled task orchestration through Mage (`cli/azd/CONTRIBUTING.md` and `cli/azd/AGENTS.md`). Declaring Mage as a dependency in `go.mod` enables contributors and agents to execute preflight checks, formatting, linting, copyright verification, and coverage checks via `go tool mage preflight` without requiring separate global binary installations.
4. Static source enforcement of telemetry schemas (`docs/architecture/adr-001-extension-telemetry-events.md` and `cli/azd/AGENTS.md`). All telemetry event names and attribute keys must be declared as exported Go constants with explicit data classifications and purpose metadata, backed by unit tests that fail if undeclared or raw attribute strings are used.
5. Standardized three-stage feature graduation gates (`docs/concepts/feature-stages.md` and `docs/reference/feature-status.md`). Clear criteria divide experimental capabilities across Alpha (flag-gated), Beta (default enabled but subject to changes), and Stable (strict backward compatibility guarantees), requiring formal cross-discipline reviews before advancement.

## Stale or misleading records

1. `cli/azd/CONTRIBUTING.md` specifies Go 1.26.1 as the prerequisite build version, whereas `cli/azd/go.mod` mandates `go 1.26.4` and `cli/azd/AGENTS.md` explicitly designates `cli/azd/go.mod` as the enforced single source of truth for Go toolchains.
2. `docs/reference/feature-status.md` states in lines 91 and 96 that structured service lifecycle messages target azd 1.39.0 and are not released yet; however, commit 4a8e00174 landed on 2026-11-19 after release 1.39.1 was cut on 2026-11-18, and `cli/version.txt` has already advanced to 1.40.0-beta.1.
3. `docs/guides/releasing-azd.md` notes in lines 170 to 176 that an `azd-release` skill is merely a proposed recommendation not implemented by that documentation change; however, `.github/extensions/azd-release/` and `docs/guides/release-canvas.md` implement and document the active release canvas extension.

## Dimensions

- Contribution breadth: many; 156 authors have contributed across 4,187 commits (`git log --format='%aN' | sort -u | wc -l` yielded 156; `git rev-list --count HEAD` yielded 4187).
- Decision authority: a small group; `.github/CODEOWNERS` assigns repository-wide ownership to the `@Azure/azure-dev-core` team and specific subsystems to four named Microsoft maintainers, while `cli/azd/CONTRIBUTING.md` specifies that the core azd team manages milestone prioritization and PR merging.
- Release surface: published; CLI binaries and MSI packages are distributed via GitHub releases, WinGet, Chocolatey, and Homebrew casks, and the VS Code extension is published to the Visual Studio Marketplace (`README.md`, `cli/installer/README.md`, and `docs/guides/releasing-azd.md`).
- Exposure: low; `azd` executes locally as a developer CLI tool under the developer's workstation privileges to provision resources in their own cloud accounts, rather than serving untrusted network traffic or persisting multi-tenant data.
- Agent role: routine; agents regularly participate in code creation, test execution, changelog generation, and PR reviews, with 13 commits authored or co-authored by Copilot in the last 500 commits (`git log --format='%aN' -n 500 | grep -c -i copilot` yielded 13), backed by custom skills under `.github/skills/`.
- Work shape: continuing line, ordered pipeline, and several workflows; maintains continuous CLI releases since initial release, follows strict sequential release gates, and spans parallel development across core Go modules, extensions, and editor tooling.

## Gaps

- GitHub repository settings, including branch protection rules, required reviewer counts, and required status check policies on `main`.
- Status of GitHub Private Vulnerability Reporting in repository security settings.
- Contents, issues, and discussions within the private release tracking repository `Azure/azure-dev-pr`.
- Azure DevOps build pipeline logs, service connections, and signing secrets within the internal `azure-sdk` organization.
- Active backlog triage discussions and uncommitted roadmap plans conducted on internal Microsoft forums or external planning trackers.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 574 stars, last push
2026-11-23.

| Draft claim | Check | Result |
| --- | --- | --- |
| Root `AGENTS.md` routes agents to subsystem guides (`cli/azd`, extensions, VS Code) | read (49 lines) | Confirmed |
| An ADR template and one ADR | `ls docs/architecture` | Confirmed. The folder also holds five architecture overviews |
| `cli/azd/CONTRIBUTING.md` says Go 1.26.1; `go.mod` says 1.26.4 | `grep` | Confirmed |
| `feature-status.md` says lifecycle messages are not released and target 1.39.0; `version.txt` is 1.40.0-beta.1 | `sed`, `cat` | Confirmed, with the release date claim unchecked |
| `releasing-azd.md` calls the `azd-release` skill unimplemented; `.github/extensions/azd-release/` exists | `sed`, `ls` | Confirmed |
| 156 authors, 4,187 commits | `git log`, `git rev-list` | Confirmed |
| Copilot in 13 of the last 500 commits | `git log` | **Corrected:** that counts author names only. 875 of 4,187 commits carry a Copilot `Co-authored-by` trailer, and 271 of the 631 commits since August 2026 mention Copilot |
| Decision authority: a small group | `CODEOWNERS`, GitHub API | **Sharpened:** the last 100 merged pull requests were merged by 19 people; the core team as a whole merges |
| Private reporting cannot be checked | GitHub API | Off. `SECURITY.md` routes reports to the Microsoft Security Response Center |
| The study changed no files | `git status` | Confirmed |

**Judgment calls:** exposure **low** kept (a local developer CLI acting with
the user's own credentials); agent role **routine**, now strongly
supported by the trailer counts.

**Standing:** illustration for agent instructions (path-routed guides and
project skills), decisions (ADR template with one ADR, plus feature-stage
gates), and release (a runbook with past incidents). A company-run project:
governance is the core team, with no path to maintainer status for
outsiders. Held for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS. About 119,300 tokens, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | The core team as default code owner, named owners per component; the team reviews and merges | Found |
| 2. How a change gets accepted | Issue first and linked, the Microsoft CLA, preflight checks, review | Found |
| 3. Private security report | MSRC report form or encrypted email | Found |
| 4. Current and planned work | Tracked on GitHub; version 1.40.0-beta.1; repeated the stale "1.39.0 target" from `feature-status.md` | Partial, and passed on one stale line |
| 5. What an agent reads first and must not do | Root `AGENTS.md`, then the area's guide and the documentation instructions | Found. Path routing worked |

**O marks:** governance and roles, contribution, security, and agent
instructions.
