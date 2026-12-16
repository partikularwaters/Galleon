# calcom/cal.diy

Batch 1 sample (candidate 8), drafted by DeepSeek (chat, web search
on) in two passes on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Pass 2 answered a seven-item correction note. Gate note on file.

- Commit: ae027bb70e694e2d2c44569f398d6cbcee0389b1, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/calcom/cal.diy/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/
- Kind: Application Software; a TypeScript scheduling platform built with Next.js, Prisma, and tRPC, intended for self-hosting
- Metadata: TypeScript; Next.js, Prisma, tRPC; repository created 2021-03-22; about 50,630 stars and 15,841 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: issue #30126 records 52 distinct contributors in the last 100 commits (gate-verified by opening the issue)
  - Decision authority: one person; evidence: issue #30126 states every recent merge came from a single person, and no governance files exist. This disagrees with the sourcing expectation of "a small group"; the evidence supports one person
  - Release surface: published; evidence: the releases page shows tags such as v6.2.0 (published 2026-03-01), and the README links a Docker image
  - Exposure: exposed; evidence: the software is an internet-facing scheduling platform that handles bookings, availability, and calendars, and integrates with Google Calendar, Microsoft 365, Zoom, and HubSpot; AGENTS.md warns against exposing credential.key
  - Agent role: bounded; evidence: AGENTS.md gives explicit boundaries (always do, ask first, never do), PR size limits, and a PR checklist
  - Work shape: several workflows; evidence: the repository spans a scheduling engine, an app store, API v2, Docker deployment, and CI workflows

## Signals

C (curated): ossrules.md lists this project, https://ossrules.md/calcom/cal.diy, covering the agent-instructions layer. The listing's primary path is AGENTS.md, evaluated 2026-09-17 against revision ab21c7f8, which is the file's current revision at the pin (last changed 2026-04-15, gate-verified); it tracks five skills and the patterns contribution-etiquette, worked-examples, behavioral-conditioning, and skill-routing.

OpenSSF Best Practices badge: no project found; the bestpractices.dev search returned zero projects.

Foundation status: none.

The agent-instructions layer therefore carries a verified signal; the remaining layers stand as Illustration.

## Layers

### Agent instructions

