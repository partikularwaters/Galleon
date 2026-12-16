# astral-sh/uv

Batch 1 sample (candidate 9), drafted by DeepSeek (chat, web search on)
in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 03d0f8f8fec327067e9295136b3308018d76faee, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/astral-sh/uv/blob/03d0f8f8fec327067e9295136b3308018d76faee/
- Kind: Software Tools; a command line Python package and project manager written in Rust
- Metadata: Rust; repository created 2023-10-02; about 93,098 stars and 4,035 forks as of 2026-12-07 (F; the count moves daily)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API runs to four pages at 100 per page, the first three full and the fourth partial, so more than 300 contributor identities
  - Decision authority: a small group; evidence: CONTRIBUTING.md says a new feature "creates a long-term maintenance burden and requires strong consensus from the uv team" (gate-verified), and the release workflow gates publication through a protected environment requiring a second team member
  - Release surface: published; evidence: CHANGELOG.md records 0.13.13 released 2026-12-04 (gate-verified), and the release workflow publishes GitHub releases, Docker images, PyPI packages, crates, and docs
  - Exposure: low; evidence: uv is a local package manager shipped as CLI binaries and Docker images, not a hosted network service
  - Agent role: routine; evidence: AGENTS.md is a detailed coding-agent instruction file (50 lines, gate-verified), and CONTRIBUTING.md has a "Use of AI" section binding contributions to the project AI policy
  - Work shape: several workflows; evidence: CHANGELOG.md entries span project locks, uv pip, uv tool, Python installs, proxy indexes, Docker images, and publishing

## Signals

C (curated): ossrules.md lists this project, https://ossrules.md/astral-sh/uv, with patterns hard-prohibition, single-source, and contribution-etiquette, covering the agent-instructions layer. The listing was evaluated on 2026-09-15 against an earlier revision of AGENTS.md; the listing's summary (targeted tests, explicit handling of fallible operations, precise lockfile updates, protected privileged workflows, prose written for maintainers rather than the agent conversation) matches the current file's rules as read at the gate.

OpenSSF Best Practices badge: no project for uv was found on bestpractices.dev in the sources checked.

Foundation status: none. The project is company-backed (Astral), which the files state openly.

The agent-instructions layer therefore carries a verified signal; the remaining layers stand as Illustration.

## Layers

### Release and change

