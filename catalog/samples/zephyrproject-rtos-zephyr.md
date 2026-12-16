# zephyrproject-rtos/zephyr

Batch 1 sample (candidate 20), drafted by DeepSeek (chat, web search
on) in two passes on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Pass 1 returned the blank template; a step-by-step correction in the
same conversation produced the study. All of the draft's file dates
were weeks off and are corrected to the gate's reads below. Gate note on file.

- Commit: fd3e8135dc0a70df86397f514b91455da911a3c2, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/
- Kind: System Software; a real-time operating system for resource-constrained devices
- Metadata: C; repository created 2016-05-26; 17,267 stars and 10,664 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API listing is paginated well past its first page; the draft counted only that the first page was full, and the exact total was not read
  - Decision authority: a small group; evidence: doc/project/tsc.rst defines a Technical Steering Committee, and MAINTAINERS.yml states that adding an area or changing an area's maintainers requires TSC approval (gate-verified wording)
  - Release surface: published; evidence: doc/releases/index.rst lists supported releases and release notes, and doc/releases/release-notes-4.5.rst is a published release record
  - Exposure: low; evidence: README.rst describes an RTOS for resource-constrained embedded systems, not a network service
  - Agent role: bounded; evidence: AGENTS.md contains instructions for AI coding agents working in the repository (gate-verified: a digest of the contribution docs plus the things CI and maintainers reject most often; last changed 2026-12-01 by author date)
  - Work shape: several workflows; evidence: MAINTAINERS.yml lists many independent areas, and doc/project/release_process.rst describes an ongoing release cycle

## Signals

B: OpenSSF Best Practices project 74 is this project (the gate opened the project page and confirmed it describes the Zephyr Project RTOS). The level is filed as gold on two campaign records: the intake record for this candidate ("B gold") and the draft's search result ("300% tiered", the gold band); the fetched project page text does not itself print the level line, so the level rests on those two records rather than on the page.

Foundation: Zephyr is a Linux Foundation project; no foundation page was opened in this pass, so no foundation mark is filed. ossrules.md: not verified in this pass.

The remaining layers stand as Illustration, except where the gold criteria cover a layer once the level is confirmed on the page.

## Layers

### Orientation

Records: [README.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/README.rst) (routes readers to the Introduction and Getting Started Guide; last changed 2026-11-18); [getting_started/index.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/develop/getting_started/index.rst) (installation and first-build steps for Ubuntu, macOS, and Windows; last changed 2026-07-20); [guidelines.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/contribute/guidelines.rst) (contribution workflow, licensing, and prerequisites); [contributor_expectations.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/contribute/contributor_expectations.rst) (pull request shape, testing expectations, and RFC use; last changed 2026-10-14)

Practice: A newcomer is routed from the repository README to the documentation site for the Getting Started Guide, and the same guide is present in the documentation tree. Contribution rules are split between general guidelines and specific expectations for pull requests.

Why it seems to work: The entry points are short and point to maintained pages, so the repository front page does not need to duplicate installation detail, while the in-tree guide remains close to the code.

Scale fit and cost: This scales because the orientation material is layered by audience: users go to the Getting Started Guide, contributors go to guidelines and expectations. The cost is keeping links and version-specific instructions aligned across README, getting started, and contribution pages.

Currency: Current. The orientation records changed between July and November 2026, the README most recently on 2026-11-18, within the current release cycle (the head is dated 2026-11-08 by author date).

### Continuation

Records: [proposals.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/project/proposals.rst) (distinguishes a project roadmap from a release plan and describes issue types used to track future work; last changed 2026-11-25); [releases/index.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/releases/index.rst) (supported releases, LTS releases, EOL dates, and the planned 4.6 release; last changed 2026-10-14); [release_process.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/project/release_process.rst) (LTS phases and the cadence for LTS publication; last changed 2026-10-14); [api_lifecycle.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/develop/api/api_lifecycle.rst) (API maturity and deprecation timing)

Practice: The project separates strategic roadmaps from tactical release plans. An LTS release is maintained for an extended period, at least 5 years (gate-verified wording in the release process), with phased support from general fixes to security-only fixes. API deprecation is tied to release counts: a stable API must be marked deprecated in at least two full releases before removal (gate-verified in api_lifecycle.rst: "Deprecation Time (stable APIs): 2 Releases").

Why it seems to work: Separating roadmap from release plan keeps long-term direction from being confused with the specific features of the next release. LTS phases and API deprecation rules give downstream users predictable maintenance windows.

