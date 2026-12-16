# ArcadeDB/arcadedb

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `3439a63fe6c6897799e1e7c9faf75f59bbcd715a`
- Kind: System Software; a multi-model transactional database management system providing graph, document, vector, and search capabilities.
- Metadata: Java (primary implementation requiring Java 21 or later), with JavaScript and TypeScript (Studio web interface and end-to-end browser tests), Python, Go, and C# (multi-language protocol validation harnesses).

## Records found

- By name:
  - `GOVERNANCE.md`
  - `CONTRIBUTING.md`
  - `SECURITY.md`
  - `README.md`
  - `NOTICE`
  - `ATTRIBUTIONS.md`
  - `PLUGINS.md`
  - `CLAUDE.md`
  - `engine/CLAUDE.md`
  - `ha-raft/CLAUDE.md`
  - `studio/CLAUDE.md`
  - `.github/pull_request_template.md`
  - `.github/ISSUE_TEMPLATE.md`
  - `package/README-BUILDER.md`
  - `package/release-prompt.txt`
  - `docs/release-26.11.1.md`
  - `docs/release-26.12.1.md`
- Only by the content search:
  - `.claude/skills/census-tests/SKILL.md`
  - `.claude/skills/pr-review-surfaces/SKILL.md`
  - `.claude/skills/engine-concurrency/SKILL.md`
  - `claude-plugin/README.md`
  - `claude-plugin/skills/arcadedb/SKILL.md`
  - `bolt/SERVER_IDENTITY.md`
  - `bolt/conformance/COMPATIBILITY.md`
  - `docs/multitenant.md`
  - `docs/native-image.md`
  - `docs/superpowers/plans/2026-10-19-columnar-faceting-0-roadmap.md`
  - `docs/superpowers/plans/2026-11-17-continuous-performance-tracking-phase1.md`
  - `docs/superpowers/plans/2026-11-23-perf-tracking-phase2-foundation.md`
  - `docs/superpowers/specs/2026-10-18-columnar-faceting-design.md`
  - `docs/superpowers/specs/2026-10-28-columnar-faceting-overview.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Commits the project to remain open source forever under Apache 2.0; intentionally rejects Contributor License Agreements (CLAs) to fragment copyright across contributors so no single party can relicense the code; states the business model relies on support rather than core feature restrictions. | `GOVERNANCE.md`, `README.md` | 2026-03-11 (`GOVERNANCE.md`), 2026-11-11 (`README.md`) | Formal steering committee composition, voting procedures, committer rights, and role promotion rules are not documented. |
| Decisions | Records architectural choices including hardcoded Neo4j driver compatibility handshakes, bucket-per-tenant isolation designs, columnar faceting specifications, and programmatic API deprecations. | `bolt/SERVER_IDENTITY.md`, `docs/multitenant.md`, `docs/superpowers/specs/2026-10-28-columnar-faceting-overview.md`, `PLUGINS.md`, `integration/src/main/java/com/arcadedb/integration/misc/IntegrationUtils.java` | 2026-07-03 (`bolt/SERVER_IDENTITY.md`), 2026-07-30 (`docs/multitenant.md`), 2026-11-06 (`docs/superpowers/specs/2026-10-28-columnar-faceting-overview.md`), 2026-11-10 (`PLUGINS.md`), 2025-12-05 (`integration/.../IntegrationUtils.java`) | No centralized Architecture Decision Record (ADR) directory; design choices reside across ad-hoc markdown files, superpower specifications, and code comments. |
| Contribution | Sets contribution rules under Apache 2.0 without a CLA; requires bug reproduction scripts or test cases; redirects new features to discussion boards before code is written; specifies third-party license allowlists and SPDX tagging; rejects purely cosmetic pull requests; provides local build commands. | `CONTRIBUTING.md`, `.github/pull_request_template.md`, `.github/ISSUE_TEMPLATE.md` | 2026-10-08 (`CONTRIBUTING.md`), 2023-11-29 (`.github/pull_request_template.md`), 2023-11-29 (`.github/ISSUE_TEMPLATE.md`) | Code formatting automation in CI is partial; Prettier enforcement is restricted to files carrying an explicit pragma. |
| Release and change | Collects breaking changes, migration instructions, and bug fixes into living release documents during each development cycle; defines a modular distribution assembly script; provides an LLM prompt template for generating GitHub release announcements. | `docs/release-26.12.1.md`, `docs/release-26.11.1.md`, `package/README-BUILDER.md`, `package/release-prompt.txt` | 2026-11-22 (`docs/release-26.12.1.md`), 2026-11-04 (`docs/release-26.11.1.md`), 2026-10-20 (`package/README-BUILDER.md`), 2025-07-08 (`package/release-prompt.txt`) | Tagging authority, key signing protocols, and specific calendar release cadences are not recorded in prose records. |
| Security reporting | Mandates private disclosure via GitHub Security Advisories or private email; establishes response timelines (acknowledgement within 3 business days, initial assessment within 10 business days); lists in-scope components; documents explicit dependency triage rules (explaining why development-scope dependencies are auto-dismissed for algorithmic complexity and why Meterian security scanner checks do not block CI). | `SECURITY.md` | 2026-07-31 (`SECURITY.md`) | Private vulnerability advisory history and repository-level GitHub security settings cannot be inspected locally. |
| Continuation | Tracks forward progress using staged roadmaps with go/no-go gates for upcoming major capabilities (such as columnar faceting and performance tracking); records work-in-progress release notes for unreleased versions; documents deprecated code slated for eventual removal. | `docs/superpowers/plans/2026-11-23-perf-tracking-phase2-foundation.md`, `docs/superpowers/plans/2026-10-19-columnar-faceting-0-roadmap.md`, `docs/release-26.12.1.md`, `docs/native-image.md`, `integration/src/main/java/com/arcadedb/integration/misc/IntegrationUtils.java` | 2026-11-23 (`docs/superpowers/plans/...foundation.md`), 2026-11-07 (`docs/superpowers/plans/...roadmap.md`), 2026-11-22 (`docs/release-26.12.1.md`), 2026-11-13 (`docs/native-image.md`), 2025-12-05 (`integration/.../IntegrationUtils.java`) | No general product-wide roadmap document exists; future initiatives are divided into individual superpower plans and issue milestones. |
| Orientation | Explains the architecture, low-level Java philosophy, transaction and storage engines, multi-language driver compatibility, testing suite tiers, plugin loading, and third-party legal attributions. | `README.md`, `NOTICE`, `ATTRIBUTIONS.md`, `PLUGINS.md`, `bolt/conformance/COMPATIBILITY.md` | 2026-11-11 (`README.md`), 2026-10-23 (`NOTICE`), 2026-11-05 (`ATTRIBUTIONS.md`), 2026-11-10 (`PLUGINS.md`), 2026-11-23 (`bolt/conformance/COMPATIBILITY.md`) | A unified architectural map covering the interactions between all eighteen reactor Maven modules is missing. |
| Agent instructions | Directs AI agents with strict test-driven development procedures, explicit third-party license allowlists, low-level performance guidelines, response formatting rules (such as banning em dashes), PR bot review surfaces, dedicated subsystem pitfalls, thread pool inventories, and census test rules. | `CLAUDE.md`, `engine/CLAUDE.md`, `ha-raft/CLAUDE.md`, `studio/CLAUDE.md`, `.claude/skills/pr-review-surfaces/SKILL.md`, `.claude/skills/census-tests/SKILL.md`, `.claude/skills/engine-concurrency/SKILL.md`, `claude-plugin/skills/arcadedb/SKILL.md` | 2026-11-20 (`CLAUDE.md`), 2026-11-23 (`engine/CLAUDE.md`), 2026-11-23 (`ha-raft/CLAUDE.md`), 2026-10-30 (`studio/CLAUDE.md`), 2026-11-23 (`.claude/skills/pr-review-surfaces/SKILL.md`), 2026-11-20 (`.claude/skills/census-tests/SKILL.md`), 2026-11-06 (`.claude/skills/engine-concurrency/SKILL.md`), 2026-11-02 (`claude-plugin/skills/arcadedb/SKILL.md`) | None; agent instructions are maintained with exceptional depth and clear subsystem boundaries. |

## Practices worth noting

1. Subsystem pitfall documentation for agents (`engine/CLAUDE.md`, `ha-raft/CLAUDE.md`): Rather than providing generic code summaries, these files document domain invariants and architectural traps that the code does not reveal or actively misleads engineers about (such as why Raft replay position comes strictly from Ratis snapshot markers rather than the applied-index JSON file, and why page conflict merges operate at page granularity rather than record granularity).
2. De-noised security scanning policy (`SECURITY.md`): The policy explains the exact reasoning behind automated scanner behavior, detailing why development-scope dependencies are auto-dismissed for algorithmic complexity and resource exhaustion, while runtime dependencies are strictly gated and Meterian scans run non-blocking to prevent alert fatigue.
3. Architectural enforcement via byte-code census tests (`.claude/skills/census-tests/SKILL.md`): The project runs automated census tests that inspect compiled classes and call sites across modules, failing the build if forbidden patterns (such as mocking concrete server classes, bypassing dedicated thread pools, or omitting query registrations) are introduced.
4. Living release changelogs (`docs/release-26.11.1.md`, `docs/release-26.12.1.md`): Release documentation, migration notes, and breaking behavior adjustments are documented incrementally as PRs land during active development rather than being retroactively compiled at release tag time.
5. Structural licensing guarantee via copyright fragmentation (`GOVERNANCE.md`): By intentionally avoiding Contributor License Agreements and accepting contributions strictly under Apache 2.0 Section 5, the project ensures copyright remains distributed among contributors, legally preventing any single founder or entity from unilaterally relicensing the code to a restrictive license.

## Stale or misleading records

- `package/release-prompt.txt`: The template hardcodes `Variables: - Release: 25.6.1` (last changed `2025-07-08` via `git log -1 --format=%cs -- package/release-prompt.txt`), whereas current release documents track `26.11.1` and `26.12.1` (`docs/release-26.11.1.md` and `docs/release-26.12.1.md`), and the project descriptor specifies `26.12.1-SNAPSHOT` (`pom.xml` line 30).
- `CONTRIBUTING.md`: Line 87 cites `25.1.1-SNAPSHOT` as the example target directory for fresh snapshot builds, predating the current 26.x versioning sequence.

## Dimensions

- Contribution breadth: a few. While 79 unique author names appear over the repository lifetime (`git log --format='%aN' | sort -u | wc -l`), and 47 authors committed during 2026 (`git shortlog -sn --no-merges --since="2026-01-01" | wc -l`), activity is concentrated: founder Luca Garulli authored 7,561 commits under `lvca` and `Luca Garulli` (4,209 as `lvca` and 3,352 as `Luca Garulli`), Roberto Franchini authored 1,921 commits (1,797 as `Roberto Franchini` and 124 as `robfrank`), Dependabot authored 2,095 commits, and Shaun Patterson authored 283 commits (`git shortlog -sn --no-merges | head -n 8`).
- Decision authority: one person. Founder Luca Garulli personally authors major architectural plans (for example `docs/multitenant.md`, whose header marks it an approved design by `@lvca` with its decisions recorded in the file), controls 7,561 of the 15,384 total repository commits (commit count from `git rev-list --count HEAD`), and enforces human review over git commits (`CLAUDE.md` line 48 tells agents not to commit, because the maintainer commits after review).
- Release surface: published. Software releases are packaged and published as library jars to Maven Central, multi-architecture container images to Docker Hub, and binary distribution archives (tar.gz and zip) via GitHub Releases (`pom.xml`, `.github/workflows/mvn-release.yml`, and `package/README-BUILDER.md`).
- Exposure: exposed. ArcadeDB is a network-facing database engine that accepts untrusted network queries across multiple protocols (HTTP, Bolt, Postgres, Redis, Mongo, Gremlin, and gRPC), executes user-submitted code and queries, manages persistent disk structures, and enforces multi-tenant boundary isolation.
- Agent role: routine. Comprehensive agent instructions exist at the repository root and across core modules (`CLAUDE.md`, `engine/CLAUDE.md`, `ha-raft/CLAUDE.md`, and `studio/CLAUDE.md`). Agents are routinely employed under strict test-driven development workflows, bounded by dedicated skills and census tests, with human maintainer review required before changes land in git.
- Work shape: continuing line, ordered pipeline, and accumulating records. The project advances along an active release train (`26.11.1`, `26.12.1`), coordinates large feature sets through ordered pipelines with explicit phase gates and dependencies (`docs/superpowers/plans/2026-10-19-columnar-faceting-0-roadmap.md`), and accumulates compatibility and release evidence (`bolt/conformance/COMPATIBILITY.md`, `docs/release-26.12.1.md`).

## Gaps

- GitHub repository configuration settings, including branch protection rules, required status checks, and private security advisory drafts, are stored outside the local repository tree and cannot be verified from git files.
- Private communication and coordination channels, including security vulnerability emails sent to `support@arcadedb.com`, private maintainer discussions, and external issue trackers, cannot be observed.
- Official committer nomination and promotion records are absent from repository prose.

_Audit note: two direct quotations in the draft's Dimensions section were
replaced with paraphrases, following the catalog's no-quotes rule._

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 1,263 stars, last push
2026-11-23. This is the first draft made with the fixed study prompt: every
number names its command, and the audit found no wrong count.

| Draft claim | Check | Result |
| --- | --- | --- |
| `GOVERNANCE.md` promises the project stays open source, with no CLA so copyright stays spread across contributors | read (25 lines) | Confirmed. It is a licensing guarantee, not a governance structure: no roles or decision rules |
| `SECURITY.md`: advisories or email, 3 and 10 business-day targets, scanner triage rules | read (127 lines) | Confirmed |
| Root `CLAUDE.md` forbids agent commits and em dashes; subsystem `CLAUDE.md` files and `.claude/skills/` | read | Confirmed (line 48 and line 4) |
| `release-prompt.txt` still names release 25.6.1 | `grep` | Confirmed: a prompt template for writing release notes with an LLM, last changed 2025-07-08 |
| `CONTRIBUTING.md` line 87 names `25.1.1-SNAPSHOT` | `grep` | **Qualified:** the line is 107, and the text presents the version as an example. Minor |
| 79 author names, 15,384 commits; Luca Garulli 7,561 under two names | `git log`, `git rev-list` | Confirmed |
| Decision authority: one person | GitHub API, last 100 merged | **Corrected:** robfrank merged 48, lvca 31, and automation 21. Two people decide day to day, with the founder writing the major designs. Set to **a small group** |
| Contribution breadth: a few | `git log` | Kept: 79 names, but two people and Dependabot account for most commits |
| Private reporting | GitHub API | **On**, and also written in `SECURITY.md` |
| The study changed no files | `git status` | Confirmed |

**Missed by the draft:**
- `docs/superpowers/` holds 58 plans and 49 specs, dated from April 2026,
  named after the "superpowers" agent-skill workflow. Agent-made plans and
  specs are committed as project records: a continuation and decisions
  practice the catalog has not seen before, and close to Galleon's charter
  output.
- 451 commits carry AI attribution lines; 158 are
  `Co-Authored-By: Claude Opus 5 (1M context)`, added by the tool. No
  written AI contribution policy exists.

**Judgment calls:** exposure **exposed** (a network database taking
untrusted queries); agent role **routine**.

**Standing:** authority candidate for security (a full policy with the
route written down and the setting on) pending O; illustration for agent
instructions (root plus subsystem guides and project skills) and for
continuation (committed agent plans). Held for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS. About 137,700 tokens, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | No committee; `GOVERNANCE.md` is about licensing; design specs under `docs/superpowers/` | Found as written. Decision records found; who decides is not stated |
| 2. How a change gets accepted | Features go to Discussions first; bugs to issues; tests and license rules | Found |
| 3. Private security report | Advisories form or email, with what to include | Found |
| 4. Current and planned work | The 26.12.1 release notes in progress, plus the committed agent plans and specs | Found. The committed plans answer "next" |
| 5. What an agent reads first and must not do | Root `CLAUDE.md`, then the subsystem guide for the module | Found |

**O marks:** decisions, contribution, security, continuation, and agent
instructions. The superpowers plans and specs worked as continuation
records for a fresh reader.
