# woocommerce/woocommerce-ios

Drafted by: Antigravity (gemini-3.8-flash-high). Unverified draft for audit.

- Commit: `1a0b1e5d3b0d4dc41531e8b30dc8375eca1f5d6e`
- Kind: Application Software; official native iOS mobile client application for managing WooCommerce e-commerce stores.
- Metadata: Swift, with Objective-C, Ruby, and Shell scripts (6,353 Swift files counted by `find . -type f -name "*.swift" ! -path "*/.git/*" ! -path "*/DerivedData/*" ! -path "*/Pods/*" ! -path "*/.build/*" | wc -l`, 162 Objective-C header and source files counted by `find . -type f \( -name "*.m" -o -name "*.h" \) ! -path "*/.git/*" ! -path "*/DerivedData/*" ! -path "*/Pods/*" ! -path "*/.build/*" | wc -l`, and 16 Ruby files counted by `find . -type f -name "*.rb" ! -path "*/.git/*" ! -path "*/DerivedData/*" ! -path "*/Pods/*" ! -path "*/.build/*" | wc -l`).

## Records found

- By name: `.github/ISSUE_TEMPLATE/Bug_report.md`, `.github/ISSUE_TEMPLATE/Enhancement.md`, `.github/ISSUE_TEMPLATE/Feature_request.md`, `.github/ISSUE_TEMPLATE/Support.md`, `.github/ISSUE_TEMPLATE/🏗-task.md`, `.github/ISSUE_TEMPLATE/🚧-technical-debt.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `AGENTS.md`, `CHANGELOG.md`, `CLAUDE.md`, `.claude/CLAUDE.md`, `CODE-OF-CONDUCT.md`, `CODEOWNERS`, `CONTRIBUTING.md`, `Modules/Sources/WooAIAssistant/AGENTS.md`, `Modules/Tests/AGENTS.md`, `Modules/Tests/CLAUDE.md`, `README.md`, `RELEASE-NOTES.txt`, and `WooCommerce/Resources/release_notes.txt`.
- Only by the content search: `.agents/rules/context-a8c.md`, `.agents/rules/swift-style.md`, `.agents/skills/app-store-screenshots/SKILL.md`, `.agents/skills/woo-ai-smoke/SKILL.md`, `.agents/skills/woo-ios-swift-6-migration/SKILL.md`, `.agents/skills/woo-ios-swift-6-migration/references/patterns.md`, `.agents/skills/woo-ios-swift-6-migration/references/ui-regression-proof.md`, `Modules/Sources/PointOfSale/README.md`, `WooCommerce/WooCommerceUITests/README.md`, `docs/HARDWARE.md`, `docs/age-verification.md`, `docs/coding-style-guide.md`, and `docs/mobile-status-report.md`.

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes community conduct rules, assigns technical team review ownership over infrastructure, continuous integration, and UI testing subsystems, and defines merge authority where core reviewers merge community submissions while authorized authors merge their own approved work. | `CODE-OF-CONDUCT.md`, `CODEOWNERS`, `CONTRIBUTING.md` | 2026-09-24 (`git log -1 --format=%cs -- CODEOWNERS`) | Yes; there is no governance charter or documented steering committee defining leadership succession or overall organizational decision bodies. |
| Decisions | Records locked architectural boundaries, module constraints for in-app conversational assistance, regional isolation principles for legal age gating, strict error-handling invariants requiring explicit justifications before crashing, and historical field deprecation schedules from WooCommerce 5.3 and 2021 dependency cleanups. | `.agents/rules/swift-style.md`, `docs/age-verification.md`, `docs/coding-style-guide.md`, `Modules/Sources/Networking/Model/TaxRate.swift`, `Modules/Sources/WooAIAssistant/AGENTS.md`, `Modules/Sources/WordPressShared/Utility/NSDate+Helpers.swift` | 2026-10-28 (`git log -1 --format=%cs -- Modules/Sources/Networking/Model/TaxRate.swift`) | Yes; general architecture decision records are not organized into a central log, with wider strategic deliberations deferred to internal company blogs. |
| Contribution | Instructs contributors on configuring developer environments, installing toolchains, acquiring external developer OAuth credentials for WordPress.com, structuring pull requests, and categorizing issue submissions. | `.github/ISSUE_TEMPLATE/Bug_report.md`, `.github/ISSUE_TEMPLATE/Enhancement.md`, `.github/ISSUE_TEMPLATE/Feature_request.md`, `.github/ISSUE_TEMPLATE/Support.md`, `.github/ISSUE_TEMPLATE/🏗-task.md`, `.github/ISSUE_TEMPLATE/🚧-technical-debt.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `CONTRIBUTING.md`, `README.md` | 2026-11-08 (`git log -1 --format=%cs -- README.md`) | No. |
| Release and change | Gathers upcoming release entries into a staged ledger marked with priority ratings and critical smoke test flags, compiles published user-facing summaries per release version, and stores bundled application release notes. | `CHANGELOG.md`, `RELEASE-NOTES.txt`, `WooCommerce/Resources/release_notes.txt` | 2026-11-25 (`git log -1 --format=%cs -- RELEASE-NOTES.txt`) | Yes; documented operational procedures detailing how maintainers sign, tag, and publish App Store distribution builds are omitted from repository prose files. |
| Security reporting | Directs security researchers to submit discovered vulnerabilities privately through Automattic's public bug bounty program on HackerOne before any public disclosure. | `README.md` | 2026-11-08 (`git log -1 --format=%cs -- README.md`) | Yes; the repository lacks a dedicated root security document, a supported version patch policy, and a direct security email contact. |
| Continuation | Catalogs planned versus covered automated UI testing flows, provides step-by-step roadmaps for migrating code to Swift 6 strict concurrency without exceeding warning baselines, and records pending API removals for legacy date and tax helpers. | `.agents/skills/woo-ios-swift-6-migration/SKILL.md`, `.agents/skills/woo-ios-swift-6-migration/references/patterns.md`, `.agents/skills/woo-ios-swift-6-migration/references/ui-regression-proof.md`, `Modules/Sources/Networking/Model/TaxRate.swift`, `Modules/Sources/WordPressShared/Utility/NSDate+Helpers.swift`, `WooCommerce/WooCommerceUITests/README.md` | 2026-11-11 (`git log -1 --format=%cs -- .agents/skills/woo-ios-swift-6-migration/references/patterns.md`) | Yes; high-level product milestone roadmaps are absent from repository prose, existing instead in internal Linear issue trackers. |
| Orientation | Guides new engineers through repository architecture, data persistence layers, network abstractions, Yosemite Flux state flows, Point of Sale modules, card-present payment hardware, and status diagnostics. | `docs/HARDWARE.md`, `docs/NETWORKING.md`, `docs/STORAGE.md`, `docs/YOSEMITE.md`, `docs/architecture-overview.md`, `docs/mobile-status-report.md`, `Modules/Sources/PointOfSale/README.md`, `README.md` | 2026-11-08 (`git log -1 --format=%cs -- README.md`) | No. |
| Agent instructions | Defines comprehensive execution rules, test-writing standards, build and lint commands, MCP integration protocols, and specialized skills for autonomous agents while barring automated commit attribution. | `.agents/rules/context-a8c.md`, `.agents/rules/swift-style.md`, `.agents/skills/app-store-screenshots/SKILL.md`, `.agents/skills/woo-ai-smoke/SKILL.md`, `.agents/skills/woo-ios-swift-6-migration/SKILL.md`, `AGENTS.md`, `CLAUDE.md`, `.claude/CLAUDE.md`, `Modules/Tests/AGENTS.md`, `Modules/Tests/CLAUDE.md` | 2026-11-10 (`git log -1 --format=%cs -- AGENTS.md`) | No. |

