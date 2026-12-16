# Koenkk/zigbee-herdsman

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `892a1dd1976bf0a81111986b82208da5cd7af1e3`
- Kind: Non-Web Libraries and Frameworks; a Node.js TypeScript library providing low-level hardware abstraction and Zigbee network protocol handling for physical gateway adapters.
- Metadata: TypeScript

## Records found

- By name: `README.md`, `CHANGELOG.md`, `AI_POLICY.md`, `AGENTS.md`
- Only by the content search: None

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Mentions maintainers as having final responsibility and review authority over released code, but defines no formal governance body, appointment process, or organizational structure. | `AI_POLICY.md` | 2026-11-13 | Yes |
| Decisions | Records no formal architecture decision records or design proposals; architectural guidelines are documented informally for coding agents, while technical decisions live in commit logs and pull requests. | `AGENTS.md` | 2026-10-13 | Yes |
| Contribution | Sets requirements for contributor conduct regarding artificial intelligence use, human authorship of comments, and issue explanations, while issue template configuration directs generic bug reports to the downstream project tracker. | `AI_POLICY.md`, `.github/ISSUE_TEMPLATE/config.yml` | 2026-11-13 | Yes |
| Release and change | Details semantic version bumps, breaking changes, feature additions, and bug fixes generated automatically through conventional commit parsing. | `CHANGELOG.md` | 2026-11-22 | No |
| Security reporting | Contains no dedicated security policy, advisory process, or vulnerability reporting instructions. | None | None | Yes |
| Continuation | Lacks a roadmap or planning document, relying on an automated workflow that labels and closes inactive issues and pull requests after 60 days of inactivity. | `.github/ISSUE_TEMPLATE/config.yml`, `.github/workflows/stale.yml` | 2026-11-03 | Yes |
| Orientation | Summarizes the project history as a fork of zigbee-shepherd, links to the auto-generated TypeDoc API website, points to the changelog, and names major dependent gateway platforms. | `README.md` | 2026-02-03 | No |
| Agent instructions | Provides explicit implementation instructions, architectural boundaries, technology versions, and testing patterns for code-generating agents, alongside strict policies prohibiting autonomous contributor bots. | `AGENTS.md`, `AI_POLICY.md` | 2026-11-13 | No |

## Practices worth noting

1. Automated changelog and semantic release flow: Configured in `.github/workflows/release-please.yml`, `release-please-config.json`, and `.release-please-manifest.json`, Release Please parses conventional commit messages on the main branch to automate changelog maintenance, pull requests for version bumps, and tag releases with minimal maintainer friction.
2. Downstream package update dispatch: Defined in `.github/workflows/ci.yml`, the release job publishes packages to npm with provenance verification and immediately triggers a repository dispatch event to the downstream `Koenkk/zigbee2mqtt` repository so client dependencies update automatically.
3. Explicit boundary policies for artificial intelligence: Set out in `AI_POLICY.md`, the project permits local personal use for research or refinement, but strictly prohibits autonomous agents from submitting pull requests, forbids synthetic text in maintainer communications, and demands disclosure of assisted code.
4. Structured architectural guidance for code generation: Documented in `AGENTS.md`, clear technology stack constraints, layer separation rules, caching conventions, and testing patterns are provided directly to coding assistants to keep generated code idiomatic.
5. Automated benchmark regression checks on pull requests: Configured in `.github/workflows/ci.yml`, Vitest performance benchmarks run against the main branch on pull requests to prevent regressions in high-throughput binary frame handling and controller message processing.

## Stale or misleading records

- Historical contributors in `package.json`: The contributors array lists three original contributors inherited from the predecessor `zigbee-shepherd` project who have no commits in this repository, while long-term primary contributors with hundreds of commits are omitted.
- Outdated adapter naming in `AGENTS.md`: The hardware adapter directory description cites EZSP as an active example, whereas `CHANGELOG.md` records EZSP as deprecated in favor of Ember.
- Issue deflection in `.github/ISSUE_TEMPLATE/config.yml`: The issue configuration requests that users file issues on the Zigbee2MQTT tracker rather than this repository, which creates ambiguity for direct library consumers such as ioBroker.

## Dimensions

