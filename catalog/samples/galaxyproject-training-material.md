# galaxyproject/training-material

Drafted by: Antigravity (gemini-3.8-flash-high). Unverified draft for audit.

- Commit: `2372a1c2ac0595c08365fab5fd9c08f932fde0a1`
- Kind: Documentation; collection of scientific tutorials, slide decks, assessment materials, and curriculum pathways for the Galaxy platform, built and published as a static website.
- Metadata: Ruby (Jekyll site generation engine and custom plugins), JavaScript (Node.js utility dependencies and search indexing), and Python (utility maintenance scripts).

## Records found

- By name: `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `CODEOWNERS`, `SECURITY.md`, `editorial-board.md`, `AGENTS.md`, `AI-policy.md`, `.github/pull_request_template.md`, `topics/contributing/maintainer.md`, and `topics/contributing/community.md`.
- Only by the content search: `about.md`, `learning-pathways/onboarding-contributing.md`, `topics/contributing/faqs/gtn-adr.md`, `topics/contributing/faqs/gtn-adr-template.md`, `topics/contributing/faqs/gtn-adr-images.md`, `topics/contributing/faqs/gtn-adr-jekyll.md`, `topics/community/faqs/governance_structure.md`, `topics/community/faqs/governance_gcb.md`, `topics/community/faqs/governance_gcb_join.md`, `topics/community/faqs/maintainer_home.md`, `topics/community/faqs/community_home.md`, and `topics/community/tutorials/sig_define/tutorial.md`.

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Distribute maintenance across topic-specific editorial boards, assign codeownership for foundational infrastructure to core maintainers, and map community governance to the broader Galaxy Executive, Technical, and Community Boards. | `CODEOWNERS`, `editorial-board.md`, `topics/contributing/maintainer.md`, `topics/community/faqs/governance_structure.md`, `topics/community/faqs/governance_gcb.md`, `topics/community/faqs/governance_gcb_join.md` | 2026-10-26 | Yes: election, rotation, and appointment rules for topic editors and steering boards are omitted from repository records. |
| Decisions | Standardize architectural decision documentation using an Architectural Decision Record template and preserve historical technical trade-offs prioritizing learner and contributor usability over developer convenience. Source code and package manifests contain no deprecation schedules (`grep -rni 'deprecat' _plugins bin package.json Gemfile`). | `topics/contributing/faqs/gtn-adr.md`, `topics/contributing/faqs/gtn-adr-template.md`, `topics/contributing/faqs/gtn-adr-images.md`, `topics/contributing/faqs/gtn-adr-jekyll.md` | 2024-12-12 | Yes: only four ADR records exist (`grep -rn 'area: adr' topics/contributing/faqs/ \| wc -l`), with broader development decisions recorded informally in review threads. |
| Contribution | Provide guidelines for adding and editing material through browser or local environments, set behavioral standards under the Galaxy Code of Conduct, mandate strict generative AI boundaries, and require contributor confirmation checklists on pull requests. | `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `AI-policy.md`, `.github/pull_request_template.md`, `topics/contributing/community.md` | 2026-10-27 | No |
| Release and change | Execute continuous deployment of the main branch to production, run nightly synchronizations, and automate monthly archive builds that deploy timestamped releases to Amazon S3 while generating GitHub release entries. | `.github/workflows/deploy.yml`, `.github/workflows/monthly-release.yml`, `SECURITY.md` | 2026-11-02 | Yes: release automation is codified entirely in GitHub Actions rather than documented in a prose release policy, while security documentation claims the project lacks a managed release cycle. |
| Security reporting | Designate GitHub private vulnerability reporting as the official contact method, set an acknowledgment target within 5 European business days (`grep -o '[0-9]\+ business days' SECURITY.md`), and explain that client-side static rendering minimizes user vulnerability exposure. | `SECURITY.md` | 2026-10-26 | Yes: repository-level private reporting settings and security advisory records cannot be inspected from the local folder. |
| Continuation | Provide maintainers with automated dashboards monitoring tutorial freshness and feature adherence across topics, and channel long-term roadmap priorities through Galaxy Special Interest Groups and governance boards. No deprecation schedules or removal versions exist in source code or packaging files. | `topics/community/faqs/maintainer_home.md`, `topics/community/tutorials/sig_define/tutorial.md` | 2024-12-20 | Yes: the repository does not maintain an in-tree roadmap document, active milestone plan, or backlog file. |
| Orientation | Introduce project scope, organizational history, pedagogical goals, and an incremental onboarding curriculum that guides newcomers through small typo corrections, attribution metadata additions, and complete tutorial authorship. | `README.md`, `about.md`, `learning-pathways/onboarding-contributing.md`, `topics/community/faqs/community_home.md` | 2026-10-27 | No |
| Agent instructions | Prohibit generative AI tools from creating educational prose, announcements, or pull request descriptions, restrict agent assistance strictly to framework code in specific directories, mandate human understanding and disclosure, and require attribution trailers on git commits. | `AGENTS.md`, `AI-policy.md` | 2026-10-27 | No |

