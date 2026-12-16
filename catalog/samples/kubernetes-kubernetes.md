# kubernetes/kubernetes

Batch 1 sample (candidate 10), drafted by DeepSeek (chat, web search
on) in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: d576041686e15799e3a81389c1164bc1bbff0df7, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/
- Kind: System Software; a container orchestration system that manages deployment, scaling, and operation of containerized applications across hosts
- Metadata: Go, with Go modules; repository created 2014-06-06; about 128,965 stars and 45,055 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API listing runs to four full pages of 100 records with the fifth page empty, 400 listed contributor records; that listing is the endpoint's own count, not a census of everyone who has ever committed
  - Decision authority: several organizations; evidence: OWNERS_ALIASES divides approval among many SIG and area aliases, and the README routes governance to the community and steering repositories; the files do not list approvers' employer affiliations, so the value rests on the structure, many semi-autonomous SIGs under a steering committee, rather than on named employers
  - Release surface: published; evidence: the releases page shows v1.38.0-rc.0 published 2026-12-04 and v1.37.3 published 2026-11-25 (both gate-verified against the API releases page)
  - Exposure: exposed; evidence: the software is a control plane that manages applications across many hosts over the network, per the README and the api and cmd control-plane directories
  - Agent role: bounded; evidence: AGENTS.md (40 lines, gate-verified) gives agents explicit constraints, and the pull request template asks for AI usage disclosure
  - Work shape: accumulating records; evidence: the CHANGELOG directory holds one changelog file per version, and OWNERS_ALIASES accumulates reviewer and approver groups over time

## Signals

B (OpenSSF Best Practices): the project is enrolled as project 569, https://www.bestpractices.dev/projects/569, badge at https://www.bestpractices.dev/projects/569/badge. The project's page was opened at the gate; its level is not stated in the page text as fetched, so no level is claimed here. The badge program's criteria cover contribution and security reporting practices.

Foundation status: Kubernetes is a CNCF project, https://www.cncf.io/projects/kubernetes/, and the repository README states the CNCF hosting. The signal covers the governance layer's context.

ossrules.md: no listing; the per-project API address returns 404 (gate-verified).

The governance layer therefore stands behind a verified foundation signal, and the contribution and security layers behind an enrolled badge project whose level is unclaimed; the remaining layers stand as Illustration.

## Layers

### Governance and roles

