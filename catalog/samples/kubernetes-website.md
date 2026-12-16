# kubernetes/website

Batch 1 sample (candidate 18), drafted by DeepSeek (chat, web search
on) in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: ee8a16e892f40c5da58832f70c85c5cc31f852ca, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/
- Kind: Documentation; the repository is the source for the Kubernetes website and documentation, built as a Hugo site
- Metadata: HTML and Markdown; Hugo extended with the Docsy theme; repository created 2016-02-10; about 5,452 stars and 15,801 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API listing runs to between 301 and 400 records (four pages returned entries, the fifth was empty), bots included
  - Decision authority: a small group; evidence: OWNERS_ALIASES lists exactly 10 names for sig-docs-website-owners (gate-verified from the file), and the roles page says only SIG Docs approvers and leads merge
  - Release surface: deployed; evidence: the README says the repository builds the Kubernetes website, and the participate page says merged content is published to kubernetes.io
  - Exposure: low; evidence: the README describes a Hugo static site, and the root contents show no server application or data store
  - Agent role: none; evidence: no AGENTS.md, CLAUDE.md, or similar instruction file exists at the root or in .github (gate-verified: a filename search returns only documentation pages about migrating telemetry and security agents, which are content, not instructions)
  - Work shape: several workflows; evidence: the contribute docs list improving content, creating content, translating docs, and managing release docs, and the contribute index adds blog contributions

## Signals

Foundation: Kubernetes is a graduated CNCF project (graduated 2018-03-06, per the CNCF announcement the draft cites). The signal is project-level context for this repository's governance.

OpenSSF Best Practices: no badge specific to this repository was verified; bestpractices.dev project 569 covers Kubernetes core, not this repository. ossrules.md: no listing found.

The remaining layers stand as Illustration.

## Layers

### Orientation

Records: [README.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/README.md) (the front door and local setup guide; last changed 2026-06-01); [contribute/_index.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/_index.md) (routes readers to docs, blogs, and the general contributor site); [docs.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/docs.md) (a newcomer roadmap and first-contribution flow; last changed 2026-11-07); [reviewing-prs.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/review/reviewing-prs.md) (invites anyone to review; last changed 2026-11-07); [roles-and-responsibilities.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/participate/roles-and-responsibilities.md) (defines Anyone, Member, Reviewer, and Approver); [style-guide.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/style/style-guide.md) (style expectations; last changed 2026-04-28); [advanced.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/advanced.md) (ambassador, release coordination, and chair roles)

Practice: The README points to contribution, style, and localization material. The contribute index separates documentation work from blog work and general Kubernetes contribution. docs.md turns those routes into diagrams for sign-up, review, and first pull request. Review and role pages then explain how a newcomer moves from commenter to reviewer to approver, while advanced.md explains the ambassador route and release coordination.

Why it seems to work: Several entry points converge on a short set of paths, and the role ladder is explicit. A newcomer can start by reviewing or filing an issue without first understanding the whole repository.

Scale fit and cost: It pays off for a large, multilingual contributor base because there are multiple on-ramps and a named mentor route. The cost is ongoing link and anchor maintenance, visible in the 2026-11-07 change that fixed broken links and anchors in contributor documentation.

Currency: Current. docs.md and reviewing-prs.md changed on 2026-11-07 and the head is 2026-12-06; the style guide changed on 2026-04-28.

### Contribution

Records: [CONTRIBUTING.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/CONTRIBUTING.md) (code of conduct, issue route, and PR route); [.github/PULL_REQUEST_TEMPLATE.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/.github/PULL_REQUEST_TEMPLATE.md) (asks for a description and an issue link; last changed 2024-02-01); [new-content/_index.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/new-content/_index.md) (CLA, branch choice, and one language per PR); [open-a-pr.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/new-content/open-a-pr.md) (GitHub-editor and local-fork workflows); [localization.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/localization.md) (existing and new localizations); [reviewing-prs.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/review/reviewing-prs.md) (review practice and labels); [suggesting-improvements.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/suggesting-improvements.md) (issue-first suggestions)

