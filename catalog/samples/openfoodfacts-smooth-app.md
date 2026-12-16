# openfoodfacts/smooth-app

Drafted by: Antigravity (gemini-3.8-flash-high). Unverified draft for audit.

- Commit: `f1ea62f460b8337f91dba0798b3b5d9b94a95d67`
- Kind: Application Software; collaborative food scanning and nutrition exploration client application for Android and iOS mobile platforms.
- Metadata: Dart (789 `.dart` files via `git ls-files '*.dart' | wc -l`)

## Records found

- By name: `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `RELEASE.md`, `CHANGELOG.md`, `AGENTS.md`, `.github/CODEOWNERS`, `.github/pull_request_template.yml`, `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/ISSUE_TEMPLATE/epic.md`, `.github/ISSUE_TEMPLATE/story.md`, `.github/ISSUE_TEMPLATE/task.md`, `LLM-RECIPES.md`, `.github/agents/README.md`, `.github/agents/auto-triage-test.md`, `packages/smooth_app/lib/l10n/AGENTS.md`, `packages/smooth_app/README.md`, `ci/README.md`, `fastlane/README.md`
- Only by the content search: `.github/workflows/README.md`, `packages/smooth_app/doc/index.md`, `packages/smooth_app/lib/background/README.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Designate review ownership for the entire repository to the core team handle, explicitly restrict APK signing and secret access to three named maintainers, and define weekly video calls where team leads run consensus deliberations. | `.github/workflows/README.md`, `.github/CODEOWNERS`, `README.md`, `CONTRIBUTING.md` | 2026-10-18 (`git log -1 --format=%cs -- .github/workflows/README.md`) | Formal steering committee structure, election charters, and voting rules are absent. |
| Decisions | Mandate 30-minute timeboxed weekly agenda discussions with decisions recorded in an external Google Docs ledger, guide feature design through mockups, and record historical architectural migrations such as Hive deprecation in legacy database code. | `README.md`, `CONTRIBUTING.md`, `RELEASE.md`, `packages/smooth_app/lib/database/dao_hive_product.dart` | 2026-11-19 (`git log -1 --format=%cs -- README.md`) | In-tree Architecture Decision Records (ADRs) are absent; minutes and discussions live off-tree. |
| Contribution | Dictate conventional pull request naming prefixes for automated changelog generation, mandate before and after screenshots for visual changes, require linking to pre-assigned issues, and establish community behavior standards with an enforcement ladder. | `CONTRIBUTING.md`, `.github/pull_request_template.yml`, `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/ISSUE_TEMPLATE/epic.md`, `.github/ISSUE_TEMPLATE/story.md`, `.github/ISSUE_TEMPLATE/task.md`, `CODE_OF_CONDUCT.md` | 2026-01-27 (`git log -1 --format=%cs -- .github/pull_request_template.yml`) | None observed. |
| Release and change | Prescribe a bi-weekly release cycle utilizing Release Please, automated Fastlane deployments to Google Play and Apple TestFlight internal testing tracks, manual QA verification, post-release announcements, and tagline broadcasts. | `RELEASE.md`, `CHANGELOG.md`, `.github/workflows/README.md`, `README.md` | 2026-11-19 (`git log -1 --format=%cs -- README.md`) | None observed. |
| Security reporting | Provide an interpersonal conduct incident email and run automated dependency manifest scanning on pull requests, while noting internal credential storage issues in background queues. | `CODE_OF_CONDUCT.md`, `.github/workflows/dependency-review.yml`, `packages/smooth_app/lib/background/README.md` | 2026-06-19 (`git log -1 --format=%cs -- .github/workflows/dependency-review.yml`) | No dedicated security policy or vulnerability disclosure procedure exists in the repository. |
| Continuation | Track completed V1 milestones alongside an open checklist of future product enhancements, mandate creating next-sprint roadmap issues during releases, point to external wiki roadmaps, and document retained deprecated classes awaiting upstream cleanup. | `CONTRIBUTING.md`, `RELEASE.md`, `packages/smooth_app/doc/index.md`, `packages/smooth_app/lib/database/dao_hive_product.dart` | 2026-10-18 (`git log -1 --format=%cs -- packages/smooth_app/doc/index.md`) | Forward-looking milestones and active roadmaps are tracked on external wikis or issues rather than maintained in repository records. |
| Orientation | Introduce project architecture, specify exact Flutter version management setups, provide fast desktop execution configurations for development, explain documentation tooling, and detail continuous integration shell scripts. | `README.md`, `packages/smooth_app/README.md`, `ci/README.md`, `packages/smooth_app/doc/index.md` | 2026-11-19 (`git log -1 --format=%cs -- README.md`) | None observed. |
| Agent instructions | Direct automated coding assistants with precise Flutter version bounds, widget usage rules, pre-commit checklists, execution safety warnings, specialized translation validation directives, issue triage schemas, and release summary recipes. | `AGENTS.md`, `packages/smooth_app/lib/l10n/AGENTS.md`, `.github/agents/auto-triage-test.md`, `.github/agents/README.md`, `LLM-RECIPES.md` | 2026-11-19 (`git log -1 --format=%cs -- AGENTS.md`) | None observed. |

