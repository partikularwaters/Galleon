# apache/superset

Batch 1 sample (candidate 15), drafted by DeepSeek (chat, web search
on) in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: ac104b470d9b5bc955b38a891354c3a3694ccc39, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/
- Kind: Application Software; a Flask/Python and React/TypeScript web application for data exploration, SQL querying, charts, and dashboards
- Metadata: Python and React/TypeScript with Flask; repository created 2015-07-21; about 75,811 stars and 18,685 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API returned 100 entries each on pages 1 through 4 and a non-empty fifth page, so at least 500 contributor entries are visible
  - Decision authority: a small group; evidence: the contributor overview defines PMC and committer roles elected inside the project, and the release process requires 3 PMC +1 votes for a release (gate-verified wording)
  - Release surface: published; evidence: the release process describes PyPI uploads, Docker image publication, and signed Apache release candidates
  - Exposure: exposed; evidence: SECURITY.md treats Superset as a network service with database connections, SQL execution, and stored credentials, and describes the Admin role as a fully trusted operational principal (gate-verified wording)
  - Agent role: bounded; evidence: AGENTS.md gives LLM tools explicit repository rules, and the PR submission guide requires reading the AI-assisted PR guideline, but no routine autonomous agent operation is shown
  - Work shape: several workflows; evidence: separate files and routes for contribution, review, release, security reporting, and SIPs

## Signals

Foundation status: Apache Software Foundation top-level project; the contributor overview and SECURITY.md both operate under ASF process. The signal covers the governance, release, and security layers' context.

OpenSSF Best Practices badge: not verified in this pass. ossrules.md: no listing; the per-project API address returns 404 (gate-verified).

The remaining layers stand as Illustration.

## Layers

### Decisions

