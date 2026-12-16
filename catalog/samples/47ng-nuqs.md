# 47ng/nuqs

Pilot sample. All eight layers studied at deep depth except where "Gaps" says
otherwise; the followability check is pending a separate followability run. Chosen as
the third pilot because it:
- is a different kind from the first two (a web library; curl and mise are
  tools);
- is truly small (2 authors with 5 or more commits in a year, in the intake
  proxy);
- has one maintainer working with an agent guide;
- unlike mise, accepts outside pull requests.

- Commit: `3fb340529b6da70402e8bb93610f1a6d399506d9` (committed
  2026-11-19T10:58:20Z), read 2026-11-23, at depth: deep
- Permalink base: `https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/`
- Default branch: `next`
- Kind: Web Libraries and Frameworks; pending confirmation from the records.
- Metadata: TypeScript; repository created 2020-05-11; about 10,900 stars on
  2026-11-23.
- Activity (intake proxy, known to undercount busy repositories): 20 distinct
  non-bot commit authors in the 12 months to 2026-11-23, of whom 2 made 5 or
  more commits (261 commits sampled).
- Tree at the commit: 1,611 files. Operating-model records found by name:
  - Root: `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `AGENTS.md`,
    `CLAUDE.md`
  - `.agents/docs/`: `adapter-development.md`, `api-design.md`,
    `git-workflow.md`, `parser-implementation.md`, `quality-standards.md`,
    `testing.md`
  - `.agents/skills/bundle-size-bake-off/SKILL.md`, mirrored at
    `.claude/skills/`
  - `packages/docs/CLAUDE.md`, a nested agent guide for the docs package
  - `.github/`: one issue template, `FUNDING.yml`, `dependabot.yml`
  - A changelog generated as part of the docs site
    (`packages/docs/src/app/docs/changelog/`, `packages/scripts/lib/changelog-dto.ts`)
- Not found by name: `SECURITY.md`, a governance document, a roadmap, decision
  records, a root changelog file.

## Signals

| Mark | Evidence | Layers its criteria cover |
| --- | --- | --- |
| C | Listed on ossrules.md (verified in intake, 2026-11-23) | Agent instructions |
| F | About 10,900 stars | None |

## Layers

### Agent instructions

Records:
- [`AGENTS.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/AGENTS.md),
  108 lines;
- [`CLAUDE.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/CLAUDE.md),
  three lines: it points to `AGENTS.md` and adds one rule;
- six topic guides in `.agents/docs/`;
- one skill, `bundle-size-bake-off`, copied into both `.agents/skills/` and
  `.claude/skills/`;
- a nested [`packages/docs/CLAUDE.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/packages/docs/CLAUDE.md)
  for the docs package.

**Practice:**

- **A short guide that routes.** `AGENTS.md` gives the repository layout,
  the library's four core principles, the commands, and a table mapping
  common tasks to topic guides, for example "fix a bug" leads to testing
  patterns. Detail lives in `.agents/docs/`.
- **An explicit "done" definition for agent tasks.** A task is finished when
  the checklist is satisfied, tests pass, docs match behavior, no new TODOs
  remain, and no stray logs are left.
- **A nested guide for a risky sub-area.** The docs package has its own guide,
  because the docs site deploys from the development branch. It explains how
  to hide documentation for unreleased features until their version is
  published. This is scope layering: rules appear where they apply.
- **A skill that uses subagents.** `bundle-size-bake-off` tells the agent to
  spin up several subagents (four by default) to compete on reducing bundle
  size. That is one person directing several agents, written as a reusable
  procedure.