## Practices worth noting

1. Staged release notes ledger with smoke test alerts (`RELEASE-NOTES.txt`): Pull requests are required to append change entries with star-rated priority indicators, link to their PR URLs, and mark major architectural or platform changes with a five-star rating to mandate full binary smoke testing before release. This practice ensures release engineers receive an actionable, pre-filtered release validation checklist.
2. Mandatory crash justification comments (`.agents/rules/swift-style.md` and `docs/coding-style-guide.md`): Any introduction or modification of fatal error calls, assertion failures, or precondition failures requires a preceding comment articulating why terminating execution is safer than recovering. This prevents developers and coding assistants from introducing unvetted crash vectors.
3. Bounded slice migration with warning baselines (`.agents/skills/woo-ios-swift-6-migration/SKILL.md`): Large architectural migrations, such as Swift 6 concurrency, are executed in small vertical slices where automated guards count diagnostic warnings against an explicit baseline. This prevents regression without requiring duplicate temporary APIs.
4. Mechanically enforced pull request size ceiling and clear merge protocol (`AGENTS.md`, `Dangerfile`, and `CONTRIBUTING.md`): Danger enforces a 300 non-test line diff limit (verified in `Dangerfile:49` and `AGENTS.md:271` via `grep -in "300" AGENTS.md Dangerfile`), while contribution rules state that PR authors with push access merge their own approved PRs and reviewers merge external PRs. This keeps changes readable and eliminates confusion over merge ownership.
5. Contextual agent MCP integration with clean attribution rules (`.agents/rules/context-a8c.md` and `AGENTS.md`): AI agents are equipped with internal workspace search tools and specialized skill procedures, while repository rules strictly prohibit adding attribution trailers or mentioning AI tooling in git commits and PR bodies. This preserves clean repository provenance.