Records: [docs/sip/](https://github.com/apache/superset/tree/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/sip) (four proposal files: authenticated-encryption-at-rest and embedded-fallback-credential and median-stddev-variance-aggregates as draft SIPs, and pivot-table-aggregation-parity as a working document explicitly not a formal SIP; the folder's files changed between 2026-08-03 and 2026-11-18, gate-verified at the range's end); [overview.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/overview.md) (explains the SIP route for large features and major changes); [guidelines.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/guidelines.md) (large changes require a SIP, and code will not be merged until the SIP is approved); [AGENTS.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/AGENTS.md) (ratified SIPs are tracked on a wiki page, and the linked SIP issue is authoritative)

Practice: The repository contains the proposal documents themselves and the contribution rules that require them, but the four files under docs/sip are draft or working records, not accepted decisions. The visible process is that large changes start as a SIP, the SIP issue is the authoritative record, and accepted SIPs are summarized on a wiki page outside the pinned files. Release votes are the clearest written voting rule: the vote stays open at least 72 hours and requires 3 +1 votes from PMC members. No SIP-specific vote threshold was found in repository files.

Why it seems to work: The SIP route separates proposal discussion from implementation, and the draft SIP documents show the expected shape: motivation, proposed change, public interfaces, migration plan, rejected alternatives, and open questions. That gives reviewers a structured target without requiring every proposal to land as code first.

Scale fit and cost: This pays off for a project with many contributors and many cross-cutting changes. The cost is that the repository holds draft records, while the accepted-record trail lives in issues and a wiki, so a reader of the pinned repository cannot see the full accepted decision history.

Currency: Current. AGENTS.md changed on 2026-12-05, one day before the pinned head commit on 2026-12-06, and the draft SIP files changed between 2026-08-03 and 2026-11-18.

### Governance and roles

Records: [overview.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/overview.md) (defines PMC member, committer, contributor, and security team roles; last changed 2026-09-09); [.github/CODEOWNERS](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/.github/CODEOWNERS) (routes sensitive paths to named PMC members; last changed 2026-11-13); [.asf.yaml](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/.asf.yaml) (enables branch protection on master, requires code owner reviews, and requires one approving review; last changed 2026-12-02); [release-process.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/release-process.md) (the release vote rule; last changed 2026-08-03); [SECURITY.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/SECURITY.md) (ties vulnerability handling to the Apache Software Foundation process; last changed 2026-11-30)

Practice: The PMC elects committers and PMC members, committers have write access, and CODEOWNERS plus required checks put named PMC reviewers in front of sensitive paths such as .github, scripts, .asf.yaml, and extension code. Release authority is also PMC-bound: 3 PMC +1 votes and a 72-hour window. The files point to an external Apache committee page for the official committer and PMC list, and to a wiki page for committer-to-PMC promotion guidance.

Why it seems to work: The roles are named, the review gates are written into repository configuration, and the paths with supply-chain or security risk are assigned to specific PMC members. That makes authority visible at the point of a pull request rather than only in a policy document.

Scale fit and cost: This fits a large Apache project with many contributors. The cost is a long CODEOWNERS list and many required CI checks, which raises the review burden and can slow small changes.

Currency: Current. Every governance record above changed within four months of the 2026-12-06 head, most within weeks.

### Contribution

Records: [CONTRIBUTING.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/CONTRIBUTING.md) (sends contributors to the Developer Portal); [overview.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/overview.md) (contribution types and roles); [submitting-pr.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/submitting-pr.md) (PR workflow, title format, checklist, and review-response steps; last changed 2026-11-11); [code-review.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/code-review.md) (review expectations and approval counts; last changed 2026-08-03); [guidelines.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/guidelines.md) (PR protocol and the SIP requirement; last changed 2026-12-02); [.github/PULL_REQUEST_TEMPLATE.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/.github/PULL_REQUEST_TEMPLATE.md) (last changed 2021-09-17)

Practice: An outsider is told to open an issue or discussion first, keep PRs small, use conventional titles such as feat(scope): description, fill in the PR template, include tests and docs, pass CI, and respond to review. Review rules scale with risk, gate-verified verbatim: 1 approval from a committer for minor changes, 2 approvals for significant features, 3 approvals for breaking changes. Security, API, database migration, and UI changes have extra review expectations. The files promise that contributions are welcome and that credit will be given.

Why it seems to work: The route is explicit and front-loaded. The contributor sees the expected title format, template sections, test commands, and review timeline before opening a PR, and CODEOWNERS automatically requests reviewers.

Scale fit and cost: This fits a high-volume repository. The cost is a heavy checklist and many CI checks, which can be discouraging for a first-time contributor. The PR template is also much older than the surrounding guides.

Currency: Mixed, current overall. The guides are current (guidelines 2026-12-02, submitting-pr 2026-11-11, code-review 2026-08-03). The PR template is stale by comparison: last changed 2021-09-17, while repository activity continued through 2026-12-06.

### Orientation, scan level

Records: [overview.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/overview.md); [CONTRIBUTING.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/CONTRIBUTING.md)

Practice: The repository points newcomers to the Developer Portal, mailing list, Slack, GitHub issues, pull requests, discussions, and the community calendar, and it names the repositories that make up the Superset package family.

### Release and change, scan level

Records: [release-process.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/docs/developer_docs/contributing/release-process.md); [CHANGELOG.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/CHANGELOG.md); [UPDATING.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/UPDATING.md)

Practice: Releases are versioned with semantic versioning, use release candidates, require a 72-hour vote with 3 PMC +1 votes, publish to PyPI and Docker, and record breaking changes in UPDATING.md.

### Security reporting, scan level

Records: [SECURITY.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/SECURITY.md)

Practice: Reports go privately to security@superset.apache.org (gate-verified), follow the Apache Software Foundation vulnerability process, and require plain-text reports, AI-use disclosure, and a human-verified proof of concept on a supported release. The same file defines trust boundaries, role capabilities, and in-scope versus out-of-scope vulnerability classes.

### Agent instructions, scan level

Records: [AGENTS.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/AGENTS.md); [CLAUDE.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/CLAUDE.md); [GEMINI.md](https://github.com/apache/superset/blob/ac104b470d9b5bc955b38a891354c3a3694ccc39/GEMINI.md)

Practice: AGENTS.md is the main LLM context guide. It covers pre-commit use, ongoing refactors, security-model reading, hold labels, code standards, test utilities, PR guidelines, and platform-specific instruction files. CLAUDE.md and GEMINI.md carry the same guide: each opens with the title "LLM Context Guide for Apache Superset" (gate-verified). Whether the three files are byte-identical copies was not checked.

- Followability: not run in this pass.
- Observed vs claimed: Observed, the repository is a large Flask/React web application with a PMC-based role system, a draft SIP folder, a detailed contributor portal, a security policy, and agent instructions. Claimed, the README calls Superset a "modern, enterprise-ready business intelligence web application", and the contributor overview calls it a "volunteer-driven project"; those are the project's descriptions of itself, not independent evidence.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The continuation layer was not studied in this pass. The OpenSSF Best Practices badge was not checked. The exact number of contributors beyond the first 500 was not enumerated. SIP issue states and vote outcomes were not opened because they live in the issue tracker and wiki rather than in files at the pinned commit. GitHub repository settings such as private vulnerability reporting were not inspected.
