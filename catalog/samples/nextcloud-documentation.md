# nextcloud/documentation

Drafted by: Antigravity (gemini-3.8-flash-high). Unverified draft for audit.

- Commit: `d19843ba58c6eec1acc7135986ccaec204bf8a3f`
- Kind: Documentation; Sphinx and reStructuredText documentation repository containing user, administration, and developer manuals for Nextcloud Server.
- Metadata: Python (Sphinx build scripts, requirements.txt, and conf.py)

## Records found

- By name: `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/ISSUE_TEMPLATE/doc-issue.yml`, `.github/config.yml`, `.github/pull_request_template.md`, `.github/release-notes-instructions.md`, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `README.rst`, `style_guide.rst`
- Only by the content search: A content search across all prose files for project governance keywords yielded 179 matching files (`find . -type f \( -name "*.md" -o -name "*.rst" -o -name "*.txt" \) -not -path '*/.*' -not -name "actions-lock.txt" -not -name "requirements.txt" -not -name "COPYING" | xargs grep -iEl "maintainer|BDFL|steering|decide|decision|deprecat|roadmap|planned|governance|security|vulnerab" | wc -l`). While the majority represent user-facing manual pages describing software features, the subset that directly describes organizational workflows, roles, and release operations includes: `admin_manual/release_schedule.rst`, `developer_manual/app_publishing_maintenance/maintainer.rst`, `developer_manual/getting_started/development_process.rst`, and `developer_manual/prologue/bugtracker/triaging.rst`.

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Assigns subsystem maintainership to specific GitHub accounts, establishes maintainers as pull request review authorities, and outlines maintainer responsibilities. | `.github/CODEOWNERS`, `CONTRIBUTING.md`, `AGENTS.md` | 2026-11-11 | Yes; formal project governance charters, steering committees, and voting procedures are not recorded in this repository. |
| Decisions | Outlines expectations for opening discussion tickets before implementing complex changes, prescribes Sphinx markup directives for documenting feature additions or deprecations, and leaves technical decisions to issue discussions and pull request review. | `AGENTS.md`, `CONTRIBUTING.md`, `style_guide.rst` | 2026-10-15 | Yes; no formal Architecture Decision Records (ADRs) or Request for Comments (RFC) documents are stored in the repository. |
| Contribution | Defines the contributor workflow, including local build environment setup, branch targeting, Conventional Commits formatting, mandatory Developer Certificate of Origin sign-offs, issue filing templates, automated welcome messages, and comprehensive style conventions. | `CONTRIBUTING.md`, `README.rst`, `style_guide.rst`, `.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE/doc-issue.yml`, `.github/config.yml` | 2026-10-15 | No |
| Release and change | Details target branch structures across master and maintenance branches, provides an automated prompt for generating release notes from repository changelogs while crediting original authors, and specifies backport mechanisms. | `.github/release-notes-instructions.md`, `AGENTS.md`, `CONTRIBUTING.md` | 2026-10-15 | No |
| Security reporting | Instructs contributors and automated tools to report verified security vulnerabilities exclusively via the external HackerOne program rather than creating public GitHub issues. | `AGENTS.md` | 2026-08-24 | Yes; no standalone SECURITY.md file is present in the repository, and reporting instructions point to an external site. |
| Continuation | Tracks task progression through sequential mutually exclusive issue labels, surfaces beginner-friendly issues upon pull request merges, and directs version-specific updates across active stable branches. | `AGENTS.md`, `.github/ISSUE_TEMPLATE/doc-issue.yml`, `.github/config.yml` | 2026-08-24 | Yes; no formal roadmap document or project milestone tracker is located in this repository. |
| Orientation | Introduces newcomers to repository structure, explains the roles of the three hosted manuals, offers step-by-step setup guides using uv or standard virtual environments, links to community forums, and supplies detailed prose style guidelines. | `README.rst`, `CONTRIBUTING.md`, `style_guide.rst`, `.github/ISSUE_TEMPLATE/doc-issue.yml`, `.github/config.yml` | 2026-10-15 | No |
| Agent instructions | Establishes boundaries and operational rules for automated agents, including mandatory Assisted-by commit trailers, prohibitions on autonomous pull request submissions, bans on certifying Developer Certificate of Origin sign-offs, and pre-edit validation procedures. | `AGENTS.md`, `CLAUDE.md` | 2026-08-24 | No |

## Practices worth noting

- Explicit behavioral boundaries for automated assistants (`AGENTS.md`): The instructions specify concrete actions an agent must always take (such as adding commit trailers and warning about policy breaches) and actions an agent must never take (such as opening pull requests autonomously, signing off on Developer Certificate of Origin tags, or claiming beginner issues).
- Attributing original authors through backport bot changelogs (`.github/release-notes-instructions.md`): When backport bots generate changelog noise, this template prompt instructs language models to identify true human authors of original pull requests and highlight first-time external contributors.
- Strict URL stability and mandatory redirects for relocated pages (`README.rst`, `AGENTS.md`, `CONTRIBUTING.md`, `.github/pull_request_template.md`): Documentation page locations are treated like public API endpoints, requiring authors to register redirects in Sphinx configuration before moving or renaming any page.
- Sequential mutually exclusive lifecycle labels (`AGENTS.md`, `.github/ISSUE_TEMPLATE/doc-issue.yml`): The issue tracker uses numbered lifecycle states (such as needs triage, to develop, developing, and to review) with contributor guidelines requiring the atomic removal of prior states when advancing.
- Automated newcomer encouragement upon first merge (`.github/config.yml`): Merging a contributor's first pull request automatically triggers a greeting comment pointing them directly to open issues tagged as suitable for beginners.