## Practices worth noting

1. Bounded generative AI contribution policy enforced by agent instructions: `AI-policy.md` and `AGENTS.md` establish clear distinctions between human-authored educational prose (where artificial intelligence is prohibited to preserve diverse pedagogical voices, avoid review fatigue, and maintain factual reliability) and tooling infrastructure code (where assisted development is permitted with mandatory commit trailers and contributor responsibility).
2. Architectural Decision Records embedded within contributor documentation: `topics/contributing/faqs/gtn-adr.md`, `topics/contributing/faqs/gtn-adr-template.md`, `topics/contributing/faqs/gtn-adr-images.md`, and `topics/contributing/faqs/gtn-adr-jekyll.md` capture architectural choices alongside their explicit trade-offs and decision drivers, establishing that contributor convenience takes precedence over software engineering trends.
3. Federated topic maintainership linked directly to automated review assignment: `editorial-board.md` and `CODEOWNERS` distribute domain reviews across 60 topic maintainers (`grep -v '^#' CODEOWNERS | grep -o '@[a-zA-Z0-9_-]\+' | sort -u | wc -l`) across 30 topic areas (`find topics -mindepth 1 -maxdepth 1 -type d | wc -l`), while reserving shared website plugins and layouts for 3 core maintainers (`grep -E '^(assets|bin|metadata|_layouts|_includes|_plugins)/' CODEOWNERS | grep -o '@[a-zA-Z0-9_-]\+' | sort -u | wc -l`).
4. Structured contributor onboarding modeled as a learning pathway: `learning-pathways/onboarding-contributing.md` organizes repository orientation into a progression of educational modules, guiding novices from basic platform navigation to minor error corrections, contributor profile setup, local preview rendering, and full tutorial authoring.
5. Dual cadence deployment architecture: `.github/workflows/deploy.yml` and `.github/workflows/monthly-release.yml` combine continuous deployment on every merge to the main branch with scheduled monthly snapshots deployed to Amazon S3 and tagged as historical releases.

## Stale or misleading records

- `SECURITY.md` (last modified 2026-10-26) states that the site does not go through any sort of managed release cycle, unlike Galaxy. In contrast, `.github/workflows/monthly-release.yml` (last modified 2026-11-02) executes a scheduled workflow on the first day of each month that compiles an archive build, deploys it to Amazon S3, and creates an official GitHub release with release notes. The repository contains 23 monthly date tags for the years 2025 and 2026 (`git tag -l | grep -E '^202[56]-' | wc -l`).

## Dimensions

