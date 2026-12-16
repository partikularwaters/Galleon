# BurntSushi/ripgrep

Batch 1 sample (candidate 7), drafted by DeepSeek (chat, web search on)
in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/
- Kind: Software Tools; a Rust command-line search tool with published binary releases
- Metadata: Rust; repository created 2016-03-11; about 70,842 stars and 3,496 forks as of 2026-12-07
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API's first five pages are full of distinct contributors and the sixth is empty (an independent count puts the total near 446)
  - Decision authority: one person; evidence: the 16.0.0 release work is the owner's, and the recursive tree has no GOVERNANCE or MAINTAINERS file (gate-verified absences)
  - Release surface: published; evidence: CHANGELOG.md's top entry is 16.0.0 dated 2026-11-22, and the release page carries platform binaries
  - Exposure: low; evidence: ripgrep is a local command-line tool that searches the user's own files; it runs no network service and holds no one's data. (Corrected at the gate: the draft said "exposed" on the basis of the repository's public visibility, which is not what this dimension measures.)
  - Agent role: none; evidence: AI_POLICY.md states that autonomous agents are not allowed to be used for contributing to this project (gate-verified wording)
  - Work shape: continuing line; evidence: CHANGELOG.md records sequential releases through 16.0.0

## Signals

OpenSSF Best Practices badge: no project for ripgrep was found on bestpractices.dev in the sources checked.

ossrules.md listing: none (the ossrules API search for this repository returns no record).

Foundation status: none.

No signal covers any layer, so every layer below stands as Illustration.

## Layers

### Governance and roles

Records: [AI_POLICY.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/AI_POLICY.md) (names project maintainers as responsible for released code and requires a human in the loop); [CONTRIBUTING.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/CONTRIBUTING.md) (in full, a pointer to the AI policy: contributions not following it will be closed; gate-verified); [.github/ISSUE_TEMPLATE/bug_report.yml](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/.github/ISSUE_TEMPLATE/bug_report.yml) (states the author does not maintain downstream packages). The recursive tree has no GOVERNANCE, MAINTAINERS, or CODEOWNERS path (gate-verified).

Practice: Authority is concentrated in the repository owner. The AI policy uses "maintainers" in the plural, but no file names them, assigns roles, or describes succession. Release work is visibly done by BurntSushi.

Why it seems to work: A single owner can decide and release without a committee, and the thin written rules leave little procedural surface.

Scale fit and cost: This fits a one-maintainer project with many outside contributors; it costs explicit succession, role clarity, and a named decision body.

Currency: Cannot be assessed on dates alone. AI_POLICY.md last changed 2026-05-26 and CONTRIBUTING.md on 2026-07-08, while release 16.0.0 was published 2026-11-22; but these files state standing rules rather than records of release activity, and nothing in the pass shows the rules out of step with current practice.

### Decisions

Records: No decision register, RFC directory, ADR set, design-record directory, roadmap, or governance record was found in the recursive tree. [.github/ISSUE_TEMPLATE/feature_request.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/.github/ISSUE_TEMPLATE/feature_request.md) is the only opened file that describes a decision route: it asks for a feature request and says a PR can be opened so the change can be discussed there.

Practice: Decisions appear to be handled through issues and pull requests, then summarized in CHANGELOG.md. The repository does not keep a dedicated record of alternatives, rationale, or decision owners.

Why it seems to work: Low ceremony keeps the project moving and avoids maintaining a separate decision archive. The changelog records outcomes, not the reasoning.

Scale fit and cost: This is cheap for one maintainer and a stream of small changes; it costs traceability when a later contributor asks why a design was chosen, and it makes rationale depend on pull-request history.

Currency: No dated decision records exist, so currency cannot be assessed from repository files.

### Contribution

Records: [CONTRIBUTING.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/CONTRIBUTING.md) (only an AI-policy pointer, with the warning that contributions not following the policy will be closed); [AI_POLICY.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/AI_POLICY.md) (the contribution rules for AI use); the issue templates under .github/ISSUE_TEMPLATE (bug_report.yml, feature_request.md). The tree has no PULL_REQUEST_TEMPLATE.

Practice: An outsider can file a bug or feature issue, or open a PR. The AI policy allows AI tools with human responsibility, requires comments to be written by humans (AI-believed comments may be hidden without notice), requires a human in the loop who understands the work, and bars autonomous agents outright; violating pull requests are closed. There is no general review guide, testing guide, or pull-request checklist.

Why it seems to work: The process is easy to enter and does not impose a heavy form. The AI policy sets the one boundary the maintainer cares most about.

Scale fit and cost: This keeps maintainer overhead low; it leaves contributors guessing about tests, review expectations, and acceptable change size.

Currency: Cannot be assessed on dates alone, for the same reason as the governance layer: the records are standing rules (CONTRIBUTING.md last changed 2026-07-08; the feature-request template dates to 2021-06-01) and no mismatch with current practice was observed.

### Orientation, scan level

Records: [README.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/README.md); [GUIDE.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md); [FAQ.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/FAQ.md)

Practice: The README gives install and documentation links, the GUIDE is a user tutorial, and the FAQ covers release timing and package-maintainer boundaries.

### Release and change, scan level

Records: [CHANGELOG.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/CHANGELOG.md) (top entry 16.0.0 dated 2026-11-22, gate-verified; last changed the same day); [RELEASE-CHECKLIST.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/RELEASE-CHECKLIST.md) (exists at the pinned commit, gate-verified)

Practice: The checklist orders dependency review, crate releases, versioning, tagging, CI, release notes, and cargo publish; the changelog records what each release changed.

### Agent instructions, scan level

Records: [AI_POLICY.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/AI_POLICY.md); [CONTRIBUTING.md](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/CONTRIBUTING.md). No AGENTS.md exists in the tree (gate-verified).

Practice: AI tools are allowed with human responsibility; AI-generated comments are not allowed; autonomous agents are barred from contributing; violations may be closed without notice. The project gives agents a prohibition, not a guide.

### Security reporting, scan level

Records: No SECURITY.md exists in the tree (gate-verified), and no vulnerability-reporting route was found in the opened docs.

Practice: No in-repo security reporting route was observed; private vulnerability reporting in settings was not checked.

- Followability: not run in this pass.
- Observed vs claimed: The README claims binary downloads are available for every release; the 16.0.0 release assets page opened in this pass lists platform binaries, which is consistent. The README's speed comparisons are project claims and were not benchmarked here.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. Continuation is not documented: no succession or maintainer list exists. Private vulnerability reporting settings were not checked. README, GUIDE, and FAQ change dates were not retrieved.
