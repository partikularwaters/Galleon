# Mudlet/Mudlet

Drafted by: Antigravity (gemini-3.8-flash-high). Unverified draft for audit.

- Commit: `2837eb8c581940c68c41028bbf811c057f814d4b`
- Kind: Application Software; A cross-platform desktop graphical client for playing text-based multiplayer games (MUDs).
- Metadata: C++, Lua

## Records found

- By name: `.github/CODEOWNERS`, `.github/ISSUE_TEMPLATE/01-bug-report.md`, `.github/ISSUE_TEMPLATE/02-feature-request.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `AGENTS.md`, `COMMITMENT`, `COMPILE`, `README.md`, `SECURITY.md`, `UI-design-philosophy.md`, `docs/AI-ASSISTANTS.md`, `docs/CODE_OF_CONDUCT.md`, `docs/CONTRIBUTING.md`, `docs/GITHUB.md`, `docs/SUPPORT.md`, `docs/ai-instructions.md`
- Only by the content search: `.agents/skills/design-language/SKILL.md`, `.agents/skills/improve-performance/SKILL.md`, `docs/addon-ui-api.md`, `docs/demo-videos.md`, `docs/design-language.md`, `docs/headless.md`, `docs/stt-api.md`, `src/mudlet-lua/tests/fixtures/maps/README.md`, `src/packages/README.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Sets conduct expectations, designates maintainer contacts and escalation paths, assigns default pull request reviewers to the Mudlet Makers team while asserting collective ownership, and defines copyright curing commitments. | `docs/CODE_OF_CONDUCT.md`, `.github/CODEOWNERS`, `COMMITMENT` | 2025-08-27 | No formal governance charter exists defining how maintainers are appointed, promoted, or retired. |
| Decisions | Records interface design principles favoring simplicity for players over developer clutter, establishes C++ UI styling recipes, and documents a hard rule against breaking Lua API backwards compatibility. Code comments mark deprecated members without providing a removal schedule. | `UI-design-philosophy.md`, `docs/design-language.md` | 2026-11-24 | No formal Architecture Decision Record (ADR) log or RFC process exists; architectural decisions are recorded directly in technical design documents. |
| Contribution | Guides contributors on code style, accessible naming, C++ conventions, Danger PR title checks, tooltip formatting, bans on mega pull requests, and headless Linux video demonstrations for UI changes. | `docs/CONTRIBUTING.md`, `docs/GITHUB.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/ISSUE_TEMPLATE/01-bug-report.md`, `.github/ISSUE_TEMPLATE/02-feature-request.md`, `docs/demo-videos.md` | 2026-11-07 | None. |
| Release and change | Establishes pull request merge preference orders, requires Danger-validated title prefixes to automate changelog extraction for public test builds, and permits automatic merging of Crowdin translation updates. | `docs/CONTRIBUTING.md`, `README.md` | 2026-11-07 | No written release checklist or version cutoff schedule exists in the repository. |
| Security reporting | Directs security vulnerability reports to GitHub Private Vulnerability Reporting instead of public issues, defines an initial response target within seven days, and outlines coordinated disclosure. | `SECURITY.md` | 2026-02-07 | The supported version table in `SECURITY.md` is outdated, listing only 4.19.x and 4.20.x while 5.x releases are active. |
| Continuation | Recommends filing issue tickets instead of adding inline code TODO comments, points to a historical 2019 roadmap blog post, and preserves deprecated functions for backward compatibility without scheduled removal. | `README.md`, `docs/CONTRIBUTING.md` | 2026-11-07 | No active roadmap, milestone roadmap document, or issue tracking backlog is maintained inside the repository files. |
| Orientation | Introduces the desktop client, highlights key features, points users to the community wiki for OS-specific compilation instructions, and describes how to request support. | `README.md`, `COMPILE`, `docs/SUPPORT.md` | 2026-02-06 | In-tree compilation instructions are minimal pointers that defer entirely to an external wiki. |
| Agent instructions | Provides comprehensive instructions across repository conventions, C++ rules, testing harnesses, and commit trailers, supported by seven task-specific skill routines in `.agents/skills/`. | `docs/ai-instructions.md`, `docs/AI-ASSISTANTS.md`, `.agents/skills/build-mudlet/SKILL.md`, `.agents/skills/design-language/SKILL.md`, `.agents/skills/fuzz-apis/SKILL.md`, `.agents/skills/improve-performance/SKILL.md`, `.agents/skills/improve-test-coverage/SKILL.md`, `.agents/skills/merge-many-prs/SKILL.md`, `.agents/skills/open-pr/SKILL.md` | 2026-11-24 | None. |