- Contribution breadth: many. The repository records 577 unique git authors across history (`git log --format='%aN' | sort -u | wc -l`), 37,827 total commits (`git rev-list --count HEAD`), and 706 community contributors listed in `CONTRIBUTORS.yaml` (`grep -c '^[a-zA-Z0-9_-]\+:' CONTRIBUTORS.yaml`).
- Decision authority: a small group. While review of pedagogical topics is distributed across 60 topic editorial board members (`grep -v '^#' CODEOWNERS | grep -o '@[a-zA-Z0-9_-]\+' | sort -u | wc -l`), core framework files, plugins, layouts, and repository automation are restricted in `CODEOWNERS` to a small group of 3 maintainers (`grep -E '^(assets|bin|metadata|_layouts|_includes|_plugins)/' CODEOWNERS | grep -o '@[a-zA-Z0-9_-]\+' | sort -u | wc -l`). High-level community alignment is coordinated across broader Galaxy governance boards (`topics/community/faqs/governance_structure.md`).
- Release surface: deployed. The repository continuously deploys a static website to production on merges to the main branch via `.github/workflows/deploy.yml` and archives monthly snapshots to Amazon S3 via `.github/workflows/monthly-release.yml`. No packages or library binaries are published to Gem or npm registries.
- Exposure: low. The site publishes static documentation, tutorials, and client-side web assets. As explained in `SECURITY.md`, the platform runs no dynamic server-side application logic, manages no sensitive authentication databases, and processes no untrusted external user input.
- Agent role: restricted by policy. As mandated in `AI-policy.md` and `AGENTS.md`, artificial intelligence agents are forbidden from writing instructional prose, learning pathways, event notices, or GitHub pull request descriptions. Agents may only assist with technical framework code in `bin/` and `_plugins/` under human accountability and with explicit commit trailer disclosure.
- Work shape: accumulating records. The repository functions as an expanding educational knowledge base, steadily adding and updating domain tutorials, slides, and exercises across 30 topic directories (`find topics -mindepth 1 -maxdepth 1 -type d | wc -l`) over 37,827 historical commits (`git rev-list --count HEAD`).

## Gaps

- GitHub repository settings: branch protection rules, required review approvals, pull request merge strategies, and team permission assignments cannot be inspected from the local filesystem.
- Vulnerability management infrastructure: GitHub private vulnerability reporting enablement, security advisory history, and incoming reports are not stored in the repository tree.
- Issue and task backlog: active issue discussions, pull request review comments, community questions, and project milestone boards reside on GitHub, Google Drive, or Matrix chat rooms and are not mirrored locally.
- Governance board mechanics: operational bylaws, election protocols, and meeting minutes for the Galaxy Executive Board, Galaxy Technical Board, and Galaxy Community Board are managed externally on `galaxyproject.org` and Google Docs.

## Audit by the catalog run

Audited 2026-11-26 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 370 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| 577 authors and 37,827 commits | `git log` | Confirmed |
| `AI-policy.md` and `AGENTS.md`: no AI in teaching prose or pull request text; agents only on framework code, with a commit trailer | read, `AGENTS.md` 69 | Confirmed. The guide asks for `assisted-by: {model}`; no commit carries one |
| Four ADRs in the contributor FAQ | `grep` | Confirmed |
| `SECURITY.md` says there is no managed release cycle; a monthly release workflow made 23 tags | read, `git tag` | Confirmed |
| Security route: GitHub private reporting, acknowledgment within five business days | `SECURITY.md` 17 | **The route is broken:** private reporting is **off** for this repository, so the linked form does not accept reports |
| Editorial boards and code owners spread review across 60 accounts | `grep` | Confirmed |
| Exposure: low | read | Kept; a static site |
| The study changed no files | `git status` | Confirmed |

**Standing:** illustration for the AI policy entry (a split by kind of work: prose banned, framework code allowed) and the clearest counter-example yet for security reporting: a written route that the platform setting does not back. Held for O (now run; see below).

## Followability run

Run 2026-11-26 with Antigravity
(gemini-3.8-flash-high) at the pinned commit. Status SUCCESS, no file
changes. About 103,800 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Editorial boards, code owners, Galaxy governance boards | Found |
| 2. How a change gets accepted | Browser or local edits, checklist, AI limits | Found |
| 3. Private security report | GitHub private reporting through `SECURITY.md` | Found as written, but **the route is dead**: the setting is off |
| 4. Current and planned work | Not in the files | Correct gap |
| 5. What an agent reads first and must not do | `AGENTS.md` and `AI-policy.md` | Found |

**O marks:** contribution and agent instructions. Security is found as written but broken in practice.
