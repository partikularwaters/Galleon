# envoyproxy/envoy

Batch 1 sample (candidate 11), drafted by DeepSeek (chat, web search
on) in two passes on 2026-12-07 and gated by Muse (Muse Spark 1.3).
The first pass returned the blank template; the second, after a
pointed correction, did the study. Gate note on file.

- Commit: c7806241222ae09952f0251621e41c28a4bc8b85, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/
- Kind: System Software; a cloud-native high-performance edge, middle, and service proxy written in C++
- Metadata: C++ with Bazel build tooling; repository created 2016-08-08; about 29,351 stars and 5,775 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API listing runs to 13 pages, the last partial and the next empty
  - Decision authority: several organizations; evidence: OWNERS.md lists senior maintainers and maintainers with contact addresses at google.com, redhat.com, apple.com, databricks.com, dropbox.com, netflix.com, pinterest.com, lyft.com, microsoft.com, and intel.com (gate-verified from the file at the pin)
  - Release surface: published; evidence: the releases page lists v1.40.2, v1.39.6, and v1.38.9, and RELEASES.md documents the stable release and backport system behind them
  - Exposure: exposed; evidence: the software is a network edge and service proxy that handles live traffic by design
  - Agent role: bounded; evidence: AGENTS.md (258 lines, gate-verified) gives AI coding agents explicit constraints, including human sign-off, no amending after review, no committing to main, and disclosure of AI assistance
  - Work shape: several workflows; evidence: GOVERNANCE.md lists parallel maintainer duties, RELEASES.md separates major, minor, security, and backport releases, and SECURITY.md runs a separate disclosure process

## Signals

Foundation status: Envoy is a CNCF hosted project; the README states "Envoy is hosted by the Cloud Native Computing Foundation (CNCF)". The signal covers the governance layer's context.

OpenSSF Best Practices badge: not verified in this pass. ossrules.md: not verified (the per-project check did not resolve at the gate).

The remaining layers stand as Illustration.

## Layers

### Governance and roles

Records: [GOVERNANCE.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/GOVERNANCE.md) (maintainer ladder, duties, on-call rotation, voting, xDS shepherds, extension policy; last changed 2024-12-02); [OWNERS.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/OWNERS.md) (senior maintainers, maintainers, Envoy mobile maintainers, senior extension maintainers, security team, and emeritus lists, with employer-domain contact addresses; last changed 2026-11-17); [CONTRIBUTING.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/CONTRIBUTING.md) (routes major features and extensions through maintainer discussion; last changed 2026-08-25)

Practice: The project publishes a maintainer path that starts with expressions of interest to the maintainers list and about two to three months of increasingly complex contributions, then moves to review duty. Maintainer responsibilities are enumerated: monitor email and Slack, triage issues, review pull requests, run CI triage, apply labels, keep PRs moving, and take part in security releases. A weekly on-call rotation makes one maintainer responsible for marshalling work rather than answering everything. Disputes that cannot be settled by discussion go to a maintainer vote, with senior maintainers holding two votes and normal maintainers one (gate-verified wording). The xDS API shepherds approve changes to the api/ tree and guide the xDS roadmap. Maintainers who stop contributing can move to emeritus status, and removal can also happen by vote.

Why it seems to work: Authority is written down at several levels rather than concentrated in one person. The ladder, the on-call rotation, and the voting rule give contributors a visible route to responsibility and give maintainers a way to resolve disagreements without inventing a process each time. The emeritus lists make turnover explicit.

Scale fit and cost: The model fits a project with a large contributor base and many organizations because it distributes review and triage duties and makes organizational sponsorship part of the maintainer path. The cost is a heavy written process: maintainers are expected to spend at least 25 percent of their time on Envoy (gate-verified), and the weekly on-call rotation adds coordination work.

Currency: Current. GOVERNANCE.md is a standing charter, last changed 2024-12-02; the roster it governs, OWNERS.md, last changed 2026-11-17, and RELEASES.md assigns release managers through 2026 Q4.

### Security reporting

Records: [SECURITY.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/SECURITY.md) (reporting channels, the Product Security Team, disclosure process, embargo practice, distributor list; last changed 2026-11-17); [README.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/README.md) (its security section points to the GitHub Security Advisory form and SECURITY.md)

Practice: Reporters are asked to open a GitHub Security Advisory as the preferred channel, with envoy-security@googlegroups.com as the alternative (gate-verified). The Product Security Team is made up of all maintainers on the private envoy-security list. A Fix Lead is chosen round-robin and coordinates the fix team, CVSS scoring, CVE request, and disclosure emails. On timelines, the policy is explicit that its timelines are suggestions: the Fix Lead drives the schedule using judgment based on severity and development time, public disclosures become ASAP for CVSS scores of 4 or more, and a vulnerability that affects only main and is fixed within 7 days of introduction (or is low severity) is handled in public. Private distributors receive candidate patches under the standard embargo process before public release.

Why it seems to work: The policy separates the reporting channel, the response team, and the disclosure schedule, and it says plainly which parts are judgment rather than promise. The distributor embargo gives downstream vendors time to stage fixes without making the embargo unbounded.