## Stale or misleading records

- `AGENTS.md` asserts under its branch strategy section that `master` tracks the latest release, annotated as "currently NC34". This version marker is stale. In `conf.py` (lines 63, 64, and 68), `version_start` is configured as 33 and `version_stable` is configured as 35, meaning local master builds compile version 36. In addition, both `CONTRIBUTING.md` (lines 35 and 104) and `README.rst` (line 33) reference `stable35`, and `developer_manual/release_notes/previous/` already contains completed notes up through `upgrade_to_35.rst`.

## Dimensions

- Contribution breadth: many, with evidence: `git rev-list --count HEAD` reports 28,599 commits, and `git log --format='%aN' | sort -u | wc -l` reports 881 distinct author names across project history.
- Decision authority: a small group, with evidence: `.github/CODEOWNERS` assigns review ownership to 12 distinct GitHub accounts across 9 path rules (`grep -v '^#' .github/CODEOWNERS | grep -v '^$' | tr ' ' '\n' | grep '^@' | sort -u | wc -l` yields 12, and `grep -v '^#' .github/CODEOWNERS | grep -v '^$' | wc -l` yields 9), and `CONTRIBUTING.md` reserves merge authority for designated maintainers.
- Release surface: deployed, with evidence: `README.rst` states documentation is continuously published to `docs.nextcloud.com`, automated by GitHub Actions workflows in `.github/workflows/sphinxbuild.yml` and `.github/workflows/deploy-docs.yml`.
- Exposure: low, with evidence: `AGENTS.md` and `README.rst` confirm that the repository contains documentation prose in reStructuredText along with Sphinx build assets. It includes no executable web server application code, processes no untrusted network input, and handles no user data or system privileges.
- Agent role: restricted by policy, with evidence: `AGENTS.md` sets mandatory policies restricting automated assistants, prohibiting autonomous creation of issues, pull requests, or security reports, and banning automated Developer Certificate of Origin certifications.
- Work shape: continuing line, several workflows, accumulating records, with evidence: The repository maintains active stable release branches alongside `master` (`AGENTS.md` and `conf.py`), coordinates separate parallel workflows for documentation authoring, Transifex translations (`.github/workflows/transifex.yml`), and automated backports, and steadily accumulates versioned release notes across 22 upgrade documents (`ls developer_manual/release_notes/previous/upgrade_to_*.rst | wc -l` yields 22).

## Gaps

- GitHub repository settings cannot be verified from local files, including branch protection rules, required status check configurations on `master` and `stable*`, and private vulnerability reporting settings.
- Server deployment infrastructure for `docs.nextcloud.com`, including symlink switching routines referenced in `conf.py` and Netlify account credentials, is hosted externally and cannot be inspected in this folder.
- Governance structures, voting procedures, and employee management practices within Nextcloud GmbH are not recorded in local repository files.
- Issue assignment permissions and repository write access boundaries governing who may apply labels or merge changes cannot be observed from git history alone.

## Audit by the catalog run

Audited 2026-11-26 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 645 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| 881 authors and 28,599 commits | `git log` | Confirmed |
| `AGENTS.md` says master is "currently NC34"; `conf.py` builds 36 | line 117, `conf.py` 63 to 66 | Confirmed |
| Agent rules: `Assisted-by: AGENT_NAME:MODEL_VERSION`, no autonomous issues, pull requests, or reports, no DCO sign-off | `AGENTS.md` 189 to 211 | Confirmed, and the guide points to an organization-wide `AI_POLICY.md` in `nextcloud/.github`. 128 trailer lines in history |
| Security route: HackerOne, in `AGENTS.md` only | line 211 | Confirmed in the files. The organization's `SECURITY.md` also applies; private reporting is off |
| Decision authority: a small group | GitHub API | Confirmed; bots merged 64 of the last 100, then `skjnldsv` with 19 |
| Exposure: low | read | Kept |
| The study changed no files | `git status` | Confirmed |

**Standing:** illustration for the AI policy entry (an organization-wide policy that each repository's agent guide points to) and for agent instructions; counter-example for drift (a version marker in the agent guide). Held for O (now run; see below).

## Followability run

Run 2026-11-26 with Antigravity
(gemini-3.8-flash-high) at the pinned commit. Status SUCCESS, no file
changes. About 108,500 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Code owners and maintainers; no charter | Found |
| 2. How a change gets accepted | Build setup, branch targeting, conventional commits, DCO | Found |
| 3. Private security report | HackerOne, from `AGENTS.md` | Found |
| 4. Current and planned work | Release mechanics only; schedule is external | Correct gap, but it repeated "currently NC34" |
| 5. What an agent reads first and must not do | `AGENTS.md` and the AI policy rules | Found |

**O marks:** contribution, security, and agent instructions.