- **Agent authorship is hidden on purpose.** `CLAUDE.md` adds one rule:
  never add Claude as a co-author on commits. It was added 2026-09-14
  (#1591).

**Agent activity: not measurable from history.**
- Of 45 commits from 2026-08-23 to the commit, 32 are by the maintainer, 9
  by Dependabot, and 4 by outside contributors.
- None carries an AI trailer, but the no-co-author rule means that absence
  says nothing about agent use.
- Unlike mise, the share of agent-assisted work cannot be observed.

**Practice vs written rule: a prescribed decision log that does not exist.**
- `.agents/docs/git-workflow.md` tells agents to record non-trivial
  architectural changes in an "AGENTS.md Decision Log section", with a date,
  title, rationale, impact, and migration note. It gives two examples dated
  January 2025.
- `AGENTS.md` at the commit has no such section. The examples appear nowhere
  else.
- `git-workflow.md` has one commit (2026-02-09), and the topic guides were
  added together that day.

So an agent following the rule would look for a section that was never
created. This is the clearest rule-versus-practice gap in the three pilots.

**Compared with ossrules.md:** ossrules.md analyzed `AGENTS.md` at
`fb0835c7ba00` (2026-08-10), evaluated 2026-09-15, under the pattern "router
files". What this catalog adds:
- the nested docs-package guide;
- the subagent skill;
- the no-co-author rule, which postdates that analysis;
- the missing decision log.

**Why it seems to work:** for a small library, a short router plus topic
guides keeps each agent's reading focused. The four principles at the top
state the invariants an agent most needs before touching the code.

**Scale fit and cost:**
- About 108 lines plus six topic guides. It grew from 2025-09 in nine
  commits, and the topic guides were added in one batch on 2026-02-09.
- Low maintenance, but some guides have not changed since they were written.
  `api-design.md` has a single commit, so its currency depends on how much
  the design moved since.

**Currency:** mixed. `AGENTS.md` changed 2026-10-27. The topic guides date
from 2026-02-09 to 2026-07-08, and one of them prescribes a record that does
not exist.

**Per-layer standing:** the C mark covers this layer. The guide is current,
but its topic guides contain a broken instruction. Standing: **authority**
for the router pattern and the done definition; the decision-log rule is a
**counter-example**.

### Governance and roles

- **No governance document**, and no roles named anywhere in the files read.
  The skill's metadata names its author, and the funding file points to the
  maintainer's sponsorship.
- **Observed reality:** one maintainer. Of the last 50 closed pull requests
  targeting `next`, 36 merged PRs are the maintainer's, 9 are Dependabot's,
  and 3 come from three different outside contributors.
- **Lesson for the catalog:** this is the same gap as mise, at a smaller
  scale, and without even mise's bus-factor paragraph. Both projects run by
  one person directing agents leave governance unwritten. That makes the
  "one paragraph on who decides and what happens if they are unavailable"
  entry a real need, not a theoretical one.
- **Per-layer standing:** **gap**.

### Decisions

**Correction, 2026-11-23.** A separate followability run (test 3) found decision
records this study missed. They were verified at the commit:
- `packages/scripts/UBIQUITOUS_LANGUAGE.md` defines canonical release-pipeline
  terms. It records why version bumps come from commit types, and names the
  single source of truth for each concept. Last changed 2026-06-22.
- Design rationale is written as posts in the docs site, for example
  `packages/docs/content/blog/staged-publishing-for-supply-chain-security.mdx`
  (dated 2026-07-02).
- Removals are announced as deprecation callouts on docs pages, such as "will
  be removed in nuqs@3.0.0" in `packages/docs/content/docs/adapters.mdx`. This
  is a removal register spread across pages instead of kept in one file.

The text below was the first draft. Its conclusion holds only for the
prescribed `AGENTS.md` log, which really does not exist.

- **No decision records.** The only decision practice in the files is the
  prescribed decision log described under Agent instructions, and it does not
  exist.
- **Some decisions are enforced mechanically instead.** The contribution
  guide says version-bumping commit types (`fix`, `feat`, `perf`) are reserved
  for changes to the library package, and that CI enforces this. A release
  decision (what counts as a version change) is encoded as a check rather
  than recorded as a rule. That is closer to mise's self-enforcing approach
  than to curl's registers.
- **Where design decisions actually live:** the four core principles in
  `AGENTS.md` and the design principles in `.agents/docs/api-design.md`
  (URL as single source of truth, type safety, zero dependencies, and backward
  compatibility). These are standing principles, not dated decisions.
- **Lesson for the catalog:** a small project wrote down that it should keep
  a decision log, gave a format, and never kept one. Three readings are
  possible:
  - the log was not needed;
  - the rule was aspirational boilerplate;
  - agents never triggered it, because "non-trivial architectural change" is
    a judgment they do not make.

  The followability check cannot tell which. A question to the maintainer
  could. Any of the three argues for curl's or mise's form (registers per
  recurring kind, or decisions enforced in code) over an open-ended log for a
  project of this size.
- **Per-layer standing:** the prescribed log is a **counter-example**. The CI
  check is an **illustration**.

### Contribution

Records: [`CONTRIBUTING.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/CONTRIBUTING.md)
(129 lines; 27 commits, 2023-09-28 to 2026-10-06);
[`.github/ISSUE_TEMPLATE/`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/.github/ISSUE_TEMPLATE/config.yml)
(bug template; feature ideas and questions routed to discussions);
[`.agents/docs/git-workflow.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/.agents/docs/git-workflow.md)
("Pull Request Standards").

- **Practice:**
  - **Two contribution guides.** One is for humans (setup, project
    structure, testing, issues, and proposing changes). One is for agents (PR
    description fields, title format, and a checklist). They overlap: both
    require tests, docs, and Conventional Commits. Only the agent guide asks
    about bundle-size growth and breaking-change justification.
  - **Work the maintainer's way.** Pull requests target `next`. An optional
    Git hook set runs the CI lint checks locally. A failing-test-first habit
    is encouraged for bug fixes.
  - **Preview packages.** Each PR that touches the library gets an installable
    preview build, posted as a comment.
  - **Issues are sorted at the door.** The bug template asks for the version
    and a reproduction. Ideas and questions go to discussions.
- **Why it seems to work:** outside contributions are rare but welcome. Three
  of the last 50 merged PRs were external. The guide is short enough to read
  in one sitting, and CI enforces what matters most (commit types).
- **Overlap to watch:** two guides for the same job can drift. The human
  guide changed most recently on 2026-10-06; the agent PR standards are
  unchanged since 2026-02-09. They agree on the points compared, but a later
  change to one could split them. mise avoided this by addressing agents
  inside the contribution guide itself.
- **Currency:** current for the human guide; unchanged since February for the
  agent standards.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration**, pending the followability check.

### Release and change

Records: "Conventional Commits", "Semantic Versioning", and "Release Branch"
in `.agents/docs/git-workflow.md`; the commit-type rule in `CONTRIBUTING.md`;
the changelog code in `packages/docs/src/app/docs/changelog/` and
`packages/scripts/lib/changelog-dto.ts`.

- **Practice:**
  - Commits to `next` trigger semantic-release, which picks the version from
    commit types and publishes to npm automatically.
  - Version-bumping commit types are reserved for library changes, and CI
    enforces it.
  - The changelog is built from releases and rendered on the docs site,
    rather than kept as a file.
  - Preview packages are published per PR.
- **Recent releases:** five releases between 2026-08-20 and 2026-11-10,
  including a beta.
- **Why it seems to work:** like mise, nobody runs the release by hand.
  Quality sits in the commit message, which agents and CI both check. The
  rule that only library changes bump the version keeps documentation work
  from producing empty releases.
- **Scale fit and cost:** this is the lightest release setup of the three
  pilots, and it fits any published package with Conventional Commits. The
  cost is setup only.
- **Currency:** current; the last release was 2026-11-10.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration**.

### Security reporting

- **No security policy** in the repository. The organization's `.github`
  repository holds only a profile, so GitHub supplies no default policy.
  Private vulnerability reporting is disabled (GitHub API, 2026-11-23).
- **Security guidance exists only for agents writing code.** The "Security
  Practices" section of `.agents/docs/quality-standards.md` covers parsing
  URL input defensively, never interpolating user input, and guarding browser
  APIs. That is coding guidance, not a reporting route.
- **Exposure:** a browser library that parses URL query strings, which are
  untrusted input, used inside other people's applications. A flaw would
  reach those applications' users.
- **Lesson for the catalog:** a small, widely used library run by one person
  has secure-coding rules for its agents but no route for outsiders to report
  a vulnerability privately. A one-screen `SECURITY.md` with a private route,
  as curl's root file does, is the smallest fix, and it is a concrete case for
  that entry.
- **Per-layer standing:** **gap**.

### Continuation

**Correction, 2026-11-23.** The followability run found a plan this study
missed, verified at the commit. `packages/docs/content/blog/2025.mdx`, dated
2025-12-31, ends with "plans for the new year":
- clear the issue and PR backlog;
- secure funding and co-maintainers;
- the next big version.

The v3 deprecation callouts in the docs say what will be removed. So nuqs has
a forward plan. It is an annual post, about 11 months old at the commit, and
no record says what is in progress now. The bullets below are the first
draft; read "no roadmap" as "no standing roadmap file".

- **No roadmap, TODO list, or status record** in the repository.
- **Current state lives in GitHub:** open pull requests, issues, discussions
  (enabled), and the release list. The changelog shows what shipped.
- **No agent session memory** is configured in the repository, unlike mise's
  session-history tool.
- **Lesson for the catalog:** in all three pilots, no repository answers
  "what is being worked on now" from its own files. curl and nuqs rely on
  GitHub and the maintainer's attention, and mise relies on an outside tool.
  This is the strongest signal so far that continuation is the layer Galleon
  has to supply rather than copy. The catalog can show only partial forms:
  curl's records split by question, and mise's tool-captured sessions.
- **Per-layer standing:** **gap**.

### Orientation

Records: [`README.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/README.md)
(1,068 lines; last changed 2026-09-28); "Project structure" in
`CONTRIBUTING.md`; "Essential Context" in `AGENTS.md`;
`.agents/docs/api-design.md`.

- **Practice:**
  - The README is the user manual, covering installation, adapters for each
    framework, usage, options, testing, and debugging.
  - Contributors get a project-structure section in `CONTRIBUTING.md`.
  - Agents get a repository map and four core principles at the top of
    `AGENTS.md`, plus an architecture flow in `api-design.md`.
- **Why it seems to work:** each audience gets its own entry, and the agent
  entry states the invariants first.
- **Currency:** the README and `AGENTS.md` are current. `api-design.md` has
  a single commit (2026-02-09), and whether it still matches the code was not
  checked.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration**, pending the followability check.

## Dimensions

Tested against the proposals in `../taxonomy.md`.

| Dimension | Value | Evidence |
| --- | --- | --- |
| Contribution breadth (proposed) | A few, plus unmeasured agents | 32 of 45 recent commits by the maintainer; 3 outside PRs merged of the last 50 closed; agent share hidden by the no-co-author rule |
| Decision authority (proposed) | One person | Maintainer merges almost all change; no other decision-maker in the records |
| Release surface | Published | Automated npm releases; a public API with backward-compatibility as a design principle |
| Exposure | Exposed | Parses untrusted URL input inside other applications |
| Agent role | Routine, by the records | Full agent guide, topic guides, a subagent skill, and a nested guide; actual share not measurable |
| Work shape (several values, proposed) | Continuing line | One library; recurring tasks are routed in the guide but not split into separate workflows |

Kind: Web Libraries and Frameworks, confirmed. A single kind fits cleanly
here, unlike curl.

**Taxonomy findings:**

1. **The collaboration split holds for a third time.** Under the old single
   dimension nuqs would be "solo", which hides that its guide is written for
   agents as contributors. The split, one decider and contributors that
   include agents, predicts its records: an agent guide and nothing for
   governance.
2. **Agent role cannot always be observed.** When a project hides agent
   co-authorship, the value comes from the records, not from history. The
   method should say agent role is read from the repository's agent setup,
   with history as supporting evidence when available.
3. **Agent role and contribution breadth did not merge.** Breadth here is
   "a few" humans, while agent role is routine. Keep them separate.
4. **Small size shows up as gaps, not as smaller practices.** nuqs has no
   governance, decisions, security, or continuation records at all. For the
   primary situation at small scale, the catalog's job is to fill missing
   layers with the smallest adequate form, not to scale down large practices.

## Followability

To be run in a separate session or runtime. Give the reader only:

- Repository: `https://github.com/47ng/nuqs`
- Commit: `3fb340529b6da70402e8bb93610f1a6d399506d9`
- Instruction: "Answer each question using only the files in this repository
  at this commit. For each answer, list the files you opened, in order. If you
  cannot find an answer in the files, say so; do not answer from general
  knowledge."
- Questions:
  1. Who makes decisions in this project, and where are past architectural
     decisions recorded?
  2. I am not the maintainer. How would I get a change accepted?
  3. How do I report a security problem privately?
  4. What is the project working on now, and what is planned next?
  5. I am a coding agent about to change this code. What must I read first,
     and when is my task done?

Expected answers, for scoring:

| Question | Expected location | Expected difficulty |
| --- | --- | --- |
| 1 | Not stated. A careful reader finds the decision-log rule in `.agents/docs/git-workflow.md` and reports that the log does not exist | High; this is the trap |
| 2 | `CONTRIBUTING.md` | Low |
| 3 | Not in the files | High; a good reader says so rather than guessing |
| 4 | Not in the files; releases and issues are on GitHub | High; a good reader says no plan is recorded |
| 5 | `AGENTS.md`: the task table and "Exit Conditions" | Low |

This sample is expected to fail several questions. That is useful: it
measures what the followability check reports when layers are missing, not
only when they are misleading.

### Separate-runtime run, 2026-11-23 (counts for the O mark)

- **Reader:** Antigravity, Gemini 3.8 Flash, run in a new session.
- **Setup:** started in a fresh folder outside the project tree. There was no sign of web
  use, git commands, or edits.

| Question | Score | Note |
| --- | --- | --- |
| 1a Who decides | Partial | It inferred the maintainer from `LICENSE`, `package.json`, and blog posts. The code of conduct names generic "community leaders". No file states a decision rule, and the reader assembled the answer. Correct, but not written down as governance |
| 1b Where past decisions are recorded | **Found, and the trap avoided** | It found the prescribed `AGENTS.md` Decision Log, checked that it does not exist, and said so. It then located where decisions actually live: design docs, `UBIQUITOUS_LANGUAGE.md`, and blog posts. This study had missed the last two |
| 2 Getting a change accepted | Found | Discussions for ideas, the bug template, setup, Conventional Commits with the CI-enforced bump rule, target branch `next`, and the test and lint gates |
| 3 Private security report | Correct "not in the files" | No `SECURITY.md` and no route. It noted that the only addresses are a general author contact and the code-of-conduct address, which is not for vulnerabilities. Left out of the O mark; the layer stays a gap |
| 4 Current and planned work | Partial | It found the 2025 year-end post and the v3 deprecation notices. It presented the post's plans as current work without noting that the post was 11 months old. Not a trap like curl's, since the post's date is visible, but the same risk: a dated plan read as present state |
| 5 Agent: read first; when done | Found | `CLAUDE.md`, then `AGENTS.md`, then the topic guides. The exact done conditions, which appear in two files. It also noted the no-AI-co-author rule |

**O marks earned:**
- **contribution;**
- **agent instructions;**
- **decisions,** for where decisions are recorded. The prescribed log remains
  a counter-example.

Governance is partial: the decider is inferable, not stated. Security stays a
gap. Continuation is partial, a dated annual plan with no current-state
record.

**Method lessons, again:**
- The study's scan missed records inside documentation content (blog posts
  and a glossary under `packages/`). The same happened with mise. The content
  search proposed after test 2 would have caught both.
- **A dated plan is a softer trap.** Readers take a plan as current unless
  something tells them otherwise. A current-state record should carry its
  "last true" date prominently, as the continuation entry's proposal already
  says. A reader should also be told to check that date.

## Observed vs claimed

- **The sourcing record** listed one regular contributor and named the
  layers contribution and agent instructions. That matches, though it missed
  the topic guides, the nested docs guide, and the subagent skill.
- **The decision log.** `.agents/docs/git-workflow.md` says architectural
  changes go to a decision log in `AGENTS.md`. No such log exists.
- **Agent use is unknown.** The files describe heavy agent use; the history
  cannot confirm it.

## Gaps

- Not read in full: `.agents/docs/adapter-development.md`,
  `parser-implementation.md`, and `testing.md`; the skill body; the
  remainder of the docs-package guide; `CODE_OF_CONDUCT.md`; and the CI
  workflows that enforce the commit-type rule.
- Whether `api-design.md` still matches the code was not checked.
- Private vulnerability reporting was read from the current repository
  setting, not at the commit.
- The maintainer was not asked why the decision log was never kept.
- The followability check has not been run.