## Stale or misleading records

1. Toolchain versions in `README.md`: `README.md` states that the app uses Swift 5.7 and requires Xcode 14 or newer. In this folder, `.xcode-version` pins Xcode `27.2` (checked via `cat .xcode-version`), `Modules/Package.swift` mandates `swift-tools-version: 6.0` (checked via `head -n 5 Modules/Package.swift`), and `.agents/skills/woo-ios-swift-6-migration/SKILL.md` directs active migration to Swift 6.
2. Continuous integration infrastructure in `README.md`: `README.md` states that the repository uses Circle CI for continuous integration. In this folder, no `.circleci` directory exists (verified by `ls -la .circleci` returning exit code 1), and build automation is managed by Buildkite pipelines in `.buildkite/` and GitHub Actions in `.github/workflows/`.
3. Pull request guideline bot in `README.md`: `README.md` states that Peril enforces pull request guidelines. In this folder, no Peril configuration files exist, and pull request checks are driven by Danger via `.github/workflows/run-danger.yml` triggering Buildkite jobs.

## Dimensions

- Contribution breadth: many. The repository records 160 total unique authors across 82,800 commits (counted by `git log --format='%an' | sort | uniq | wc -l` and `git rev-list --count HEAD`). Over the last 365 days, 40 distinct authors generated 11,759 commits (counted by `git log --since="365 days ago" --format='%an' | sort | uniq | wc -l` and `git log --since="365 days ago" --oneline | wc -l`). The top 10 authors all time contributed 49,476 commits (calculated by `git log --format='%an' | sort | uniq -c | sort -nr | head -n 10 | awk '{s+=$1} END {print s}'`).
- Decision authority: a small group. Specific technical subsystems, toolchains, CI workflows, and secrets are assigned to dedicated squads in `CODEOWNERS` (lines 1 to 24 in `CODEOWNERS`). Pull requests require approval from one core team reviewer, with core maintainers retaining exclusive merge authority over community contributions (`CONTRIBUTING.md`). Furthermore, commit activity in the past 365 days shows that 5 core authors produced 6,207 of the 11,759 commits (counted by `git log --since="365 days ago" --format='%an' | sort | uniq -c | sort -nr | head -n 5 | awk '{s+=$1} END {print s}'`).
- Release surface: deployed. The software is deployed directly to end users as a compiled mobile binary distributed through the Apple App Store and TestFlight channels, evidenced by `fastlane/Fastfile` and `.buildkite/release-pipelines/publish-release.yml`.
- Exposure: exposed. The application processes sensitive merchant credentials, customer contact details, billing records, shipping addresses, order data, and direct in-person credit card transactions via Stripe Terminal card readers and Tap to Pay hardware (`docs/HARDWARE.md`, `docs/card-present-payments.md`, and `WooCommerce/Classes/Model/Address+Woo.swift`). Security defects could compromise store administration, merchant funds, and third-party customer information.
- Agent role: routine. The repository contains 9 agent rule files (counted by `ls .agents/rules/*.md | wc -l`), 17 skill directories (counted by `ls -d .agents/skills/*/ | wc -l`), and 3 workflows referencing automated AI reviews (counted by `grep -l -i "claude\|ai" .github/workflows/*.yml | wc -l`). Agents are routinely instructed to execute environment boots, builds, unit tests, lint checks, visual screenshot capture, and pull request drafting, subject to policy boundaries prohibiting AI attribution trailers in commits (`AGENTS.md`).
- Work shape: continuing line, ordered pipeline, and several workflows. Development follows a continuous line on `trunk` spanning 82,800 commits (counted by `git rev-list --count HEAD`). Work moves through an ordered pipeline involving local verification, Danger lint checks, automated reviews, reviewer sign-off, merge commit landing, staged release note aggregation, and phased distribution. Several parallel workflows proceed simultaneously across modular feature areas (main app, Yosemite logic, Point of Sale, StoreDesignSystem, and WooAIAssistant) alongside ongoing language migration efforts.