## Practices worth noting

- Centralized AI instruction hub with symlinks: `docs/ai-instructions.md` acts as a single source of truth linked via root and `.github` symlinks (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, and `.github/copilot-instructions.md`), ensuring that all AI tools receive identical instructions without configuration drift.
- Two-trailer policy for AI commits: `docs/CONTRIBUTING.md` and `docs/ai-instructions.md` require every AI-assisted commit to include an `Assisted-by: AGENT:MODEL` trailer while strictly forbidding automated `Signed-off-by` tags, requiring that a human build, manually test, and sign off on all machine-generated changes.
- Prefix-enforced pull request titles: `docs/CONTRIBUTING.md` enforces PR title prefixes (`fix`, `improve`, `add`, or `infra`) through automated Danger checks, standardizing categorization and directly powering changelog generation for public test builds.
- Explicit prohibition of mega pull requests: `docs/CONTRIBUTING.md` explicitly bans large overhaul pull requests, requiring contributors to discuss plans on Discord first and decompose big feature work into smaller, reviewable increments.
- Headless video recording pipeline: `docs/demo-videos.md` gives contributors a reproducible Linux headless script using Xvfb, xdotool, and ffmpeg to generate side-by-side before-and-after proof of bug fixes and UI adjustments for PR reviewers.

## Stale or misleading records

- `docs/AI-ASSISTANTS.md`: The file asserts that `.ai/ai-instructions.md` is the source of truth, but checking the directory structure (`ls -d .ai`) reveals that `.ai/` does not exist; the actual source file is `docs/ai-instructions.md`.
- `SECURITY.md`: The file lists `4.20.x` and `4.19.x` as the supported versions and marks `< 4.19` as unsupported, but `CMakeLists.txt` sets `APP_VERSION 5.1.0` and `git tag --sort=-v:refname` lists released versions up through `Mudlet-5.1.2`.

## Dimensions

- Contribution breadth: many. Across the repository's history, `git log --format='%aN' | sort -u | wc -l` reports 210 unique authors across 9,883 total commits (`git rev-list --count HEAD`), even though recent work is concentrated among a small core (`git log -n 100 --format='%aN' | sort | uniq -c | sort -rn` shows 6 authors in the last 100 commits).
- Decision authority: a small group. `docs/CODE_OF_CONDUCT.md` designates Vadim Peretokin and Damian Monogue as project leadership for enforcement, `docs/CONTRIBUTING.md` restricts merge authority to the core team, `.github/CODEOWNERS` assigns reviews to `@Mudlet/mudlet-makers`, and `git log --format='%aN' | sort | uniq -c | sort -rn | head -n 2` shows that Vadim Peretokin (4,439 commits) and Stephen Lyons (1,173 commits) account for more than 56 percent of the repository's 9,883 commits.
- Release surface: published. Mudlet produces installable desktop binaries for Linux, macOS, and Windows with code signing (`.signpath/` and `README.md`) and Linux packaging configurations (`CI/linux-packages/`).
- Exposure: exposed. The client parses untrusted remote network input across Telnet, GMCP, MSDP, and MXP protocols over live connections (`src/ctelnet.cpp`, `src/UntrustedText.cpp`, `test/UntrustedTextTest.cpp`, and `test/TMxpEdgeCasesTest.cpp`), exposing users to potential exploitation from malicious game servers or unescaped terminal sequences.
- Agent role: routine. `git log --grep="Assisted-by:" --oneline | wc -l` reveals 1,921 commits containing AI attribution trailers out of 9,883 total commits, and `git log -n 100 --grep="Assisted-by:" --oneline | wc -l` shows that 100 of the last 100 commits (100 percent) carry AI trailers. The repository maintains 7 dedicated skill routines (`find .agents/skills -name "SKILL.md" | wc -l`) and extensive rules in `docs/ai-instructions.md`, establishing an active, routine agent workflow bounded by human sign-off.
- Work shape: continuing line, several workflows. Work proceeds along an ongoing primary development branch (`development`) that produces continuous public test builds alongside versioned releases, while branching into concurrent workflows for core C++ development, Lua package maintenance (`src/mudlet-lua/`), UI redesigns, automated translation updates, and fuzzing.