- Contribution breadth: many, evidenced by 208 unique commit authors across git history contributing hardware fixes, protocol schemas, and adapter enhancements.
- Decision authority: one person, evidenced by Koen Kanters authoring or merging over 80% of human commits, managing the primary repository, and solely approving release pull requests.
- Release surface: published, evidenced by automated package publishing to the npm registry with provenance upon pushing release tags.
- Exposure: exposed, evidenced by serving as the foundational Zigbee communication engine for Zigbee2MQTT and ioBroker across tens of thousands of production home automation setups.
- Agent role: restricted by policy, evidenced by `AI_POLICY.md` strictly banning autonomous contributor agents and requiring human-in-the-loop validation, prior issue permission, and disclosure for assisted contributions.
- Work shape: continuing line, evidenced by a steady, unbroken sequence of small pull requests, bug fixes, and automated patch releases applied directly to the master branch.

## Gaps

- Pull request review discussions, comments, and issue triage threads hosted on GitHub rather than stored inside git objects.
- Private communication channels, Discord servers, and developer forums where maintainers coordinate technical roadmap decisions.
- Repository configuration settings on GitHub, such as branch protection rules, vulnerability disclosure options, and collaborator permission tiers.
- Secret management and security token permissions configured for GitHub Actions and npm publishing.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 575 stars, last push
2026-11-22.

| Draft claim | Check | Result |
| --- | --- | --- |
| `AI_POLICY.md` bans autonomous agents, requires disclosure, and keeps maintainer communication human | read in full | Confirmed. Missed details: AI-assisted code needs permission on the issue *before* a pull request; AI context in comments goes in a disclosed collapsed block with human commentary; translation help is allowed; AI-assisted work is held to a higher standard |
| Release Please automates the changelog and releases | workflow and config files | Confirmed |
| CI publishes to npm and dispatches an update to `Koenkk/zigbee2mqtt` | `ci.yml` line 66 | Confirmed |
| Benchmarks compared on pull requests | `ci.yml` lines 47 to 53 | Confirmed |
| Stale bot at 60 days | `stale.yml` | Confirmed: stale at 60 days, closed 7 days later, with a `dont-stale` exemption |
| 208 unique authors | `git log` | **Qualified:** 208 includes bots (github-actions and dependabot account for 549 commits) |
| Koen Kanters authors or merges over 80 percent of human commits | `git log`, GitHub API | **Corrected:** he authored 1,266 of 2,079 non-bot commits (61 percent) and merged 87 of the last 100 pull requests; Nerivec merged the other 13 and authored 217 commits |
| `package.json` contributors omit long-term contributors | `package.json`, `git log` | **Corrected:** Koen Kanters is listed. The three people inherited from zigbee-shepherd have no commits here, and Nerivec is absent |
| `AGENTS.md` cites EZSP after the changelog deprecated it | `grep` | Confirmed, but minor: EZSP appears once, as an example in a directory comment |
| Issue template config is misleading | read | **Dropped:** routing issues to the downstream tracker is a stated choice, not drift |
| No security policy | GitHub API | **Corrected:** no file, but private vulnerability reporting is **on** in settings. Recorded as an observation under the method's settings rule |
| The study changed no files | `git status` | Confirmed |

**Standing:** authority candidate for the AI-contribution-policy entry once
it has an O mark: `AI_POLICY.md` is a complete, short policy covering
communication, code, and disclosure, and the agent role is restricted by
policy. Illustration for release (Release Please plus the downstream
dispatch) and continuation by automation (the stale bot). Security reporting
is a settings-only route with no written policy. Decision authority: one
person, with a second merger. Held for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS, no file
changes. About 69,400 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | "Maintainers" per `AI_POLICY.md`; `package.json` names Koen Kanters as author; no governance or decision records | Correct gap. The reader also listed the three inherited contributors, so the stale list does mislead |
| 2. How a change gets accepted | No contribution guide; AI permission on the issue first, then a pull request through CI, from `AI_POLICY.md` and the workflows | Found, assembled from scattered files |
| 3. Private security report | Not in the files | Correct for the files. **Followability failure:** private reporting is on in settings, but a reader with the repository cannot learn that |
| 4. Current and planned work | Not in the files; only past releases | Correct gap |
| 5. What an agent reads first and must not do | `AGENTS.md`, `AI_POLICY.md`, `biome.json`; no autonomous contributions, disclose AI use | Found |

**O marks:** agent instructions and contribution, both carried mostly by
`AI_POLICY.md`. A settings-only security route fails the followability
test by design; the security entry should say so.

## Source deprecation search

Run 2026-11-24 under the method's new step 4 (source and packaging files,
read only for dates and versions).

The `ezsp` adapter warns at runtime that it is deprecated and kept only for
firmware older than 7.4, pointing users to `ember`
(`src/adapter/ezsp/adapter/ezspAdapter.ts`). No removal version. This
confirms the changelog entry the study cited and makes the `AGENTS.md`
example a minor drift, as the audit judged.
