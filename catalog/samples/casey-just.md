# casey/just

Batch 1 sample (candidate 2), drafted by DeepSeek (chat, web search on)
over two passes on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 3af006f7758d7fe43d5048f0ad593b583fb50519, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/
- Kind: Software Tools; a local command runner distributed as source, prebuilt binaries, and package-manager packages
- Metadata: Rust; repository created 2016-06-17; about 37,047 stars and 1,022 forks as of 2026-12-07
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API's first page lists 100 distinct logins, so at least 100 distinct contributors (gate count corroborates: 78 distinct authors in the 800 most recent commits, casey holding 667 of them). This disagrees with the sourcing expectation of a few; the concentration is recorded under decision authority.
  - Decision authority: one person; evidence: README first-person requests to open an issue or ping the maintainer, and CONTRIBUTING.md points workflow guidance to the readme rather than to a governance body
  - Release surface: published; evidence: README pre-built binaries, releases page, SHA256SUM verification, GHCR image, and tag-triggered release workflow
  - Exposure: low; evidence: README describes a command runner that runs recipes locally, and the opened material shows no hosted service endpoint
  - Agent role: bounded; evidence: skills/just/SKILL.md is an agent-facing reference skill for using just, and no AGENTS.md or CLAUDE.md was found in the repository root
  - Work shape: continuing line; evidence: CHANGELOG.md is a long versioned record (2,546 lines at the gate count), the latest release is 1.59.0, and the release workflow runs on tags, showing a maintained release line over time

## Signals

OpenSSF Best Practices badge: not earned. deps.dev reports the CII-Best-Practices check at 0/10 with no badge effort detected, and bestpractices.dev has no project for casey/just.

ossrules.md listing: not found; project and skill queries return no casey/just listing.

Foundation status: none verified.

No signal covers any layer, so every layer below stands as Illustration.

## Layers

### Governance and roles

Records: [README.md](https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/README.md) (project guide with first-person maintainer voice); [CONTRIBUTING.md](https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/CONTRIBUTING.md) (short contribution-licensing note that defers workflow guidance to the readme)

Practice: There is no formal governance file in the opened material. README speaks in the first person about help, feature requests, and editor-support requests. CONTRIBUTING.md does not name a maintainer group or decision process; it states the contribution licence and points to the readme for workflow suggestions. The repository API also shows the pull-request creation policy is collaborators only, a practice held in settings (verified at the gate).

Why it seems to work: The project is owner-led and low ceremony. A single maintainer voice keeps the guide direct, and the contribution rule is reduced to a licence default plus a pointer.

Scale fit and cost: This fits a small, owner-maintained tool. The cost is a visible bus factor and little recorded succession or shared-authority structure.

Currency: Current for the main guide: README last changed 2026-12-05, one day before the pinned head. CONTRIBUTING.md last changed 2024-09-06, so the contributor-rule record is old relative to recent activity, though its content is a standing licence default rather than a log.

### Release and change

Records: [.github/workflows/release.yaml](https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/.github/workflows/release.yaml) (tag-triggered release workflow); [CHANGELOG.md](https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/CHANGELOG.md); [README.md](https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/README.md) (release downloads, SHA256SUM verification, release RSS feed)

Practice: The release workflow runs on every tag push. It treats tags that are not three-part versions as prereleases and builds a matrix covering Linux, macOS, and Windows targets, then generates a manpage and packages artifacts. The latest changelog entry is version 1.59.0 dated 2026-10-14, organized under section headings including Breaking, Added, and Fixed, with entries linking pull requests and author handles. The latest release on the releases page is also 1.59.0 (published 2026-10-15). README tells readers that pre-built binaries are on the releases page, that releases include a SHA256SUM file, and that an RSS feed exists for release notifications.

Why it seems to work: Releases are automated from tags, and the version rule is encoded in the workflow. Readers get binaries and a verification path without needing a separate release-runbook file.

Scale fit and cost: This suits a cross-platform CLI with many binary targets. The cost is maintaining a wide build matrix and keeping the release workflow and changelog synchronized with actual tags.

Currency: Current: CHANGELOG.md's latest entry is 1.59.0 dated 2026-10-14, its last commit is 2026-10-15, and the releases page also shows 1.59.0 as latest.

### Continuation

Records: No roadmap, milestone, project-board, or explicit plan file was found in the opened root contents or in the opened README. CHANGELOG.md records past releases, but the opened top of the file does not state future work.

Practice: No forward-looking continuation record was observed in the opened material. The repository records releases and changes through CHANGELOG.md, but the opened files do not show what the project says it is working on next.

Why it seems to work: Continuation appears to run through the issue tracker and release flow rather than a written roadmap, but the issue tracker and project pages were not opened in this pass, so this remains a gap rather than an observed mechanism.

Scale fit and cost: An owner-led CLI can continue through issues and releases without a public roadmap. The cost is that outsiders cannot read priorities or planned work from repository files alone.

Currency: Cannot be assessed. No continuation record was dated, and no roadmap or plan file was read.

### Contribution and orientation, scan level

Records: [CONTRIBUTING.md](https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/CONTRIBUTING.md) (licence default and readme pointer); [README.md](https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/README.md) (installation, quick start, feature guide, and package distribution)

Practice: The contribution file is a licensing default, not a full contributor guide. The README carries the orientation load: it explains installation, first recipes, package managers, editor support, backwards compatibility, and release verification.

### Security reporting, scan level

Records: No SECURITY.md exists at the repository root or in .github at the pinned commit (verified at the gate).

Practice: No in-repo security reporting route was observed.

### Agent instructions, scan level

Records: [skills/just/SKILL.md](https://github.com/casey/just/blob/3af006f7758d7fe43d5048f0ad593b583fb50519/skills/just/SKILL.md) (agent-facing reference skill for using just)

Practice: The skill file describes itself as a reference for just, to be used when working in a project with a justfile or when the user mentions just or justfile. Its body lists discovery and execution commands such as listing recipes, showing a justfile, and running the default recipe. It is reference material for using the tool, not project-specific coding-agent instructions. No AGENTS.md or CLAUDE.md was found in the repository root.

- Followability: not run in this pass.
- Observed vs claimed: The files show an owner-led project with tag-triggered release automation and a large changelog. The README claims that the book reflects the latest release while the GitHub readme reflects latest master; that is the project's claim about its documentation, not evidence of release practice.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The exact total contributor count was not established; the contributors API's first page alone shows 100 distinct logins. Decision records were not studied in this pass. No continuation roadmap or plan file was found.