## Gaps

- GitHub repository settings, including branch protection rules, required CI status checks, and merge restrictions on `development`, cannot be inspected from the local filesystem.
- GitHub Private Vulnerability Reporting configuration and historical private advisory records cannot be viewed from within the repository files.
- Member rosters and permission tiers for `@Mudlet/mudlet-makers` and the core team cannot be confirmed directly without access to the GitHub organization API.
- Code signing keys, Sentry credentials, and automated release deployment secrets are managed via external environment configurations and cannot be verified from the local tree.

## Audit by the catalog run

Audited 2026-11-26 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 923 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| 210 authors and 9,883 commits | `git log` | Confirmed |
| 1,921 commits carry `Assisted-by:`; all of the last 100 do | `git log --grep` | Confirmed. The rule entered `docs/CONTRIBUTING.md` on 2026-04-29: 0 of 1,007 commits since 2025 carried the trailer before it, and 1,921 of 2,431 non-merge commits after |
| Trailer format `Assisted-by: AGENT_NAME:MODEL_VERSION`; agents must not add `Signed-off-by` | `docs/CONTRIBUTING.md` 26 to 53 | Confirmed |
| `docs/ai-instructions.md` is symlinked as `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, and `.github/copilot-instructions.md` | `ls -la` | Confirmed |
| `docs/AI-ASSISTANTS.md` names `.ai/ai-instructions.md`, which does not exist | `ls` | Confirmed |
| `SECURITY.md` supports 4.19 and 4.20 only; releases reach 5.1.2 | read, `git tag` | Confirmed |
| Seven agent skills | `find` | Confirmed |
| Decision authority: a small group | GitHub API | **Corrected to one person:** `vadi2` merged 99 of the last 100 pull requests |
| Exposure: exposed (parses input from remote game servers) | read | Kept. A hostile server can reach every player who connects |
| The study changed no files | `git status` | Confirmed |

**Standing:** illustration for the AI policy entry (disclosure with a fixed trailer, and the first sample with a before-and-after compliance record) and for agent instructions (one guide, four symlinks); counter-example for security reporting (an out-of-date supported-version table). Held for O (now run; see below).

## Followability run

Run 2026-11-26 with Antigravity
(gemini-3.8-flash-high) at the pinned commit. Status SUCCESS, no file
changes. About 126,900 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Named leaders, core team, code owners team | Found as written. The files do not show that one person merges |
| 2. How a change gets accepted | Discuss first, small pull requests, Danger title prefixes, video proof for UI | Found |
| 3. Private security report | GitHub private reporting, seven-day response; repeats the 4.19 and 4.20 support table | Found, with a stale version table |
| 4. Current and planned work | No roadmap in the files; the 2019 roadmap link noted as external | Correct gap. Not misled by the 2019 link |
| 5. What an agent reads first and must not do | The shared instructions, the trailer rule, no `Signed-off-by` | Found. It did not repeat the missing `.ai/` path |

**O marks:** contribution, security (with a stale table), and agent instructions.
