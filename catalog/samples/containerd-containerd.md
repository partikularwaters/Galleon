# containerd/containerd

Batch 1 sample (candidate 21), drafted by DeepSeek (chat, web search
on) in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 90767ebaf64e824394ebb29019666676e978c9d1, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/
- Kind: System Software; a Go container runtime daemon that manages the host container lifecycle, image transfer and storage, execution, and low-level storage and network attachments
- Metadata: Go; repository created 2015-11-13; 21,563 stars and 4,255 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API listing runs past four full pages of 100 entries, so more than 400 contributor records
  - Decision authority: a small group; evidence: RELEASES.md assigns release owners from active maintainers and CONTRIBUTING.md requires maintainer approval for automated pull requests; no GOVERNANCE, MAINTAINERS, or CODEOWNERS file was present at the root or in .github
  - Release surface: published; evidence: the releases page shows versioned releases and release notes, including containerd 2.4.3 (gate-verified: v2.4.3 published 2026-12-03)
  - Exposure: exposed; evidence: the README describes a daemon that manages the complete container lifecycle, image transfer and storage, execution, and network attachments on the host; security advisories include critical runtime issues
  - Agent role: bounded; evidence: AGENTS.md requires human review and maintainer approval for automated pull request creation, and routes AI-assisted work to the org guide's coding-agent policy; CONTRIBUTING.md states that pull requests must be opened by a human and that AI-assisted content must be reviewed by the human author
  - Work shape: several workflows; evidence: the README lists image transfer, storage, container execution and supervision, and storage and network attachments; SCOPE.md lists execution, distribution, snapshots, and metrics as separate in-scope areas

## Signals

B: OpenSSF Best Practices project 1271 is this project (gate-verified by opening the project page), and its badge level reads **passing** in the page's badge image text. The draft's search snippet called it a Baseline badge; the page itself says passing, and passing is what is filed.

Foundation: containerd is a graduated CNCF project, per the README at the pinned commit.

ossrules.md: no listing verified in this pass.

The remaining layers stand as Illustration.

## Layers

### Release and change

Records: [RELEASES.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/RELEASES.md) (the versioning and release plan: semantic versioning, release cadence, release branches, release owners, support horizons, backporting, upgrade paths, API stability, and deprecated features; last changed 2026-12-01); the releases page (the published release record; v2.4.3 with release notes, published 2026-12-03, gate-verified)

Practice: Major and minor releases are made from main; patch releases come from release branches; releases are GPG signed and announced on the releases page. Minor releases run on a four-month cadence, scheduled for April, August, and December, synchronized with Kubernetes (gate-verified wording in RELEASES.md). Each release gets at least two owners who are active maintainers, and the release-owners section makes them responsible for creating the release and keeping it on time. Regular releases are supported for 8 months after a minor release, and one release per year is designated LTS, maintained for longer (gate-verified). The support table marks releases as Future, Alpha, Beta, RC, Active, Extended, LTS, or End of Life.

Why it seems to work: The cadence is tied to an external consumer schedule, Kubernetes, while separate release branches and named owners keep patch and LTS work from depending on one person. The support table makes the difference between normal and LTS support visible.

Scale fit and cost: The model fits a project with multiple concurrent release branches and downstream consumers. It costs named release owners, branch maintenance, backport review, and LTS support commitments.

Currency: Current. RELEASES.md last changed 2026-12-01, the latest release 2.4.3 was published 2026-12-03, and the head is dated 2026-12-06.

### Continuation

Records: [ROADMAP.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/ROADMAP.md) (defines roadmap work through issues labeled roadmap and milestones; last changed 2023-01-17); [RELEASES.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/RELEASES.md) (the current release-state table, the LTS and support horizons, the sequential upgrade path, and the deprecated-features table with target removal releases)

Practice: The project does not keep a static feature roadmap in ROADMAP.md; it routes roadmap tracking to issue labels and milestones. Continuation of support state is carried in RELEASES.md, including end-of-life dates, LTS owner names, planned milestones, and deprecation removal targets. Upgrades are supported between sequential minor releases and between sequential LTS releases.

Why it seems to work: Issue labels and milestones can move with active development, while the release and deprecation tables provide dated commitments that downstream users can plan against. Deprecation warnings are explicitly allowed to be backported to supported branches.

Scale fit and cost: This fits a project with many small changes and several supported branches, but it depends on milestone grooming and on maintainers keeping the release-state table current. The ROADMAP file itself is not the live source, so readers must follow its route to issues and milestones.

Currency: Mixed, in the standing-rule sense: RELEASES.md changed 2026-12-01 and its tables are the live record, current against the 2026-12-03 release. ROADMAP.md last changed 2023-01-17; as a file it is old, but its content is a route, not a dated roadmap, and the route still points at the live tracking.

