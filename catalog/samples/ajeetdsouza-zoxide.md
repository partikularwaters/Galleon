# ajeetdsouza/zoxide

Batch 1 sample (candidate 3), drafted by DeepSeek (chat, web search on)
over two passes on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 155acd3c836306a662b02983e4b77bcfe3a5e9dd, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/
- Kind: Software Tools; a local shell command that stores directory visit data and provides a faster cd command
- Metadata: Rust; repository created 2020-03-05; about 41,061 stars and 1,049 forks as of 2026-12-07
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API lists 118 contributor entries (gate count corroborates: 93 distinct authors in the 400 most recent commits, ajeetdsouza holding 235 of them). This disagrees with the sourcing expectation of a few; the concentration is recorded under decision authority.
  - Decision authority: one person; evidence: no CODEOWNERS file at root, .github, or docs; the latest commit is authored by Ajeet D'Souza; the repository owner is a user account, not an organization
  - Release surface: published; evidence: CHANGELOG.md and .github/workflows/release.yml, .github/workflows/cd.yml
  - Exposure: low; evidence: README.md describes a local cd replacement with local database use
  - Agent role: none; evidence: no agent instruction file appears in the root or .github listings
  - Work shape: continuing line; evidence: CHANGELOG.md records sequential releases of one command-line tool

## Signals

OpenSSF Best Practices badge: not earned. deps.dev reports the CII-Best-Practices check at 0/10 with no badge effort detected.

ossrules.md listing: not found.

Foundation status: none found.

No signal covers any layer, so every layer below stands as Illustration.

## Layers

### Contribution

Records: [.github/workflows/ci.yml](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/.github/workflows/ci.yml) (runs just lint test on pull requests); [justfile](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/justfile) (defines the lint and test tasks); [.github/CODE_OF_CONDUCT.md](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/.github/CODE_OF_CONDUCT.md) (conduct expectations). No CONTRIBUTING.md or pull request template appears in the root or .github listings.

Practice: An outsider finds no written contribution guide, no pull request template, and no stated review or testing promise beyond CI. The repository enforces lint and test tasks on pull requests, and the code of conduct supplies behaviour rules.

Why it seems to work: The automated check gives a clear pass or fail gate without requiring a long guide. The cost is that an outsider is not told how to propose a change, what a good pull request contains, or how review works.

Scale fit and cost: This fits a small maintainer surface where CI can carry the basic quality gate. The API shows 118 contributors, so the minimal guide still admits many drive-by contributors, but the absence of written expectations means each newcomer must infer the process from workflow files. It costs contributor clarity.

Currency: Current for automation: ci.yml last changed on 2026-12-01 and is the gate for pull requests. The justfile task surface last changed on 2023-06-10, so the local developer command definition is older than the CI wiring.

### Release and change

Records: [CHANGELOG.md](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/CHANGELOG.md) (a Keep a Changelog file that states Semantic Versioning); [.github/workflows/release.yml](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/.github/workflows/release.yml) (builds a platform matrix, attests artifacts, creates a draft GitHub release when a main-branch commit message starts with chore(release)); [.github/workflows/cd.yml](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/.github/workflows/cd.yml) (publishes to crates.io on tags matching v*.*.*)

Practice: Release notes are kept in one changelog, versioning is declared as semantic, and release packaging is automated. A release commit on main creates a draft GitHub release with binaries, and a version tag publishes the crate. A reader can see changes by reading the changelog entry for each version.

Why it seems to work: The changelog gives a human-readable change record, while the workflow separates artifact creation from crates.io publication. The commit-message trigger makes the release action deliberate without a long checklist.

Scale fit and cost: This fits a project with regular binary releases and one package registry. It costs discipline around the release commit message and tag format; a message or tag mismatch would break the expected automation path.

Currency: Current: the latest changelog entry is 0.11.0 dated 2026-12-03, and the latest release on the releases page is also 0.11.0 (published 2026-12-03). The changelog and the releases page match.

### Security reporting

Records: [README.md](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/README.md) (contains no security reporting section); no SECURITY.md in the root or .github listings; the repository Security page reports that no security policy is detected and no security advisories are published.

Practice: No file-based vulnerability reporting route is provided. There is no security policy file, no stated disclosure process, and no published advisory route in the repository files.

Why it seems to work: It does not appear to work as a reporting layer. A reporter has no documented private route or expected handling process from the repository.

Scale fit and cost: This is a low-exposure local tool, so the absence may cost little in routine use. It costs a clear reporting path when a vulnerability is found, because a reporter must choose an undocumented route.

Currency: Not datable; no security record exists at this commit.

### Orientation, scan level

Records: [README.md](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/README.md) (project purpose, install routes, shell setup, configuration)

Practice: The README is the main orientation page for users and carries no contributor onboarding material.

### Continuation, scan level

Records: [CHANGELOG.md](https://github.com/ajeetdsouza/zoxide/blob/155acd3c836306a662b02983e4b77bcfe3a5e9dd/CHANGELOG.md) (project history across versions)

Practice: Continuation is recorded as release entries, not as a separate handover or decision record.

- Followability: not run in this pass.
- Observed vs claimed: The files show a local shell utility with a changelog and automated release workflow. The README claims that zoxide works on all major shells and lists many package-manager install routes; those claims were not independently verified in this pass. The sourcing expectation of breadth "a few" is a disagreement (see the dimension line). Expected decision authority "one person", release surface "published", and exposure "low" match the files. The hypothesis stated no expected agent role; the observed role is "none".
- Gaps: The followability check was not run, and the pull-request merge record was not checked. Governance and roles, decisions, and agent instructions were not studied in this pass.
