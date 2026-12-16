# open-telemetry/opentelemetry.io

Batch 1 sample (candidate 19), drafted by DeepSeek (chat, web search
on) in two passes on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Pass 1 left the continuation layer empty and every date unread; one
correction round closed both. Gate note on file.

- Commit: 9326a69a93b1a83de6f46aa6295968a390e30a48, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/
- Kind: Documentation; the source for the OpenTelemetry website, project documentation, and blog, built with Hugo
- Metadata: JavaScript; Hugo static site hosted on Netlify; repository created 2019-04-29; 1,010 stars and 2,034 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API listing runs to between 501 and 600 records (five non-empty pages, the sixth empty)
  - Decision authority: a small group; evidence: the README's role section lists a members-only docs-maintainers team plus named approvers and triagers
  - Release surface: deployed; evidence: the README states the site is built with Hugo and hosted on Netlify
  - Exposure: low; evidence: the README describes a static documentation website; no network service or data store is described
  - Agent role: bounded; evidence: AGENTS.md gives AI agents site-specific build and testing pointers (gate-verified: a short routing guide into the repository's Site section), while pull-requests.md limits first contributions to primarily human-written work
  - Work shape: several workflows; evidence: the contributing index routes typo fixes, announcements, larger changes, and localization as distinct tasks

## Signals

Foundation: OpenTelemetry is a CNCF project; its graduation was verified at the gate during this campaign's study of the sibling specification repository (announcement dated 2026-05-21). The signal is project-level context for this repository's governance.

OpenSSF Best Practices badge: not verified in this pass. ossrules.md: the gate's check did not resolve, so no listing is claimed either way.

The remaining layers stand as Illustration.

## Layers

### Orientation

Records: [README.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/README.md) (entry point with contributor links, role lists, build host, and security route; last changed 2026-12-01); [CONTRIBUTING.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/CONTRIBUTING.md) (a short pointer to the contributing guide; last changed 2026-02-19); [contributing/_index.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/docs/contributing/_index.md) (newcomer paths, first-time issue guidance, and the warning that issues are not assigned; last changed 2026-10-05); [style-guide.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/docs/contributing/style-guide.md) (terminology and style rules; last changed 2026-05-29); [pull-requests.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/docs/contributing/pull-requests.md) (pull request workflow, CLA route, draft PR advice, and the generative AI policy; last changed 2026-10-15); [localization.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/docs/contributing/localization.md) (localization rules and maintainer contact routes; last changed 2026-10-27)

Practice: The repository root sends readers into a small set of contributor pages. The contributing index separates first-time contributors from larger changes, warns that issues are not assigned outside mentorship or onboarding, and points to the style guide, pull request guide, and localization guide. The style guide fixes terminology and says automation can enforce some rules. The pull request guide explains the fork, PR, CLA, and draft PR flow, and it restricts the first three contributions to primarily human-written work. The localization guide states what translators should and should not translate and routes questions to maintainers and Slack channels. The README lists maintainers, approvers, triagers, and emeritus contributors as role machinery and links to the community membership guide.

Why it seems to work: A newcomer has several visible entry points, from a short root pointer to task-specific pages. First-time contributors are told what not to do, such as claiming unassigned issues, before they open a pull request. Review roles are named separately from author guidance, so the path from contributor to reviewer is visible.

Scale fit and cost: The structure pays off for many contributors and for localization work because each task has its own page and its own audience. The cost is keeping several overlapping pages, the published site, and the repository guidance aligned as workflows change.

Currency: Current. The orientation records changed between 2026-02-19 and 2026-12-01, the latest being the README on 2026-12-01, within days of the head dated 2026-12-06. All dates gate-verified.

### Continuation

Records: [blog.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/docs/contributing/blog.md) (states that the blog communicates releases, milestones, and SIG news, and gives the submission and announcement process; last changed 2026-11-17); [announcements.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/docs/contributing/announcements.md) (announcements are Hugo pages with date and expiryDate fields that automatically show or hide banners; last changed 2026-01-14); [content/en/blog](https://github.com/open-telemetry/opentelemetry.io/tree/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/blog) (year folders from 2019 through 2026 holding dated project posts); [collector-roadmap](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/blog/2024/collector-roadmap/index.md) (a dated roadmap post for the Collector v1 effort, front matter date 2024-05-06); [2025-year-in-review](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/blog/2026/2025-year-in-review/index.md) (a dated retrospective of the 2025 site and localization work, front matter date 2026-01-09); [hugo.yaml](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/config/_default/hugo.yaml) (the site configuration; gate-verified: its only version entries are a chart library plugin version and a comment, with no documentation version setting); [config/_default](https://github.com/open-telemetry/opentelemetry.io/tree/9326a69a93b1a83de6f46aa6295968a390e30a48/config/_default) (a directory listing showing no versions file)

Practice: The repository carries project state forward through dated blog posts and expiry-scoped announcement banners, not through versioned documentation trees. The blog guide explicitly says the blog is where releases, milestones, and SIG news are communicated. The announcements guide uses Hugo date and expiryDate fields so banners appear and disappear on a schedule. Roadmap and year-in-review posts are normal blog entries with front matter dates. The site configuration and config directory hold no documentation version selector or versions file, so the docs are served as a single current tree rather than as multiple releases.

Why it seems to work: Dated blog posts give the project a chronological record without requiring maintainers to freeze old documentation. Announcement banners expire automatically, so the site does not accumulate stale notices. A single docs tree avoids the review and translation cost of maintaining parallel versions.

Scale fit and cost: This pays off for a documentation site with many contributors and eight locales, because translators and writers work against one current tree. The cost is that readers of older software releases cannot select a matching docs version, and project history depends on blog authors dating and tagging posts correctly.

Currency: Current. The continuation records changed between 2026-01-14 and 2026-11-17, the latest being blog.md on 2026-11-17, and the 2026 blog folder holds posts through 2026-11-12.

### Governance and roles, scan level

Records: [README.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/README.md) (the role section listing a members-only maintainer team, named approvers, named triagers, and named emeritus contributors, with links to the community membership guide; last changed 2026-12-01)

Practice: The repository names the roles that review and carry the docs work, separates current from emeritus members, and points to an external community membership guide for the role definitions.

### Agent instructions, scan level

Records: [AGENTS.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/AGENTS.md) (a short guide routing AI agents to the Site section for build, testing, design, implementation, and skills guidance; gate-verified content; last changed 2026-06-17); [pull-requests.md](https://github.com/open-telemetry/opentelemetry.io/blob/9326a69a93b1a83de6f46aa6295968a390e30a48/content/en/docs/contributing/pull-requests.md) (the generative AI contribution policy; last changed 2026-10-15)

Practice: AGENTS.md treats the site tree as the primary reference for tooling and conventions and points agents to theme-specific notes. The pull request guide permits AI assistance but requires human authorship for the first three contributions and makes the contributor responsible for validating generated content.

- Followability: not run in this pass.
- Observed vs claimed: Observed, the files show a Hugo site hosted on Netlify, contributor guides stored under content/en/docs/contributing, and a blog used to carry releases and milestones. Claimed, the README and CONTRIBUTING.md point readers to the published opentelemetry.io contributing page; that published page is the project's claim about itself and was not used as evidence for the layer records.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. Decisions, release and change, and security reporting were not studied beyond what appears in the orientation material; the security policy linked from the README was not opened. Contribution guidance was covered only through the orientation pages.
