# open-telemetry/opentelemetry-specification

Batch 1 sample (candidate 13), drafted by DeepSeek (chat, web search
on) in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 7394f2119f3bf3708b202fda0b454b94c70c0136, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/
- Kind: Documentation; the repository contains Markdown specification sources and governance and process records, not a runnable application
- Metadata: Markdown sources with a Makefile; repository created 2019-05-01; about 4,413 stars and 1,019 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API listing runs past four pages of 100 logins each, so more than 300 distinct logins; the endpoint shows no total
  - Decision authority: several organizations; evidence: the README names its specification approvers with their employers (Grafana Labs, Dynatrace, Microsoft, Google, Oracle, and Splunk among them; gate-verified from the file), and CONTRIBUTING.md requires approvals from code owners at at least two companies
  - Release surface: published; evidence: CHANGELOG.md lists version 1.63.0 (gate-verified present), and RELEASING.md describes drafting releases and creating release tags
  - Exposure: low; evidence: the repository holds cross-language requirements and Markdown specification documents, with no network service or runtime deployment
  - Agent role: bounded; evidence: AGENTS.md is a routing guide for agents with review checks (last changed 2026-06-26), and CLAUDE.md contains only a pointer to it (gate-verified verbatim)
  - Work shape: ordered pipeline; evidence: oteps/README.md defines the proposal, approval, integration, and implementation stages

## Signals

B: OpenSSF Best Practices badge at passing. Project 11058 on bestpractices.dev is this repository ("Specifications for OpenTelemetry"), and its badge status reads passing (gate-verified on the project page, 2026-12-07). The badge's criteria cover the layers the BadgeApp checks, including contribution, release, and security practice.

Foundation: OpenTelemetry is a graduated CNCF project; the CNCF announced the graduation on 2026-05-21 (gate-verified on the announcement page). The signal covers governance context.

ossrules.md: no listing verified in this pass.

The remaining layers stand as Illustration.

## Layers

### Decisions

Records: [CONTRIBUTING.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/CONTRIBUTING.md) (trivial, smaller, and significant change routes, issue acceptance, and pull request approval rules; last changed 2026-08-12); [oteps/README.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/oteps/README.md) (what requires an OTEP, and the proposal states: proposed, approved, rejected or withdrawn, integrated); [oteps/0000-template.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/oteps/0000-template.md) (the proposal structure, which has no Status field); [oteps/5233-span-type.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/oteps/5233-span-type.md) (a recent proposal record without a status line; last changed 2026-11-18); [oteps/0232-maturity-of-otel.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/oteps/0232-maturity-of-otel.md) (a maturity-level decision later carried into specification/maturity-levels.md)

Practice: Cross-cutting behavior changes go through the OTEP route. An OTEP is approved when four reviewers approve its pull request, and integrated when four reviewers approve the specification pull request (gate-verified verbatim in oteps/README.md). Smaller changes need issue acceptance before a pull request, and a ready pull request needs two or more approvals from code owners, with approvals from at least two companies (gate-verified verbatim in CONTRIBUTING.md), plus a two-working-day wait since the last modification. The OTEP documents themselves do not carry a status field, so state is held in the process text and in the pull request record.

Why it seems to work: The process separates editorial or narrow changes from cross-cutting decisions and requires multi-company approval at both the proposal and integration points. That fits a specification whose implementers come from competing vendors.

Scale fit and cost: The model pays off where one decision binds many language implementations. The cost is review latency and ceremony, and the missing per-file status field makes it harder to read a proposal record's state from the file alone.

Currency: Current. The oteps directory shows file changes through 2026-12-03 and the head is dated 2026-12-04, so the decision records are contemporaneous with recent activity; CONTRIBUTING.md last changed 2026-08-12.

### Governance and roles

Records: [README.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/README.md) (states that the specification maintainers are a superset of the Technical Committee, lists the specification approvers with their employers, and includes an Emeritus section; last changed 2026-09-23); [CONTRIBUTING.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/CONTRIBUTING.md) (any specification maintainer can merge a ready pull request; approvals must come from code owners representing at least two companies)

