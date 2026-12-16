# apache/arrow

Batch 1 sample (candidate 17), drafted by DeepSeek (chat, web search
on) in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: b2417adc21f79b9aa6906ce7623ee098460e6780, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/
- Kind: Non-Web Libraries and Frameworks; the repository is a multi-language library and format for in-memory analytics, not a hosted network application
- Metadata: C++ core with Python and R bindings; repository created 2016-02-17; about 17,460 stars and 4,528 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API returns a long paginated list whose first record alone shows 1,981 contributions; the full distinct count was not enumerated
  - Decision authority: a small group; evidence: .asf.yaml names 7 repository collaborators, and the release documents assign release work to committers and binding votes to PMC members. Disagreement flagged by the drafter: the sourcing list expected "several organizations", but no employer or multi-organization mapping appears in this repository's files, so the value rests on what the repository itself records; ASF membership records live outside it
  - Release surface: published; evidence: CHANGELOG.md begins with Apache Arrow 26.0.1 dated 2026-11-03 (gate-verified at the file's head), and the release guide documents release candidates, votes, and publication steps
  - Exposure: exposed; evidence: the README lists IPC and Flight RPC, and docs/source/cpp/security.rst discusses untrusted IPC, Parquet, and CSV input and malicious payloads; the value is derived from the software (a network RPC protocol and parsers for untrusted data), not from the repository
  - Agent role: bounded; evidence: AGENTS.md forbids agents from opening pull requests (gate-verified wording) and .github/copilot-instructions.md limits review comments
  - Work shape: several workflows; evidence: the README lists C++, Python, R, Ruby, and C/GLib components plus separate Java, Go, Rust, and other repositories, and AGENTS.md describes a monorepo with multiple toolchains

## Signals

Foundation status: Apache Software Foundation top-level project; the README and the repository's ASF configuration carry it. The signal covers the governance layer's context.

OpenSSF Best Practices badge and ossrules.md listing: not verified in this pass.

The remaining layers stand as Illustration.

## Layers

### Decisions

Records: [CONTRIBUTING.md](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/CONTRIBUTING.md) (significant new features and major refactoring are discussed publicly on the arrow-dev mailing list); [overview.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/overview.rst) (records specific feature decisions and says maintainers decide the level of big-endian support; last changed 2026-11-27); [release_verification.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/release_verification.rst) (the release vote rule; last changed 2026-11-04); [experimental_repos.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/experimental_repos.rst) (a mailing-list discussion and vote are required before an experimental repository becomes official; last changed 2022-07-07); [release.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/release.rst) (the release vote starts on the development mailing list; last changed 2026-11-27)

Practice: Decisions are made through public mailing-list discussion and votes, with PMC members holding binding votes for releases. The vote rule is gate-verified verbatim: a minimum of three positive binding votes and more positive binding votes than negative binding votes must be cast, and releases may not be vetoed. Technical decisions are sometimes written into developer documentation after discussion. There is no standalone ADR or proposal-record directory in the repository files opened.

Why it seems to work: The vote rules are explicit, the mailing list creates a public record, and release approval has a clear threshold. Experimental work has a lighter route but promotion still requires a vote.

Scale fit and cost: This fits a multi-language project with many contributors because authority is concentrated in the PMC and mailing list. The cost is slower consensus and dependence on mailing-list archives that are not stored in the repository.

Currency: Current for the active decision rules (overview and release_verification changed in November 2026, after the 2026-11-03 release and before the 2026-12-05 head). One record is stale: experimental_repos.rst last changed 2022-07-07.

### Governance and roles

Records: [.asf.yaml](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/.asf.yaml) (branch protection, squash-merge settings, exactly 7 named collaborators, gate-verified from the file, and a root bypass team; last changed 2026-12-02); [release.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/release.rst) (the release manager must have committer status, and some tasks must be delegated to a PMC member); [release_verification.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/release_verification.rst) (PMC votes are binding); [experimental_repos.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/experimental_repos.rst) (committers hold authority over experimental repositories, and the PMC should take ownership if a committer does not correct a failed requirement); [CONTRIBUTING.md](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/CONTRIBUTING.md) (a committer or collaborator will assign issues)

Practice: PMC members govern release approval and binding votes. Committers merge code and manage experimental repositories. Collaborators can assign issues and hold triage access. Branch protection blocks force pushes and deletion on the default branch.

Why it seems to work: The roles are separated by function. Committers do routine merging, PMC members provide binding release approval, and collaborators help with issue triage. Branch protection settings enforce some repository-level controls outside prose.

Scale fit and cost: The model fits a large monorepo with many language communities because each role has a clear scope. The cost is a small PMC bottleneck for binding decisions and dependence on ASF membership records that are not in this repository.

Currency: Current for release governance (release.rst and release_verification.rst changed in November 2026, .asf.yaml on 2026-12-02).

### Release and change

Records: [release.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/release.rst) (the release management guide: feature freeze, maintenance branches, release candidates, signing, voting, and post-release publication); [release_verification.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/release_verification.rst) (release verification and vote rules); [CHANGELOG.md](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/CHANGELOG.md) (begins with Apache Arrow 26.0.1 dated 2026-11-03; last changed 2026-11-03)

Practice: A release manager with committer status prepares a maintenance branch and release candidates. PMC members cast binding votes under the rule above. Post-release work covers tags, source and binary uploads, package updates, documentation, and announcements. The changelog records bug fixes and improvements by GitHub issue.

Why it seems to work: The process is a detailed checklist with explicit roles and a clear vote threshold. Release artifacts are signed and verified, and the changelog gives a durable record of changes.

Scale fit and cost: The process fits a project that publishes many language packages and binary artifacts. The cost is a long release checklist and significant release-manager coordination across components.

Currency: Current. release.rst last changed 2026-11-27, release_verification.rst 2026-11-04, and the changelog's top release is dated 2026-11-03; the head is 2026-12-05.

### Orientation, scan level

Records: [README.md](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/README.md); [docs/source/developers/index.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/index.rst); [overview.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/overview.rst)

Practice: Orientation starts with the project purpose and component map (the format, IPC, Flight RPC, and the component repositories), then routes contributors into developer documentation, contribution rules, and release guides; the developers index routes readers to contribution, bug reports, releases, release verification, and language-specific development pages.

### Contribution, scan level

Records: [CONTRIBUTING.md](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/CONTRIBUTING.md); [overview.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/overview.rst); [docs/source/developers/bug_reports.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/developers/bug_reports.rst)

Practice: Contributors open an issue first, use a GH-XXX title for pull requests (the agent guide reserves the GH- prefix for PR titles, gate-verified), keep changes small, disclose AI use, and expect a squash merge by a committer. The repository also caps contributors without write or triage access at 3 open pull requests.

### Security reporting, scan level

Records: [docs/source/cpp/security.rst](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/docs/source/cpp/security.rst)

Practice: The file describes the Arrow C++ security model and gives the reporting route: confidentiality or integrity issues go to the Apache Software Foundation vulnerability reporting process, and availability-only issues such as controlled crashes go to the public GitHub issue tracker. No root-level SECURITY.md was observed in the root tree at this commit.

### Agent instructions, scan level

Records: [AGENTS.md](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/AGENTS.md) (last changed 2026-12-01); [.github/copilot-instructions.md](https://github.com/apache/arrow/blob/b2417adc21f79b9aa6906ce7623ee098460e6780/.github/copilot-instructions.md)

Practice: AGENTS.md is a root-level guide for AI coding agents covering repository layout, build and test practice, code style, git rules, issue rules, pull-request rules, and limits on agent behavior; its pull-request section tells the agent not to open a PR or draft the description for the contributor (gate-verified). The copilot file gives concise code-review instructions for GitHub Copilot. The contributor remains accountable for the change, so the agent role is bounded.

- Followability: not run in this pass.
- Observed vs claimed: Observed, the files show an Apache Software Foundation project with PMC release votes, committer merging, and bounded agent instructions. Claimed, the README calls Arrow a universal columnar format and multi-language toolbox; that is the project's own description, not an independent finding.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The exact full distinct contributor count was not enumerated; the contributors API was read only at its first page. The OpenSSF Best Practices badge and ossrules listing were not checked. The continuation layer was not studied in this pass. No standalone ADR or proposal-record directory was observed; mailing-list decision threads were not opened. The total release count was not enumerated.
