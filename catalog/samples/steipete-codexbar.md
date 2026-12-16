# steipete/CodexBar

Batch 1 sample (candidate 5), drafted by DeepSeek (chat, web search on)
over two passes on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: fb5adb1a53ef4e30bb6e76405c470d92de2103ac, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/
- Kind: Application Software; a macOS menu bar app for AI coding-provider usage and limits, with a bundled CLI and a Linux desktop companion
- Metadata: Swift 6 with SwiftUI and AppKit, plus a Qt 6 Linux companion; repository created 2025-11-16; about 23,611 stars and 2,302 forks as of 2026-12-07
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API lists 429 distinct accounts across its first five pages. This disagrees with the sourcing expectation of one. Agent authorship is not separately identified by the API; agent use is visible in the instructions and skills, not in the contributor count.
  - Decision authority: one person; evidence: AGENTS.md records an "owner ruling, #2733"; the head commit is authored by Peter Steinberger on 2026-12-06
  - Release surface: published; evidence: the README install section points to GitHub Releases, a Homebrew cask, and Linux desktop archives
  - Exposure: low; evidence: the README describes a local menu bar app that reuses existing provider sessions and states that no passwords are stored
  - Agent role: routine; evidence: AGENTS.md carries detailed build, test, release, and safety instructions, and three skill files under .agents/skills cover read-only usage, live QA, and release work
  - Work shape: continuing line; evidence: CHANGELOG.md records 0.85.1 Unreleased and 0.85.0 dated 2026-11-21, and the head commit on 2026-12-06 records landed 0.85.1 changes

## Signals

OpenSSF Best Practices badge: no CodexBar project was found on bestpractices.dev.

ossrules.md listing: not found (gate-verified; a model-usage skill page references the CodexBar CLI but is not a listing of this project).

Foundation status: none verified.

No signal covers any layer, so every layer below stands as Illustration.

## Layers

### Agent instructions

Records: [AGENTS.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/AGENTS.md) (55 lines at the pinned commit, covering project structure, build and test commands, coding style, testing cautions, commit and PR rules, and agent notes); [.agents/skills/codexbar/SKILL.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/.agents/skills/codexbar/SKILL.md) (read-only provider usage inspection through the bundled CLI, no writes and no auth changes; gate spot check confirms the file opens with "No writes" and "Never mutate config/auth"); [.agents/skills/qa-test/SKILL.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/.agents/skills/qa-test/SKILL.md) (live provider matrix checks, config validation and backup, menu proof, 1Password secret handling); [.agents/skills/release-codexbar/SKILL.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/.agents/skills/release-codexbar/SKILL.md) (release preparation: repo state, version, tag, changelog, release script, credentials through 1Password references, never printing key material)

Practice: AGENTS.md tells agents which module trees matter, how to run focused and full tests, when to avoid Keychain-prompting validation, how to format commits and PRs, and where release authority sits. It routes release work to .github/workflows/release.yml and docs/RELEASING.md, and it says agents must not add dependencies or tooling without confirmation. It also records a product constraint from an "owner ruling, #2733" about Claude statusLine data. The three skills narrow agent work further: read-only usage inspection, live QA with explicit secret-handling rules, and release preparation under CI ownership.

Why it seems to work: The guide is concrete about commands and forbidden actions, so an agent can build, test, and hand off without guessing about release ownership or destructive validation. The no-go list around Keychain prompts and live provider probes is unusually specific and appears aimed at preventing real account access during routine work. The skills route each kind of work to a separate procedure rather than leaving it in one large file.

Scale fit and cost: It fits a fast-moving single app with heavy CI and multiple agent workflows, but it carries maintenance cost because it names exact scripts, paths, and CI behavior that can drift. Three separate skills add clarity but also add files to keep aligned with AGENTS.md.

Currency: Stale by the catalog's test. AGENTS.md last changed on 2026-10-16, while CHANGELOG.md records release 0.85.0 on 2026-11-21 and the head commit on 2026-12-06 records 0.85.1 changes: recorded activity has moved past the guide's last change.

### Governance and roles

Records: [AGENTS.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/AGENTS.md) contains the only explicit authority statement read in this pass, an "owner ruling, #2733". The root contents listing has no GOVERNANCE, CONTRIBUTING, or SECURITY file (the SECURITY.md absence is gate-verified).

Practice: Authority appears personal rather than documented in a governance file. AGENTS.md references an owner decision, and the head commit is authored by Peter Steinberger. There is no written succession rule, maintainer list, or decision process in the files read.

Why it seems to work: A single owner can make and record decisions quickly, and AGENTS.md can carry the owner's rulings into agent behavior without a separate governance document.

Scale fit and cost: This is cheap at one-person scale and fits rapid release work, but it is fragile if the owner is unavailable and gives agents little written guidance on authority beyond the release and validation boundaries.

Currency: Cannot be assessed. No dated current governance record was found; the only dated fork record seen is historical (docs/FORK_ROADMAP.md, labelled a historical January 2026 fork roadmap).

### Continuation

Records: [docs/TODO.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/docs/TODO.md) (a short compatibility backlog note about legacy Claude quota fields and what a future retirement would need to name); [docs/FORK_ROADMAP.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/docs/FORK_ROADMAP.md) (explicitly labelled a historical January 2026 fork roadmap, not the current product plan). No root-level ROADMAP or STATUS file appears in the root contents listing.

Practice: Current continuation is carried mainly by release notes, the changelog, and the issue and pull-request flow, not by a standing project-wide roadmap. docs/TODO.md preserves a narrow technical constraint for future grooming. The fork roadmap preserves old phases and completion claims as context only.

Why it seems to work: A release-driven project can track work through changelog entries and pull requests without maintaining a separate roadmap; when a branch needed coordination, a written plan was produced and later marked historical.

Scale fit and cost: Release-note continuation is cheap and stays close to actual work, but it gives less forward visibility than a roadmap. A short TODO note is low cost, while a stale roadmap costs reader attention unless it is clearly labelled historical, which this one is.

Currency: Cannot be assessed. docs/TODO.md is undated on the opened page, and docs/FORK_ROADMAP.md is explicitly historical. No current dated plan record was found.

### Release and change, scan level

Records: [CHANGELOG.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/CHANGELOG.md) (top entries 0.85.1 Unreleased and 0.85.0 dated 2026-11-21; the 0.85.1 heading is gate-verified); [docs/RELEASING.md](https://github.com/steipete/CodexBar/blob/fb5adb1a53ef4e30bb6e76405c470d92de2103ac/docs/RELEASING.md) (the CI release process guide)

Practice: CHANGELOG.md records user-facing additions, fixes, and changes by version. docs/RELEASING.md says CI owns publication, releases happen only when explicitly requested, a signed annotated tag is required, a dry run is the default dispatch, and publication verifies uploaded bytes before updating the GitHub Release, Sparkle appcast, and Homebrew tap.

### Security reporting, scan level

Records: No SECURITY.md exists at the pinned commit (gate-verified).

Practice: No in-repo security reporting route was observed; private vulnerability reporting in settings was not checked.

- Followability: not run in this pass.
- Observed vs claimed: The README claims a privacy-first local app that does not store passwords and reuses existing provider sessions. The files show opt-in cookie reuse, explicit Keychain-prompt controls, and agent instructions that forbid routine live-account validation. These claims are consistent with the files read, but they remain project claims. The fork roadmap claims phases and completion, while its own summary says it is historical and not the current product plan.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. Private vulnerability reporting settings were not checked. The full CHANGELOG history was not read, only the top entries. Orientation material beyond the README was not studied.