Scale fit and cost: This suits a project with commercial adopters and certification needs. The cost is maintaining separate roadmap, release plan, LTS branch, and deprecation records, and keeping the release index synchronized with actual EOL dates.

Currency: Current. The continuation records changed between October and November 2026, proposals most recently on 2026-11-25; the releases index lists the next release, 4.6, as targeted for April 2027 (per the draft).

### Governance and roles

Records: [MAINTAINERS.yml](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/MAINTAINERS.yml) (a large structured file, about 180 KB, listing areas with status values, maintainers, collaborators, labels, and files; its header states the approval rules: adding a new area requires approval from the TSC or its representatives, and changing an area's maintainers requires TSC approval as well as approval by the area's maintainers; gate-verified; last changed 2026-11-07); [tsc.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/project/tsc.rst) (defines the Technical Steering Committee, its decision-making and voting rights, and its responsibilities; last changed 2026-05-06); [project_roles.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/project/project_roles.rst) (defines Contributor, Collaborator, and Maintainer roles and how people move between them; last changed 2026-10-27)

Practice: Technical direction and maintainer changes are decided by a TSC, while day-to-day ownership is distributed across many named areas in MAINTAINERS.yml. Maintainers are responsible for specific subsystems; collaborators are involved contributors; contributors are any community members. The roles document describes a meritocratic path from contributor to collaborator and maintainer.

Why it seems to work: The TSC provides a single decision point for cross-project matters and maintainer appointments, while MAINTAINERS.yml scales ownership across hundreds of subsystems. The roles document makes the progression explicit.

Scale fit and cost: This pays off in a large project with many vendors and subsystems because each area has a named owner and escalation path. The cost is keeping MAINTAINERS.yml accurate and running a TSC that can review maintainer changes.

Currency: Current as standing rules. MAINTAINERS.yml changed on 2026-11-07 and project_roles.rst on 2026-10-27; tsc.rst last changed 2026-05-06 and describes the current committee structure.

### Release and change

Records: [release_process.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/project/release_process.rst) (the time-based release cycle, merge window, feature freeze, release candidates, and LTS handling; gate-verified: each release's merge window lasts approximately five months; last changed 2026-10-14); [releases/index.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/releases/index.rst) (supported releases, EOL dates, and the planned next release); [release-notes-4.5.rst](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/doc/releases/release-notes-4.5.rst) (the release notes for Zephyr 4.5.0; last changed 2026-10-07)

Practice: Zephyr releases on a roughly six-month cadence, targeting April and October (per the draft; the gate verified the five-month merge window the cadence is built from). Each cycle has a development phase where features merge, followed by a stabilization phase where only fixes and documentation changes are accepted unless the TSC grants an exception. Release candidates are tagged, and a release branch is created after each stable release for point releases. Release notes and migration guides are the published records of each release.

Why it seems to work: Time-based releases prevent one unfinished feature from delaying the whole release, and the merge-window and feature-freeze phases make the cutoff explicit. Published release notes and migration guides give users a record of what changed and what they must do.

Scale fit and cost: This fits a project with many contributors and downstream product users because the schedule is predictable and the stabilization phase protects quality. The cost is the release management work of tagging candidates, running QA, and writing release notes and migration guides.

Currency: Current. The release process and releases index last changed on 2026-10-14, within the current cycle.

### Agent instructions, scan level

Records: [AGENTS.md](https://github.com/zephyrproject-rtos/zephyr/blob/fd3e8135dc0a70df86397f514b91455da911a3c2/AGENTS.md) (gate-verified: titled "Zephyr RTOS: instructions for AI coding agents", a digest of the contribution documentation plus the things CI and maintainers reject most often; last changed 2026-12-01 by author date)

Practice: The guide digests the contribution rules for agents and names the failure modes reviewers reject most, rather than restating the full documentation.

- Followability: not run in this pass.
- Observed vs claimed: Observed, the files show a TSC, a structured maintainer file with TSC approval rules, a written release process with LTS and deprecation rules, and release notes. Claimed, the project website describes Zephyr as a scalable RTOS; that claim was not used for any layer. The OpenSSF badge is recorded under Signals, not as repository evidence.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The exact contributor total was not read. Decisions, contribution, and security reporting were not studied in this pass. The draft's LTS publication interval (every 2.5 to 3 years) was not in the lines the gate read and is not carried; the verified LTS fact is the maintenance period of at least 5 years.