Practice: Authority is layered. The Technical Committee supplies the maintainer base, specification approvers hold the approver role, code owners review changes, and any maintainer can merge once the approval and waiting conditions are met. The README also points to the wider community repository for the maintainer, approver, and triager role definitions.

Why it seems to work: The rules distribute merge authority across maintainers and require multi-company approval, which supports vendor neutrality. The README's named approver list makes the current approvers visible, and the Technical Committee escalation route gives a fallback when maintainers disagree.

Scale fit and cost: This fits a multi-vendor standard with many implementation stakeholders. The cost is coordination overhead: finding approvers from different companies and waiting for their reviews.

Currency: Current. README.md last changed 2026-09-23, and its approver list remains in use at the pin.

### Continuation

Records: [CHANGELOG.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/CHANGELOG.md) (an Unreleased section and dated releases, version 1.63.0 among them; last changed 2026-11-29); [specification/document-status.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/specification/document-status.md) (Draft, Experimental, Stable, and Deprecated markers); [specification/maturity-levels.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/specification/maturity-levels.md) (the conditions for feature maturity); [RELEASING.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/RELEASING.md) (the release process); [README.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/README.md) (points to milestones and a project timeline)

Practice: The project carries state forward through a changelog and semantic versions, through document status and maturity markers inside the specification, and through dated releases. The README milestone pointer gives a forward view, but no roadmap file was found in the repository.

Why it seems to work: Dated releases and maturity markers give implementers a stable reference point, while the changelog records what changed and when.

Scale fit and cost: This pays off for a published specification with many downstream implementations, where each version must be traceable. The cost is maintaining status markers and changelog entries across a large document set.

Currency: Current. The latest changelog release is dated 2026-11-23, the head is dated 2026-12-04, and the Unreleased section is in active use.

### Orientation, scan level

Records: [README.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/README.md)

Practice: The README introduces the specification, points to the Markdown sources, explains the contribution routes in outline, and points to the website and other OpenTelemetry repositories. It acts as the front door for contributors and implementers by routing each audience to the relevant record: the specification sources, the contribution guide, and the wider project.

### Contribution, scan level

Records: [CONTRIBUTING.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/CONTRIBUTING.md)

Practice: The guide defines the CLA requirement, the trivial and smaller change routes, the OTEP route for significant changes, issue acceptance, and the two-company approval rule. Contribution is a staged process: classify the change, get issue acceptance where required, open a pull request, and obtain the stated approvals.

### Release and change, scan level

Records: [CHANGELOG.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/CHANGELOG.md); [RELEASING.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/RELEASING.md)

Practice: Change records are kept in the changelog and release notes, and releases are published as tagged versions. RELEASING.md records the release steps, including version updates, tagging, and release notes.

### Agent instructions, scan level

Records: [AGENTS.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/AGENTS.md); [CLAUDE.md](https://github.com/open-telemetry/opentelemetry-specification/blob/7394f2119f3bf3708b202fda0b454b94c70c0136/CLAUDE.md)

Practice: AGENTS.md describes itself as a short routing guide for agents and gives review checks covering focus, vendor neutrality, OTEP links, prototype links, BCP 14 term handling, and status markers. CLAUDE.md contains only a pointer to AGENTS.md (gate-verified: its whole content is a heading and the include line). Agent guidance is deliberately bounded: it routes agents to canonical contribution and specification-principles documents and gives review checks rather than a separate autonomous workflow.

- Followability: not run in this pass.
- Observed vs claimed: Observed, the files show a multi-company approver list, a two-company approval rule, and a dated release history. Claimed, the project website and the README claim vendor neutrality and a cross-language specification, and those claims are consistent with the files. No blog or external claim was used as evidence in a layer section.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The security reporting layer was not studied in this pass. The exact total number of contributors is not stated because the API listing shows no total. No roadmap file was found in the repository.