Scale fit and cost: The process suits a widely deployed proxy with many downstream distributors, because it coordinates patches across vendors and supported branches. The cost is significant: maintainers staff a private list, rotate a Fix Lead role, and run quarterly security releases.

Currency: Current. SECURITY.md last changed 2026-11-17, and it describes the process behind the recent security patch releases on the releases page.

### Release and change

Records: [RELEASES.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/RELEASES.md) (stable release definitions, backport rules, release manager table, major release schedule, cutting a release, security release schedule; last changed 2026-10-14); [changelogs/current](https://github.com/envoyproxy/envoy/tree/c7806241222ae09952f0251621e41c28a4bc8b85/changelogs/current) (per-change fragments grouped by behavior change, bug fix, deprecation, and new feature); the releases page

Practice: Active development happens on main, and major releases are cut from main on a fixed schedule, the 15th day of each quarter, with up to two weeks of acceptable delay and a three week hard deadline (gate-verified). Stable releases cover major releases, minor releases for versions from the last 12 months (gate-verified), security fixes, reliability fixes, and maintainer-approved bugfixes. Security fixes are owned by the security team and backported by stable release maintainers. A release manager and a Fix Lead are named quarter by quarter in a table that runs through 2026 Q4. Cutting a major release involves checking changelog fragments in changelogs/current, running a Bazel release tool, updating RELEASES.md, merging a PR, and letting CI create the tag and release branch. The release is then announced on the mailing lists and Slack.

Why it seems to work: The fixed quarterly date and the 12 month maintenance window make the release cadence predictable for downstream projects. Changelog fragments live in the tree next to the changes, so the release notes are assembled from records rather than reconstructed at the end. CI creates the tag after the release PR lands, which keeps the human decision and the mechanical tagging separate.

Scale fit and cost: This fits a project with many downstream consumers and a large backport load. The cost is a standing release manager rotation, a quarterly release checklist, and discipline in maintaining changelog fragments for every user-facing change.

Currency: Current. RELEASES.md schedules releases through 1.41.0 in 2027 and names 2026 Q4 release managers, and the changelogs/current directory shows changes dated December 5 and 6, 2026.

### Decisions, scan level

Records: [GOVERNANCE.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/GOVERNANCE.md) (conflict resolution and voting; xDS API shepherds); [CONTRIBUTING.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/CONTRIBUTING.md) (major feature discussion rules)

Practice: Decisions are expected to be worked out between the people involved; if that fails, maintainers decide, and if maintainers cannot decide, a simple majority vote applies with weighted votes. Major features above 100 altered lines or with user-facing behavior require a GitHub issue and maintainer agreement before work starts. xDS API changes are approved by the API shepherds, who also guide the xDS roadmap.

### Orientation, scan level

Records: [README.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/README.md); [CONTRIBUTING.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/CONTRIBUTING.md); DEVELOPER.md, linked from the README

Practice: The README gives the project description, documentation links, related repositories, contact lists, community meeting cadence, and security pointers. CONTRIBUTING.md routes newcomers to communication rules, coding style, the inclusive language policy, and the generative AI policy.

### Contribution, scan level

Records: [CONTRIBUTING.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/CONTRIBUTING.md); [AGENTS.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/AGENTS.md)

Practice: Small patches and bug fixes need no prior communication; major features need an issue and design agreement; extensions must follow the extension policy. The inclusive language policy forbids terms such as whitelist, blacklist, master, and slave. The generative AI policy allows AI assistance when the submitter understands the code and discloses the assistance.

### Continuation, scan level

Records: [OWNERS.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/OWNERS.md) (emeritus maintainers and emeritus code owners sections); [GOVERNANCE.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/GOVERNANCE.md) (maintainer loss and on-call sections)

Practice: Maintainers who become inactive move to emeritus status, and the project records emeritus maintainers and code owners by name. The weekly on-call rotation keeps a named maintainer responsible for triage even when individual maintainers are unavailable.

### Agent instructions, scan level

Records: [AGENTS.md](https://github.com/envoyproxy/envoy/blob/c7806241222ae09952f0251621e41c28a4bc8b85/AGENTS.md) (258 lines; last changed 2026-11-30); [.agents/threat_model](https://github.com/envoyproxy/envoy/tree/c7806241222ae09952f0251621e41c28a4bc8b85/.agents/threat_model)

Practice: AGENTS.md is written for AI coding agents and names sub-guides for OpenSSL compatibility, the api/ tree, and the GitHub Copilot cloud agent. Its critical rules are gate-verified: the human user must sign off commits with git commit -s and agents must never write a Signed-off-by trailer themselves; agents must not amend, force-push, or rebase after a PR has received human review; agents must never commit to main; agents must push to a personal fork. It also routes agents to CONTRIBUTING.md, STYLE.md, and the extension policy before work.

- Followability: not run in this pass.
- Observed vs claimed: The repository's README says Envoy is hosted by CNCF; that is the project's own statement and the foundation evidence opened in this pass. The README also calls Envoy a cloud-native edge, middle, and service proxy, which matches the software's role as a network data plane. No external project website or blog was used as layer evidence.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The OpenSSF badge and the ossrules listing are unverified. CODEOWNERS was not read. No formal decision-record directory was found, so the decisions layer is scan level only. The changelogs/current directory was listed but no individual changelog fragment was opened.