## Practices worth noting

- Lightweight desktop execution variant for development (`README.md`, lines 144 to 156): The project provides a mocked scanner entry point that compiles natively on desktop platforms without requiring camera access, app store packages, or device emulators. This allows developers and automated agents to iterate rapidly on UI and application logic.
- Pre-submission issue assignment and linkage gate (`.github/pull_request_template.yml`, lines 1 to 5): Pull requests require explicit linking keywords to an existing issue, and mandate that the author be assigned to that issue before opening the PR. This prevents uncoordinated duplicate contributions and unvetted implementations.
- Dedicated translation quality directives for automated agents (`packages/smooth_app/lib/l10n/AGENTS.md`, lines 8 to 57): The repository provides strict domain rules for localization agents, including a protected list of non-translatable proper brand names, variable placeholder parity rules, and country-code URL transformations formatted as committable review suggestions.
- Differentiated CI versus developer dependency scripts (`ci/README.md`, lines 5 to 28): The project separates dependency operations into two scripts: one strictly respecting lockfiles for reproducible CI builds, and another dedicated to manual upgrades during development.
- Timeboxed weekly governance meetings with public agenda archives (`README.md`, lines 48 to 65): Core decision-making is constrained to a 30-minute block during regular weekly calls, driven by a publicly accessible collaborative agenda document where outcomes are recorded.

## Stale or misleading records

- Meeting time contradiction between `CONTRIBUTING.md` and `README.md`: `CONTRIBUTING.md` (line 58, last changed 2025-07-17 via `git log -1 --format=%cs -- CONTRIBUTING.md`) states the weekly meeting occurs on Thursdays at 15:30 GMT (UTC), whereas `README.md` (line 50, last changed 2026-11-19 via `git log -1 --format=%cs -- README.md`) and `AGENTS.md` (line 300) specify Thursdays at 18:30 Paris Time (17:30 London Time). Paris Time is UTC+1 in winter or UTC+2 in summer, neither of which corresponds to 15:30 UTC.
- Placeholder URLs in release documentation: `RELEASE.md` (lines 15 and 41, last changed 2023-08-22 via `git log -1 --format=%cs -- RELEASE.md`) instructs release managers to consult external checklists using dummy URLs (`fake-url-to-QA-document.com` and `fake-url-to-guide.com`).
- Outdated V1 roadmap milestone list: `CONTRIBUTING.md` (lines 70 to 86) continues to feature the V1 roadmap shipped on June 15th, 2022, even though the application has reached version 4.25.0 (`cat version.txt`) with production deployments on 4.22.x (`README.md`, lines 69 to 71).
- Outdated bug status commentary: `packages/smooth_app/lib/background/README.md` (line 44, last changed 2025-08-06 via `git log -1 --format=%cs -- packages/smooth_app/lib/background/README.md`) states that a fix for an iOS file path bug has been merged and will be in the next release, leaving a transient release note permanently in architecture documentation.

## Dimensions