## Gaps

What you could not check. Repository settings (such as private vulnerability reporting or branch protection) are not visible in this folder; list them here rather than calling the practice absent:
- GitHub repository configuration, including branch protection rules on `trunk`, required status checks, and repository-level private vulnerability reporting options.
- Internal company systems referenced in records, including Linear issue descriptions (`WOOMOB-*`), internal Slack discussions (`#mobile-apps`), private company blogs (`automattlock.wordpress.com`), and ContextA8C MCP backend servers.
- HackerOne bug bounty history, vulnerability intake volume, triage times, and historical disclosures hosted on external portals.
- App Store Connect deployment dashboards, code-signing credentials, and private enterprise secrets managed in `.a8c-secrets/`.

## Audit by the catalog run

Audited 2026-11-26 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 357 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| Clone | checkout | First run failed: the repository uses Git LFS, not installed here. Rerun with the LFS filter turned off; pointer files are enough for records |
| 160 authors and 82,800 commits | `git log` | Confirmed |
| `AGENTS.md` forbids AI `Co-Authored-By` lines and any mention of AI in commits or pull requests | line 268 | Confirmed. The rule entered on 2026-10-21. In the six months to then, 995 AI co-author lines; in the 1,906 commits since, 14 |
| `README.md` claims Swift 5.7, Xcode 14, Circle CI, and Peril | read, `ls` | Confirmed stale: `.xcode-version` is 27.2, no `.circleci`, Danger runs the checks |
| Security route: HackerOne through `README.md` | line 141 | Confirmed. Private reporting is off |
| 300-line diff ceiling enforced by Danger | `Dangerfile`, `AGENTS.md` | Confirmed |
| Decision authority: a small group | GitHub API | Confirmed: the last 100 merges spread across a company team, the top merger at 23 |
| Agent role: routine | read | Confirmed; 9 rule files and 17 skills |
| The study changed no files | `git status` | Confirmed |

**Standing:** illustration for the AI policy entry (the no-attribution form adopted by a company team, with compliance visible in history) and counter-example for orientation (a README with four stale tool claims). Held for O (now run; see below).

## Followability run

Run 2026-11-26 with Antigravity
(gemini-3.8-flash-high) at the pinned commit. Status SUCCESS, no file
changes. About 162,400 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Code owners squads; core reviewers merge outside work | Found |
| 2. How a change gets accepted | Setup, pull request template, one review, size ceiling | Found |
| 3. Private security report | HackerOne, from `README.md` | Found |
| 4. Current and planned work | Version 26.1 and the unreleased entries in `RELEASE-NOTES.txt` | Found. Running release notes answer "now" |
| 5. What an agent reads first and must not do | `AGENTS.md`, rules, skills; no AI attribution | Found, with one stale tool name (Peril) |

**O marks:** contribution, security, continuation (running release notes), and agent instructions.