Practice: An outsider can file an issue or open a PR, but must sign the CLA, choose the right branch, and keep a PR to one language. New localizations need at least two contributors and a set of minimum content. Reviewers use labels, previews, and a checklist; a PR needs both lgtm and approve to merge. The files promise clear reviewer feedback and say changes go live a few minutes after merge (both promises are the project's claims; see Observed vs claimed).

Why it seems to work: The route from issue to PR to review is explicit, and automation carries labels and reviewer assignments. Templates and the branch table remove avoidable choices for new contributors.

Scale fit and cost: It pays off across many contributors and many localizations because the same review and PR rules apply broadly. The cost is long guidance that must track GitHub, Hugo, Prow, and localization changes; the PR template itself has not changed since 2024-02-01.

Currency: Current for the main guidance. Contributor docs changed on 2026-11-07, the README on 2026-06-01, and the new-content directory last changed in September 2026. The PR template is older but still present.

### Continuation

Records: [releases/_index.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/releases/_index.md) (release history, support windows, and end-of-life entries; last changed 2026-01-16); [version-skew-policy.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/releases/version-skew-policy.md) (supported version skew and upgrade order); [patch-releases.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/releases/patch-releases.md) (patch cadence and support period; last changed 2026-04-13); [release.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/releases/release.md) (the release cycle and code freeze); [new-features.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/new-content/new-features.md) (routes feature documentation to dev branches); [deprecation-guide.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/reference/using-api/deprecation-guide.md) (removed APIs by release; last changed 2025-05-16); [README.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/README.md) (explains how to regenerate API reference pages for a new release)

Practice: Release pages describe the supported minor versions and the patch support period. Version skew sets the allowed ranges between components. Patch releases document monthly cadence and a roughly 14-month support period, with a maintenance phase before end of life. Feature documentation for an upcoming release goes to a dev branch, and the deprecation guide records removed API versions by Kubernetes release.

Why it seems to work: Documentation is tied to release branches and generated release data, so the site can follow Kubernetes releases without hand-editing every release page. Readers can map a page to a supported version.

Scale fit and cost: It pays off at three Kubernetes releases per year with three supported minor branches. The cost is keeping deprecation entries and release data aligned, and release planning state lives outside this repository in kubernetes/sig-release.

Currency: Partly stale, in the standing-rule sense: the release records are reference pages that change when the policy changes, not logs of each release. Their dates: release index 2026-01-16, patch releases and version skew 2026-04-13, release cycle 2026-06-25. The deprecation guide last changed 2025-05-16 for v1.32, while a reference page was updated for v1.37 on 2026-09-16, so the guide's own entries lag the releases they describe.

### Decisions, scan level

Records: [style-guide.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/style/style-guide.md); [advanced.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/advanced.md)

Practice: Style guide changes go to a SIG Docs meeting agenda and are made by SIG Docs as a group. Advanced proposals are discussed in a SIG Docs meeting or on the mailing list. No ADR directory appears in the opened root listing.

### Governance and roles, scan level

Records: [OWNERS](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/OWNERS); [OWNERS_ALIASES](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/OWNERS_ALIASES); [roles-and-responsibilities.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/participate/roles-and-responsibilities.md); [participate/_index.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/docs/contribute/participate/_index.md)

Practice: OWNERS aliases define reviewers and approvers; Prow's blunderbuss and approve plugins use them. The role ladder runs Anyone, Member, Reviewer, Approver, with approvers and SIG Docs leads able to merge.

### Release and change, scan level

Records: [releases/_index.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/releases/_index.md); [patch-releases.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/releases/patch-releases.md); [release.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/content/en/releases/release.md)

Practice: Release branches, monthly patch cadence, 14-month support, end of life, and code freeze are documented.

### Security reporting, scan level

Records: [SECURITY.md](https://github.com/kubernetes/website/blob/ee8a16e892f40c5da58832f70c85c5cc31f852ca/SECURITY.md)

Practice: SECURITY.md points to security announcements, an external vulnerability reporting page, and supported versions. No private vulnerability reporting setting was observed.

### Agent instructions, scan level

Records: none found in the root contents or the .github listing, and none found by the gate's filename search.

Practice: No agent instruction file is present, and the agent role is none.

- Followability: not run in this pass.
- Observed vs claimed: Observed, the files define a static Hugo site, a reviewer and approver ladder, CLA and branch rules, localization teams, and release pages. Claimed, the README says a Kubernetes reviewer will provide clear, actionable feedback and that merged changes go live a few minutes later; those response-time and deployment promises are not proven by the files. The sourcing list expected kind Documentation, breadth many, authority a small group, and surface deployed; all four match.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. Decisions, governance and roles, release and change, and security reporting were scan level only. No repository settings page was opened, so private vulnerability reporting and branch protection are not observed. No roadmap or milestone file appears in the opened root or release directory listings; release planning routes to kubernetes/sig-release.