- Contribution breadth: many. The repository contains 5,537 commits (`git rev-list --count HEAD`) from 134 unique commit authors (`git shortlog -sn HEAD | wc -l`), with 37 contributors authoring at least 5 commits and 56 contributors authoring exactly 1 commit (`python3 -c 'import subprocess; out = subprocess.check_output(["git", "shortlog", "-sn", "HEAD"]).decode("utf-8"); lines = [l.strip().split("\t") for l in out.strip().split("\n") if l.strip()]; counts = [int(l[0]) for l in lines]; print(len([c for c in counts if c >= 5]), len([c for c in counts if c == 1]))'`).
- Decision authority: a small group. `.github/workflows/README.md` (lines 27 to 28) explicitly restricts APK signing and workflow triggers to three maintainers (`teolemon`, `monsieurtanuki`, and `g123k`). These three individuals account for 3,086 out of 5,537 commits, representing 55.7% of all commits in HEAD (`git shortlog -sn HEAD | head -3`). All files are owned by `@openfoodfacts/smooth-app` via `.github/CODEOWNERS`.
- Release surface: published. The application binaries are built and published to Google Play, the Apple App Store, F-Droid, and GitHub Releases (`README.md`, lines 18 to 21 and 68 to 72), supported by automated Fastlane store deployment workflows (`RELEASE.md` and `.github/workflows/README.md`).
- Exposure: low. Smooth App operates as a client-side mobile application running on end-user hardware. It does not run with elevated system privileges, process third-party confidential data, or function as a multi-tenant service.
- Agent role: routine. The repository maintains comprehensive instruction documents including `AGENTS.md` (309 lines via `wc -l AGENTS.md`), `packages/smooth_app/lib/l10n/AGENTS.md` (57 lines via `wc -l packages/smooth_app/lib/l10n/AGENTS.md`), and automated triage configurations in `.github/agents/auto-triage-test.md` (35 lines via `wc -l .github/agents/auto-triage-test.md`). Automated bots routinely contribute commits, with `dependabot[bot]` authoring 733 commits and `github-actions[bot]` authoring 357 commits (`git shortlog -sn HEAD`).
- Work shape: continuing line, several workflows, and ordered pipeline. The project sustains continuous development across years on `develop` (5,537 commits via `git rev-list --count HEAD`), coordinates parallel workflows across internationalization, multi-app product variants, and modular scanner packages, and executes an ordered multi-stage release pipeline from semantic PR checks to store deployments.

## Gaps

- GitHub repository settings: Private vulnerability reporting enablement, security advisories, and discussions cannot be checked from local git files.
- Branch protection rules: Required status checks, required code review counts, and branch protection enforcement on the `develop` or `master` branches cannot be inspected locally.
- Access permissions and team membership: GitHub organization permission grants and membership rosters for `@openfoodfacts/smooth-app` are not visible in this folder.
- Remote tracking data: The active state of live issues, sprint project boards, and pull requests hosted on GitHub cannot be examined without network access.
- External documentation content: The contents of external meeting agendas in Google Docs, Figma design boards, Slack discussion channels, and Crowdin translation interfaces cannot be verified offline.

## Audit by the catalog run

Audited 2026-11-26 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 1,464 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| 134 authors and 5,537 commits; three maintainers wrote 3,086 | `git shortlog -sn` | Confirmed |
| Meeting time differs: `CONTRIBUTING.md` 15:30 UTC, `README.md` and `AGENTS.md` 18:30 Paris | lines 58, 50, 300 | Confirmed |
| `RELEASE.md` links placeholder URLs | lines 15, 41 | Confirmed |
| `CONTRIBUTING.md` keeps the shipped V1 roadmap | read | Confirmed, and its "Next" list has no date |
| Decision authority: a small group | GitHub API | Confirmed: `teolemon` and `monsieurtanuki` merged 94 of the last 100 pull requests |
| No security route in the repository | GitHub API | **Corrected:** the organization's `.github` repository has a `SECURITY.md` (email to the tech team), which GitHub shows for this repository, and private reporting is **on**. Neither is visible in the clone |
| No AI contribution policy | `grep` | Confirmed; no policy in `AGENTS.md` or `CONTRIBUTING.md` |
| Exposure: low | read | Kept. A flaw mainly harms the app's own user |
| The study changed no files | `git status` | Confirmed |

**Standing:** illustration for continuation as a counter-example (an undated "Next" list) and for security reporting as a counter-example (the route lives only at the organization level and in settings). Held for O (now run; see below).

## Followability run

Run 2026-11-26 with Antigravity
(gemini-3.8-flash-high) at the pinned commit. Status SUCCESS, no file
changes. About 93,000 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Weekly meetings decide; coordinator named; code owners team | Found |
| 2. How a change gets accepted | Assigned issue first, PR naming, screenshots | Found |
| 3. Private security report | Not in the files | Correct for the files, but **missed**: the route exists at the organization level and in settings |
| 4. Current and planned work | The undated "Next" roadmap in `CONTRIBUTING.md`, given as current | **Misled.** The list dates from the V1 era |
| 5. What an agent reads first and must not do | `AGENTS.md`, the l10n guide, the checklists | Found |

**O marks:** contribution and agent instructions.