### Governance and roles

Records: [CONTRIBUTING.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/CONTRIBUTING.md) (contribution expectations, pull request rules, automated and AI-generated contribution rules, and code style; last changed 2026-08-20); [RELEASES.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/RELEASES.md) (release-owner responsibilities, active-maintainer eligibility, committer ownership of active releases, LTS owner duties, and maintainer discretion over platform tiers and feature backports); [AGENTS.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/AGENTS.md) (maintainer approval and human-review gates for AI-assisted work; last changed 2026-08-21); [SCOPE.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/SCOPE.md) (maintainers choose defaults and decide whether additional implementations enter the core repository; last changed 2023-03-14). No GOVERNANCE, MAINTAINERS, or CODEOWNERS file was found at the root or in .github; the project's governance records live in the separate containerd/project repository, which is outside this study's evidence.

Practice: Authority is concentrated in maintainers and committers rather than in a separate in-repo council. Release owners must be active maintainers, and at least two owners are required. Active release branches are maintained by all committers. Maintainers decide platform tier changes, accept or reject feature backports, and approve automated pull request creation. CONTRIBUTING.md makes the human author responsible for AI-generated or AI-assisted submissions.

Why it seems to work: Decision rights are attached to concrete release and contribution duties instead of a separate governance layer. The release-owner rule supplies succession experience because one owner must have served before (per the draft; the owners section itself was gate-verified for the responsibility wording).

Scale fit and cost: The model fits a core runtime with a relatively small maintainer group and many contributors. It costs maintainer review time and requires a steady pool of maintainers willing to own release branches and LTS support.

Currency: Current as standing rules. RELEASES.md changed 2026-12-01; CONTRIBUTING.md and AGENTS.md last changed in August 2026; releases continued through 2026-12-03.

### Orientation, scan level

Records: [README.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/README.md) (project description, CNCF status, getting-started routes, nightly-build caveats, and runtime requirements); [docs/getting-started.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/docs/getting-started.md) (installation and first-use steps)

Practice: The README points newcomers to ops documentation, namespaces, client options, contributing, and getting started. The getting-started document covers installation from official binaries, runc and CNI prerequisites, and basic use.

### Contribution, scan level

Records: [CONTRIBUTING.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/CONTRIBUTING.md); [AGENTS.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/AGENTS.md)

Practice: Contributors must read the org-wide guide, open pull requests as humans, get maintainer approval before automated pull request creation, run checks and tests, and document user-facing changes. AGENTS.md routes agents through contribution, scope, API stability, daemon configuration, build, protobuf, lint, and test requirements before changing code (gate-verified in substance: it routes AI-assisted work to the org guide's Coding Agent Usage policy, requires checking SCOPE.md before adding a capability, and names make check as the lint step).

### Security reporting, scan level

Records: no SECURITY.md exists in this repository (gate-verified: a filename search returns no hits). The GitHub security advisories page for this repository states that new vulnerabilities can be reported privately to maintainers and lists published advisories. Held in settings, not as a repository file.

Practice: Security reports are routed through GitHub private vulnerability reporting to maintainers rather than through an in-repo security policy file. Published advisories include critical and moderate runtime issues.

### Agent instructions, scan level

Records: [AGENTS.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/AGENTS.md) (a substantive agent guide, about 4,500 characters, covering preparation, scope checks, API stability, daemon configuration, build and validation, and subsystem documentation; gate-verified); [CLAUDE.md](https://github.com/containerd/containerd/blob/90767ebaf64e824394ebb29019666676e978c9d1/CLAUDE.md) (a small pointer file, per the draft)

Practice: AGENTS.md requires agents to read CONTRIBUTING.md and the org-wide contribution guide, check SCOPE.md before adding capabilities, read public API and daemon configuration stability rules before changing those areas, run make check and the relevant tests, and leave ambiguous behavior or API names to the human contributor. Automated pull request creation requires prior maintainer approval.

- Followability: not run in this pass.
- Observed vs claimed: Observed, the files show a Go daemon with published releases, detailed release and support tables, a ROADMAP.md that is a route rather than a roadmap, no in-repo GOVERNANCE or MAINTAINERS file, and maintainer gates in CONTRIBUTING.md, RELEASES.md, and AGENTS.md. Claimed, the README calls the project "industry-standard" and states CNCF graduation; RELEASES.md states the four-month minor cadence and LTS support. The draft noted the observed release table is close to that cadence but not exact: 2.3 started 2026-04-30, 2.4 started 2026-09-16, and 2.5 is planned for 2027-01-06.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The decisions layer was not studied; no ADR or decision log was seen at the root or in .github. The exact contributor total was not read. Older release notes and workflow files were not studied.
