# simonw/datasette

Pilot sample for the catalog doubling run (Batch 1, candidate 1). Drafted
by DeepSeek (chat, web search on) from a gated brief on 2026-12-06, then
verified line by line and amended at the gate by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 356ca5c0b157ca5b1a96ca9bdec5602a4a3b474f, read 2026-12-06, at depth: standard
- Permalink base: https://github.com/simonw/datasette/blob/356ca5c0b157ca5b1a96ca9bdec5602a4a3b474f/
- Kind: Application Software; the repository describes itself as "An open source multi-tool for exploring and publishing data"
- Metadata: Python; repository created 2017-10-23; about 11,809 stars and 998 forks as of 2026-12-06
- Dimensions:
  - Contribution breadth: many; evidence: 32 distinct commit authors in the 800 most recent commits to 2026-12-06 (gate count), with a long tail of one- and two-commit contributors; authorship is concentrated (simonw 659, claude 82, asg017 23), which is recorded under decision authority, not breadth
  - Decision authority: one person; evidence: no GOVERNANCE.md or MAINTAINERS.md exists, and commit history shows Simon Willison as primary author and only human maintainer
  - Release surface: published; evidence: releases page showing versions including 1.0a47 dated 2026-12-02
  - Exposure: exposed; evidence: a tool for publishing data on the web, with a public security-fix history (the 0.65.6 release, 2026-11-15, fixed a database download access issue)
  - Agent role: routine; evidence: AGENTS.md exists with explicit instructions for coding agents, and contributor claude has 118 commits
  - Work shape: continuing line; evidence: iterative alpha releases (1.0a17–1.0a47) over several months

## Signals

OpenSSF Best Practices badge: not earned; deps.dev reports a CII-Best-Practices score of 0/10 for this project, with the reasoning "no effort to earn an OpenSSF best practices badge detected".

ossrules.md listing: not found; the ossrules.md project does not include simonw/datasette in its public index (API search returns no record).

Foundation status: none verified in this pass.

No signal covers any layer, so every layer below stands as Illustration.

## Layers

### Governance and roles

Records: No GOVERNANCE.md or MAINTAINERS.md exists. [CODE_OF_CONDUCT.md](https://github.com/simonw/datasette/blob/356ca5c0b157ca5b1a96ca9bdec5602a4a3b474f/CODE_OF_CONDUCT.md) exists, last updated 2022-03-15 at commit 645381a.

Practice: The repository has no governance or maintainer file naming decision authority. Commit history shows Simon Willison as primary author and only human maintainer.

Why it seems to work: A single-maintainer model provides consistent vision and rapid decision-making; the steady alpha release cadence and integrated code, tests, and docs support this.

Scale fit and cost: The model fits a focused core team; reliance on one person creates bus-factor risk, and agent contributions partially mitigate this.

Currency: CODE_OF_CONDUCT.md was last updated 2022-03-15.

### Decisions

Records: [docs/changelog.rst](https://github.com/simonw/datasette/blob/356ca5c0b157ca5b1a96ca9bdec5602a4a3b474f/docs/changelog.rst); no separate decision log or ADR directory exists.

Practice: The changelog records version-by-version changes with issue and pull request references (for example #3164 in the 1.0a47 release), but does not record the reasoning or alternatives considered for decisions.

Why it seems to work: The changelog is meticulously maintained and gives users a clear picture of each release's contents.

Scale fit and cost: For a project of this size, the changelog plus issue threads provide sufficient traceability for most decisions; a full ADR process may be overkill.

Currency: The changelog is current; the latest entry is 1.0a47 dated 2026-12-02.

### Continuation

Records: No ROADMAP.md file exists. The releases page shows an active 1.0 alpha series (1.0a17–1.0a47).

Practice: The release cadence suggests active development toward 1.0, but no forward-looking plan document was opened in the repository.

Why it seems to work: The alpha series provides a public, incremental path to 1.0, allowing users to test features early and give feedback.

Scale fit and cost: This iterative approach fits a project with a small core team and a highly engaged community.

Currency: The most recent release is 1.0a47 on 2026-12-02, so the continuation record is current.

### Orientation

Records: [README.md](https://github.com/simonw/datasette/blob/356ca5c0b157ca5b1a96ca9bdec5602a4a3b474f/README.md), last updated 2026-11-22 at commit a985196, and the docs/ directory.

Practice: The README provides a project overview, installation instructions, basic usage, and links to the full documentation; the docs/ directory contains detailed guides on installation, usage, plugins, and contributing.

Why it seems to work: The README is actionable and directs users to deeper resources; the documentation is well structured.

Scale fit and cost: The documentation is extensive but maintained alongside the code, ensuring accuracy.

Currency: README.md was last updated 2026-11-22.

### Contribution (scan level)

Records: [docs/contributing.rst](https://github.com/simonw/datasette/blob/356ca5c0b157ca5b1a96ca9bdec5602a4a3b474f/docs/contributing.rst), a 461-line guide.

Practice: The guide covers general guidelines, development environment setup using uv and pytest, running tests, and plugin contribution. It states that main should always be releasable, commits should bundle implementation, tests, and docs, and new plugin hooks must ship with a non-demo plugin.

### Release and change (scan level)

Records: [docs/changelog.rst](https://github.com/simonw/datasette/blob/356ca5c0b157ca5b1a96ca9bdec5602a4a3b474f/docs/changelog.rst) and the GitHub releases page.

Practice: The changelog records each release with a version number, date, and itemized changes. Versions follow an alpha series (1.0a17–1.0a47) before a planned 1.0 release. Breaking changes are called out explicitly, for example "Backwards incompatible, since 1.0a45".

Currency: current; the changelog's most recent entry is 1.0a47 dated 2026-12-02.

### Security reporting (scan level)

Records: No SECURITY.md file exists in the repository at the pinned commit. The search did not surface a security policy file in the datasette repository.

Practice: There is no in-repo security policy or reporting instructions; security fixes appear in releases, such as the security fix in 0.65.6.

### Agent instructions (scan level)

Records: [AGENTS.md](https://github.com/simonw/datasette/blob/356ca5c0b157ca5b1a96ca9bdec5602a4a3b474f/AGENTS.md) exists at the repository root, last updated 2026-11-29 at commit 336b4fe.

Practice: The file provides explicit instructions for coding agents, covering JavaScript UI conventions (avoid native alert and confirm), testing against old SQLite versions, and using helper scripts like test-old-sqlite.sh.

- Followability: not run in this pass.
- Observed vs claimed: The repository's own description calls it "An open source multi-tool for exploring and publishing data". Project claims outside the repository: the lossless.group profile states the project is "maintained by Simon Willison"; Simon Willison's blog and the Datasette newsletter communicate the 1.0 milestone and forward plans; blog posts discuss security fixes.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. Layer standing is Illustration throughout, because no verified signal covers any layer and no followability check has run.