Records: [AGENTS.md](https://github.com/calcom/cal.diy/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/AGENTS.md) (the root agent guide: do and do not rules, PR size limits, commands, boundaries, project structure, tech stack, code examples, API v2 import rules, a PR checklist, a when-stuck section, and an opt-in spec-driven workflow; last changed 2026-04-15); [CLAUDE.md](https://github.com/calcom/cal.diy/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/CLAUDE.md) (a symlink to AGENTS.md); the agents/ directory the guide routes to, holding README.md, rules/, commands.md, and knowledge-base.md

Practice: AGENTS.md tells an AI agent to act as a senior Cal.diy engineer prioritizing type safety, security, and small, reviewable diffs. Its do rules include using select in Prisma, import type, and early returns; its do not rules are gate-verified verbatim: never use as any, never expose credential.key, never commit secrets, never modify generated files, never create PRs over 500 lines or 10 files. Boundaries separate always-do, ask-first, and never-do actions. The guide routes agents to the agents/ directory for extended rules and commands, and to SPEC-WORKFLOW.md for an optional spec-driven workflow.

Why it seems to work: The instructions are concrete and scoped. They name file paths, commands, error classes, and limits, so an agent can follow them without guessing. The PR size limits and the always-ask-first list reduce the chance of large, hard-to-review changes and risky operations.

Scale fit and cost: In a monorepo with many contributors, explicit agent rules lower review burden and make agent-generated changes more predictable. The cost is keeping the rules current as the codebase changes.

Currency: Cannot be confirmed current from dates alone. AGENTS.md last changed 2026-04-15, while the repository's last commit is 2026-11-13. The guide is a standing rule set rather than a record of activity, and no later change to it was found.

### Contribution

Records: [CONTRIBUTING.md](https://github.com/calcom/cal.diy/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/CONTRIBUTING.md) (house rules, approved-issue policy, PR expectations, file naming conventions, build, test, and lint instructions, and a PR checklist; last changed 2026-04-15); [README.md](https://github.com/calcom/cal.diy/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/README.md) (links to CONTRIBUTING.md and describes the fork and local setup); [.github/CODEOWNERS](https://github.com/calcom/cal.diy/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/.github/CODEOWNERS) (effectively empty: a single newline, no assignments, gate-verified); [issue #30126](https://github.com/calcom/cal.diy/issues/30126) (records 300 open pull requests, 227 older than 30 days, 8 merges in 30 days, and a contributor unable to find release or tagging rules in CONTRIBUTING.md; gate-verified by opening the issue)

Practice: CONTRIBUTING.md asks contributors to check for duplicate issues and pull requests, wait for a core team member to approve feature requests and remove the needs-approval label before coding, avoid link-only context, write a short PR summary at the top, use GitHub keywords to link issues, describe what was tested, follow file naming conventions, keep PRs under 500 lines and 10 code files, and complete a PR checklist. It also states that Cal.diy is maintained independently by the community and that contributions do not go into Cal.com's production service. CODEOWNERS assigns no reviewers.

Why it seems to work: The guide sets clear, checkable expectations for PR size and context, which helps reviewers. The issue record shows the process is used: many pull requests are opened. The low barrier of a fork-and-PR route explains the many contributors.

Scale fit and cost: The guide lowers the barrier to contribution, which matches the many-contributor breadth. The cost is visible in the issue record: a large backlog of old pull requests and a low merge rate handled by one person. The empty CODEOWNERS adds review friction because no automatic reviewer routing exists.

Currency: Stale for release guidance. CONTRIBUTING.md last changed 2026-04-15, and issue #30126 (2026-09-09) records that a contributor could not find release or tagging rules in it. The repository continued to receive commits through 2026-11-13.

### Continuation

Records: The releases page, with v6.2.0 at the top (published 2026-03-01); the repository root listing at the pin, which contains no CHANGELOG, ROADMAP, or status file

Practice: The project carries state forward through GitHub releases and their generated changelogs. There is no roadmap, status file, or project-level changelog. The last release is v6.2.0, published on 2026-03-01.

Why it seems to work: Release notes record what changed in each version, which is enough for a self-hoster who wants to know what is in a build. The release page is the only continuation record the project maintains.

Scale fit and cost: A release changelog is low cost to maintain and sufficient for a self-hosted project without a commercial roadmap. The cost is that there is no public answer to questions about future releases or maintainer succession.

Currency: Stale. The last release was published on 2026-03-01, while the repository's last commit was on 2026-11-13. Release activity has not kept pace with code activity.

### Governance and roles, scan level

Records: [issue #30126](https://github.com/calcom/cal.diy/issues/30126), which states there is no MAINTAINERS.md and no GOVERNANCE.md, and that CODEOWNERS is effectively empty

Practice: The repository does not document who decides or how roles are assigned. The issue record documents the absence of those records, and the merge record it cites shows one person merging.

### Decisions, scan level

Records: None found at the pinned commit during this pass.

Practice: No decision records or decision log were found in the files opened.

### Orientation, scan level

Records: [README.md](https://github.com/calcom/cal.diy/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/README.md), which describes Cal.diy as the community edition of Cal.com with enterprise features removed and MIT licensing

Practice: The README orients a new reader to what the project is and how to run it locally.

### Release and change, scan level

Records: The releases page, with v6.2.0 published 2026-03-01

Practice: Releases are cut as tags with changelogs, but release activity stopped after v6.2.0 (see Continuation).

### Security reporting, scan level

Records: [SECURITY.md](https://github.com/calcom/cal.diy/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/SECURITY.md) (out-of-scope vulnerability classes, reporting instructions, and promises to reporters; last changed 2026-05-10)

Practice: Reports go to security@cal.com (gate-verified). The project asks reporters not to run automated scanners, not to take advantage of vulnerabilities, not to reveal problems until resolved, and to provide sufficient information to reproduce the issue. It promises a response within 3 business days (gate-verified), no legal action for good-faith reports, confidentiality, progress updates, credit, and publication after resolution.

- Followability: not run in this pass.
- Observed vs claimed: The files show a community-maintained MIT repository with many contributors and one person merging. The README claims the project is community-driven and that contributions are welcome. A Cal.com blog page claims former interns are now official maintainers, but the files contain no MAINTAINERS.md or GOVERNANCE.md to support that claim. The README claims a Docker Hub image exists, while issue #30126 records that Docker Hub had 0 tags.
- Gaps: The followability check was not run, and the pull-request merge record was not checked beyond the issue's own account. No MAINTAINERS.md, GOVERNANCE.md, CHANGELOG, ROADMAP, or status file was found. The decisions layer was not studied beyond a scan. The contributor count beyond the 52-in-100-commits figure from issue #30126 was not checked against the contributors API.