Records: [CHANGELOG.md](https://github.com/astral-sh/uv/blob/03d0f8f8fec327067e9295136b3308018d76faee/CHANGELOG.md) (0.13.13, released 2026-12-04, with grouped enhancements, preview features, bug fixes, and documentation changes linked to pull requests); [.github/workflows/release.yml](https://github.com/astral-sh/uv/blob/03d0f8f8fec327067e9295136b3308018d76faee/.github/workflows/release.yml) (a manually dispatched release workflow, last changed 2026-12-02: reads the version from project metadata, rejects an existing release tag, gates publication through a protected environment requiring a second team member, builds and tests artifacts, then publishes)

Practice: Version bumps and changelog entries are automated, with the changelog commit for 0.13.13 authored by the release automation bot. A release starts from a workflow dispatch after the version bump merges. The workflow checks that the version is new, builds and tests release artifacts, signs them, and creates the GitHub release only after the gate and publication jobs succeed. Publication fans out to a GitHub release plus Docker, PyPI, crates, docs, and version surfaces.

Why it seems to work: The repository separates preparation from publication. The changelog and version metadata are prepared in a pull request, while publication requires a second team member and a workflow that checks for duplicate tags. The audit trail runs from changelog entry to pull request number to release artifact.

Scale fit and cost: This fits a project releasing many artifacts across many platforms and package registries. The cost is a large, highly permissioned workflow with signing, artifact testing, and multiple publish jobs that must be kept correct.

Currency: Current. The latest changelog entry and the pinned head commit are both dated 2026-12-04, and the release workflow last changed 2026-12-02.

### Contribution

Records: [CONTRIBUTING.md](https://github.com/astral-sh/uv/blob/03d0f8f8fec327067e9295136b3308018d76faee/CONTRIBUTING.md) (how to find work through help wanted and bug labels, checking in before working on unlabeled issues, feature pull requests discouraged without prior discussion, the "Use of AI" section, setup, testing, formatting, and linting commands; last changed 2026-12-03); [.github/PULL_REQUEST_TEMPLATE.md](https://github.com/astral-sh/uv/blob/03d0f8f8fec327067e9295136b3308018d76faee/.github/PULL_REQUEST_TEMPLATE.md) (asks for a summary and a test plan)

Practice: The contribution route is label-guided. Contributors may start on issues marked for community contribution, but should signal intent to avoid duplicate work. Issues marked needs-decision or needs-design are explicitly not good candidates. New features need prior consensus because they create long-term maintenance work. The template keeps pull requests focused on what changed and how it was tested.

Why it seems to work: The guide routes outsiders toward work the team has already sized and approved, while keeping feature design inside the team. The test and lint commands make local verification concrete, and the pull request template asks for the evidence reviewers need.

Scale fit and cost: This fits a project with many contributors and a high volume of issues. The cost is maintainer triage: labels, check-ins, and feature gatekeeping all require active team attention.

Currency: Current. CONTRIBUTING.md last changed 2026-12-03, one day before the pinned head commit.

### Agent instructions

Records: [AGENTS.md](https://github.com/astral-sh/uv/blob/03d0f8f8fec327067e9295136b3308018d76faee/AGENTS.md) (50 lines of coding-agent rules: test style and coverage checks, snapshot use, fixture setup, integration-test preference, Windows cross-checks, release-profile builds, unsafe and unwrap avoidance, dependency lockfile updates, privileged workflow handling, import style, naming, doc comments, and how to write pull request prose without leaking conversation history; gate spot check confirms the test and snapshot rules verbatim); [CONTRIBUTING.md](https://github.com/astral-sh/uv/blob/03d0f8f8fec327067e9295136b3308018d76faee/CONTRIBUTING.md) (the "Use of AI" section requires all AI use in contributions to follow the project's AI Policy, held in the astral-sh/.github organization repository)

Practice: The agent guide is not a general orientation file. It encodes repository-specific engineering rules, especially around tests, snapshots, unsafe Rust, lockfile changes, and privileged automation. The contribution guide then applies a separate AI policy to contributions and states that noncompliant contributions will be closed.

Why it seems to work: The instructions meet agents at the point where they commonly create review burden, such as redundant tests, snapshot misuse, broad lockfile updates, and past-facing comments. The rules are concrete and tied to commands and file locations.

Scale fit and cost: This fits a repository with enough agent-assisted contribution that review norms need to be written down. The cost is maintenance: every new test pattern, workflow rule, or tool convention must be added to the guide or agents will keep following stale habits.

Currency: Current as a standing rule set. AGENTS.md last changed 2026-10-23; it is a constraint list rather than a record of activity, and nothing in the pass shows it out of step with the repository's current practice.

### Security reporting, scan level

Records: [SECURITY.md](https://github.com/astral-sh/uv/blob/03d0f8f8fec327067e9295136b3308018d76faee/SECURITY.md) (last changed 2026-03-14)

Practice: The policy first narrows scope: because uv invokes interpreters and builds packages, many code-execution cases are by design and are not vulnerabilities. In-scope reports are routed to the organization Security Policy in the astral-sh/.github repository.

- Followability: not run in this pass.
- Observed vs claimed: The repository describes itself as an "extremely fast" Python package and project manager and the README claims 10 to 100x speedups over pip. The files observed here show a Rust CLI with release artifacts, a changelog, a contribution guide, and agent instructions; no benchmark page was opened, so the speed claim remains a claim, not an observation. The repository also says it is backed by Astral; the observed files reference the uv team, Astral team approval, and Astral-owned workflows.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The exact total contributor count was not totalled entry by entry. The governance and roles, decisions, orientation, and continuation layers were not studied in this pass.
