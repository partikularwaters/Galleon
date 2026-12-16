# scientific-python/specs

Batch 1 sample (candidate 14, studied early: the repository was quiet
at sourcing), drafted by DeepSeek (chat, web search on) in one pass
on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/
- Kind: Documentation; specification documents, process pages, and a Hugo site build, not a software package or service
- Metadata: Python content built with Hugo; repository created 2021-01-07; 109 stars and 60 forks as of 2026-12-07
- Dimensions:
  - Contribution breadth: a few; evidence: the contributors list is short and concentrated (the top contributor holds 165 contributions, the next 59), and the process itself works through a steering committee and a named set of Core Projects
  - Decision authority: a small group; evidence: steering-committee/_index.md says the Steering Committee determines which proposed SPECs are accepted and approves changes to the SPEC process, while endorsement decisions sit with each Core Project
  - Release surface: none; evidence: the README describes SPEC documents and a website listing their statuses, with no software release or package
  - Exposure: low; evidence: the records are specification text and a static documentation site, not a deployed service
  - Agent role: none; evidence: no AGENTS.md exists in the repository (gate-verified) and no agent instructions appear in the process records
  - Work shape: accumulating records; evidence: the SPEC series is numbered and each SPEC moves through draft, publish, endorsement, and amendment states, staying in the repository as a permanent record

## Signals

OpenSSF Best Practices badge: not applicable in the sources checked; no badge record was found for this documentation repository.

ossrules.md listing: none (the per-project API address returns no record).

Foundation status: none verified in this pass.

No signal covers any layer, so every layer below stands as Illustration.

## Layers

### Decisions

Records: [purpose-and-process/_index.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/purpose-and-process/_index.md) (the decision points, proposal route, draft publication, endorsement, and amendment rules); [_index.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/_index.md) (points contributors to the process, the Steering Committee, and the Core Projects); [README.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/README.md) (SPECs are recommendations for project policies, coding conventions, and tooling); the SPEC documents themselves, whose headers carry their endorsement records

Practice: A SPEC idea is proposed on the discussion forum and accepted and numbered by the Steering Committee after two authors from two different projects are confirmed (gate-verified in the process text). Authors then open a draft pull request, merge it while marked as draft, refine it with follow-up pull requests, and publish it by removing its draft status. Core Projects decide separately whether to endorse, and endorsement is recorded by adding the project name to the SPEC header through a pull request. After endorsement, substantive changes require approval from all endorsing Core Projects (gate-verified wording). A SPEC is recommended for wide adoption once two or more Core Projects endorse it. Individual projects still choose whether to adopt.

Why it seems to work: The process separates steering, authorship, endorsement, and adoption. Acceptance is gated on cross-project authorship, endorsement is gated on each Core Project's own decision process, and post-endorsement changes require the consent of the projects that endorsed the text.

Scale fit and cost: This fits a loose ecosystem of projects that keep their own governance. It costs forum moderation, committee attention, repeated pull request review, and ongoing maintenance of endorser consent.

Currency: Current. The register itself is alive: SPEC 9 changed on 2026-11-30 and the pinned head commit is dated 2026-12-03. The process document that governs the register is a standing rule, last revised 2025-12-17.

### Governance and roles

Records: [steering-committee/_index.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/steering-committee/_index.md) (the Steering Committee, the Chair, planning meetings, and the committee's control over accepted SPECs and process changes); [purpose-and-process/_index.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/purpose-and-process/_index.md) (defines Core Projects as reviewers, discussants, implementers, and endorsers, and says the Steering Committee manages the process); the committee roster files, including an emeritus roster

Practice: The Steering Committee monitors the discussion forum, determines which proposed SPECs are accepted, approves changes to the process documents, and is led by a Chair selected by the committee. The Chair organizes and facilitates planning meetings and serves at the committee's discretion. Core Projects decide whether to endorse a SPEC through their own project-specific discussion and decision routes, then record endorsement by pull request. Endorsement authority therefore sits with Core Projects, while process authority sits with the Steering Committee. The committee also keeps an emeritus roster.

Why it seems to work: Process stewardship and endorsement legitimacy are separated. A small committee can run the mechanism without claiming to speak for every project, while endorsements carry weight because each Core Project uses its own decision process.

Scale fit and cost: The structure is light enough for a small committee but depends on regular meetings, forum moderation, and coordination with a changing set of Core Projects. Emeritus records suggest attention to continuity, but membership names and counts were not read.

Currency: Cannot be assessed from the committee page's dates alone. The committee page last changed 2025-12-04 and the roster files on 2025-12-12, while endorsement activity, recorded in the SPEC headers rather than on the committee page, continued through 2026-11-29.

### Orientation, scan level

Records: [README.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/README.md) (a short entry point to the SPEC mechanism and the website); [_index.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/_index.md) (what SPECs are, routes to Purpose and Process, the Steering Committee, Core Projects, and the discussion forum)

Practice: Orientation is thin at the repository root and redirects readers into the process documents. It tells readers where decisions happen and what to read first, but it does not carry the detailed rules itself.

### Contribution, scan level

Records: [_index.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/_index.md) and [purpose-and-process/_index.md](https://github.com/scientific-python/specs/blob/bf3a94948ba6ec2d99dce8a7e97e4763f93df5e5/purpose-and-process/_index.md) carry the contribution route.

Practice: Contributors are told to read Purpose and Process, vet an idea with at least one project or Core Project member, propose it on the discussion forum with co-authors listed, use the quickstart script to create the SPEC file, submit a draft pull request, and refine it through follow-up pull requests. The process also states that participants must follow the code of conduct.

### Security reporting, scan level

Records: No SECURITY.md exists in the repository (gate-verified), and no vulnerability reporting route was found in the opened pages.

Practice: No in-repo security reporting route was observed; for a documentation repository the exposure is minimal.

- Followability: not run in this pass.
- Observed vs claimed: The opened files show a documentation repository built around numbered SPEC pages, a process page, committee records, and a static site configuration. The README states that the SPEC mechanism recommends project policies, coding conventions, and standard tooling and points to the project website for a list and statuses; that website was not used as evidence. The sourcing expectations (kind Documentation, breadth a few, authority a small group, release surface none) were all borne out.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The release and change, continuation, and agent-instruction layers were not studied beyond the scans and absence checks above. The steering committee roster files could not be opened through blob pages, so member names and the committee count were not read.