Records: [OWNERS](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/OWNERS) (routes root reviews to dep-reviewers and dep-approvers, with sig-architecture-approvers for root files and an emeritus approver list; last changed 2025-09-17); [OWNERS_ALIASES](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/OWNERS_ALIASES) (defines the SIG-scoped, API-scoped, release, feature, and dependency reviewer and approver aliases; last changed 2026-11-04); [.github/OWNERS](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/.github/OWNERS) (assigns contributor-experience reviewers and approvers); [README.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/README.md) (routes governance to the community repository's governance file and to the steering repository)

Practice: Approval authority is split by path and by alias. Dependency files go to dep-approvers, root files to architecture approvers, and subsystem review to SIG aliases. The root OWNERS file also lists emeritus approvers. The README does not hold the governance rules itself; it points to sibling governance records.

Why it seems to work: Reviewers are routed by subsystem and file type instead of a single global approver list. The alias file makes domain ownership explicit and lets many SIG groups carry review without duplicating rules in every OWNERS file.

Scale fit and cost: This fits a large codebase with many subsystems. The cost is keeping dozens of aliases current; OWNERS_ALIASES is about 13 KB, and the repository shows recent cleanup of inactive approvers. Succession is visible only through emeritus entries, not a separate succession policy.

Currency: Current. OWNERS_ALIASES last changed 2026-11-04, against commits at head on 2026-12-06 and a release on 2026-12-04. The root OWNERS file itself last changed 2025-09-17.

### Decisions

Records: [README.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/README.md) (its Roadmap section routes releases, feature tracking, and backlogs to the Kubernetes Enhancements repository); [OWNERS_ALIASES](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/OWNERS_ALIASES) (a conformance alias comment links to a KEP file in the enhancements repository). The root listing shows no local decisions directory or proposal register, and the docs directory contains only .gitignore and OWNERS.

Practice: This repository holds no local decision register. Design decisions, feature tracking, and roadmap state are routed to the sibling enhancements repository. The only in-repo decision routes are the README Roadmap link and the conformance KEP reference in OWNERS_ALIASES.

Why it seems to work: The code repository stays focused on implementation, while one central enhancement process holds proposal state. Contributors do not have to reconcile multiple decision logs.

Scale fit and cost: A central register avoids scattered decision records across many repositories. The cost is that decisions cannot be read from this repository alone, and the sibling register must stay healthy.

Currency: Current as a route. README last changed 2026-07-26 and OWNERS_ALIASES on 2026-11-04, against a release on 2026-12-04. No local decision record exists to date separately.

### Contribution

Records: [CONTRIBUTING.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/CONTRIBUTING.md) (525 characters, gate-verified: contributors must sign the CLA, and the file routes readers to the community contributor guide; last changed 2020-11-18); [.github/PULL_REQUEST_TEMPLATE.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/.github/PULL_REQUEST_TEMPLATE.md) (asks for PR type, purpose, related issue, reviewer notes, user-facing change with a release-note block, and AI usage disclosure; last changed 2026-09-17); [OWNERS](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/OWNERS) (path-based review routing); [.github/OWNERS](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/.github/OWNERS) (contributor-experience reviewers); [AGENTS.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/AGENTS.md) (contribution rules for tests, focused changes, commit hygiene, and AI disclosure)

Practice: An outsider must sign the CLA, read the external contributor guide, and use the PR template. The template captures release-note impact and AI use. OWNERS files assign reviewers and approvers by path. AGENTS.md repeats some contribution expectations for agent-assisted changes.

Why it seems to work: The local entry file is short and the PR template captures the information maintainers need for release notes and review. OWNERS routing sends each change to the right subsystem reviewers instead of a general queue.

Scale fit and cost: This scales because review routing and PR prompts are uniform across many contributors. The cost is that the main contributor guide is external to this repository, and CONTRIBUTING.md is only a signpost. The files do not promise review time or acceptance.

Currency: Stale at the entry record. CONTRIBUTING.md last changed 2020-11-18, while the PR template last changed 2026-09-17 and the repository has commits on 2026-12-06. The signpost still routes correctly; the record itself is six years old.

### Continuation

Records: [README.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/README.md) (routes roadmap and feature tracking to the Enhancements repository); [CHANGELOG/CHANGELOG-1.37.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/CHANGELOG/CHANGELOG-1.37.md) (one of the versioned changelog files, last changed 2026-11-25, the day v1.37.3 published; the v1.38.0-rc.0 release of 2026-12-04 links its own CHANGELOG-1.38.md)

Practice: This repository carries release history through versioned changelog files and published releases. It does not contain a local roadmap or status tracker; that state is routed to the Enhancements repository. No local milestone file was observed.

Why it seems to work: Release notes and versioned changelogs preserve what changed, while the enhancement tracker preserves what is planned. Each record has a clear home.

Scale fit and cost: This fits a project with frequent releases and many parallel feature streams. The cost is split state: a reader must use the changelog for shipped changes and the sibling tracker for planned work.

Currency: Current. The versioned changelogs track the releases they describe (the 1.37 file changed the day its patch release published), and the head commit is dated 2026-12-06.

### Orientation, scan level

Records: [README.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/README.md); [SUPPORT.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/SUPPORT.md)

Practice: The README explains what Kubernetes is, routes users to documentation, routes developers to the community repository, and points support questions to external channels. SUPPORT.md says GitHub is for bugs and feature requests, not usage support, and lists documentation, Stack Overflow, Slack, and the forum.

### Release and change, scan level

Records: [CHANGELOG/CHANGELOG-1.37.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/CHANGELOG/CHANGELOG-1.37.md) and the releases page

Practice: Releases are published by the k8s-release-robot account with versioned changelogs; the page shows a prerelease (v1.38.0-rc.0, 2026-12-04) and patch releases (v1.37.3 and v1.36.7, both 2026-11-25).

### Security reporting, scan level

Records: [.github/SECURITY.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/.github/SECURITY.md) (last changed 2019-06-14); [SECURITY_CONTACTS](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/SECURITY_CONTACTS) (last changed 2023-10-10)

Practice: SECURITY.md routes supported versions and vulnerability reporting to Kubernetes website pages. SECURITY_CONTACTS names the security contacts used by the Security Response Committee and says vulnerabilities must not be reported directly to those names.

### Agent instructions, scan level

Records: [AGENTS.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/AGENTS.md) (40 lines; last changed 2026-10-15); [.github/PULL_REQUEST_TEMPLATE.md](https://github.com/kubernetes/kubernetes/blob/d576041686e15799e3a81389c1164bc1bbff0df7/.github/PULL_REQUEST_TEMPLATE.md)

Practice: AGENTS.md opens with communication preferences (dry, concise, comments explain why, actionable error messages) and constraints (generated files are read-only, go.mod and go.work are generated, use the pin scripts), and goes on to rules on focused changes, tests, generated-file handling, license headers, AI-use disclosure, commit-message forms, and squashing fixups. The PR template also asks for AI usage disclosure.

- Followability: not run in this pass.
- Observed vs claimed: The README claims CNCF hosting and routes governance to community and steering records; this repository does not contain those governance records. The README claims the Enhancements repository provides release, feature-tracking, and backlog information; this repository contains changelogs and a route, not the tracker itself. The CNCF project page claims 171,861 total contributors and 38,052 GitHub stars; the GitHub API repository page opened here shows 128,965 stars and the contributors API lists 400 records. These are claims with different scopes and dates, not reconciled counts.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. No local decision register, roadmap, steering file, or succession policy was found in the root or docs listings; sibling repositories were not read as evidence. The badge level is unclaimed (see Signals). No repository settings page was opened, so no settings-held practices are recorded. Orientation, release and change, security reporting, and agent instructions were treated at scan level only.
