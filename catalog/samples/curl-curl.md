# curl/curl

Pilot sample. All eight layers are studied at deep depth except where "Gaps"
says otherwise. The followability check is pending a separate followability run.

- Commit: `71eead33701f0b9dc7679dd5fa7802959b26fe3a` (committed
  2026-11-23T01:19:50Z), read 2026-11-23, at depth: deep
- Permalink base: `https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/`
- Kind: Software Tools; pending confirmation from the records.
- Metadata: C; GitHub repository created 2010-03-18 (the project itself is
  older; see Orientation); about 43,700 stars on 2026-11-23.
- Activity (intake proxy): 100 distinct non-bot commit authors in the 12 months
  to 2026-11-23, of whom 15 made 5 or more commits (963 commits sampled).
- Tree at the commit: 4,580 files. Operating-model records found by name:
  - Root: `README.md`, `SECURITY.md`, `CHANGES.md`, `RELEASE-NOTES`,
    `GIT-INFO.md`
  - `.github/`: `CONTRIBUTING.md`, `CODEOWNERS`, `pull_request_template.md`
  - `docs/`: `GOVERNANCE.md`, `CONTRIBUTE.md`, `CODE_REVIEW.md`,
    `CODE_OF_CONDUCT.md`, `RELEASE-PROCEDURE.md`, `EARLY-RELEASE.md`,
    `VERSIONS.md`, `DEPRECATE.md`, `EXPERIMENTAL.md`,
    `VULN-DISCLOSURE-POLICY.md`, `SECURITY-ADVISORY.md`, `BUG-BOUNTY.md`,
    `KNOWN_RISKS.md`, `ROADMAP.md`, `TODO.md`, `KNOWN_BUGS.md`, `HELP-US.md`,
    `INFRASTRUCTURE.md`, `HISTORY.md`, `README.md`
  - No agent instruction file (AGENTS.md, CLAUDE.md, or rule files) in the tree.

## Signals

| Mark | Evidence | Layers its criteria cover |
| --- | --- | --- |
| B | OpenSSF Best Practices gold, project 63, repository URL matches (bestpractices.dev, 2026-11-23) | Gold includes silver: contribution, release, security, governance and roles, decisions (within governance), continuation (roadmap), and orientation (architecture). See `method.md` |
| F | About 43,700 stars | Supporting only |

## Layers

### Governance and roles

Records: [`docs/GOVERNANCE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/GOVERNANCE.md);
[`.github/CODEOWNERS`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/.github/CODEOWNERS).

- **Practice:**
  - One document states how the project is run. It names the model plainly:
    a single founder-leader. It says why that model is used (convenience and
    track record, not belief that it is best), and when it would stop working.
  - It defines a ladder of roles in a fixed order: user, contributor, commit
    author, maintainer, former maintainer, security team, core team, server
    admins, and leader. Each role gets a one-paragraph definition.
  - Maintainers have requirements (merge only reviewed, style-conforming code;
    open a PR for anything non-trivial) and recommendations (two-factor
    authentication, signed commits).
  - It says how someone becomes a maintainer: a few quality patches, then ask.
    It also says how someone stops: inactivity leads to removed push rights,
    framed explicitly as no punishment.
  - It names who holds infrastructure, and which backups cover the leader.
  - A succession section, added 2026-01-15, says what happens when the leader
    steps away: the core team votes on a replacement person or a council.
- **Why it seems to work:** it describes the project as it actually runs
  instead of an aspirational structure. The leader-based model is stated with
  its own limit attached, so a reader knows both the rule and when it would be
  revisited. Roles are defined by what a person can do (push, receive security
  reports), which a reader can check against reality.
- **Scale fit and cost:** a single file of about 200 lines. It fits any
  project with one clear leader and a growing set of helpers. The cost is low:
  22 commits in eight years, mostly small edits.
- **Currency:** current. 22 commits from 2018-06-14 to 2026-03-07. The
  succession section and core-team section were added when those questions
  became real (2026 and 2024), not in advance.
- **Gaps in the record:** the maintainer list is not in the repository. It
  points to the GitHub organization's people page, so the record of who holds
  push rights lives outside the files. `CODEOWNERS` exists but holds no active
  rules at the commit (only comments); ownership is not routed through it.
- **Per-layer standing:** the gold badge includes the silver criteria
  `governance` and `roles_responsibilities`, so the signal covers this layer,
  and the currency check passes. Standing: **authority**.

### Decisions

Records: the "Decisions" section of `docs/GOVERNANCE.md`;
[`docs/DEPRECATE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/DEPRECATE.md);
[`docs/EXPERIMENTAL.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/EXPERIMENTAL.md).

- **Practice:**
  - There is no general decision log, RFC process, or ADR collection. The
    general rule is short: discuss in the open, aim for consensus, and when
    there is none, a maintainer who knows the area makes the call.
  - Instead, two recurring kinds of decision have their own standing records:
    - `DEPRECATE.md` lists features scheduled for removal. Each entry gives
      the reason, the expected impact, a removal date or release, and how to
      object (email the library mailing list). Removed items move to a "past
      removals" list with the release that removed them, which now has about
      30 entries.
    - `EXPERIMENTAL.md` says what "experimental" means (opt-in, unstable API,
      bugs not treated as vulnerabilities). Each experimental feature lists
      its graduation requirements in advance.
- **Why it seems to work:** curl's consequential decisions cluster into a few
  repeating types (remove something, promote something). Giving each type a
  register makes the decision, its reason, and its date visible before it
  takes effect, and gives affected users a named way to object. Graduation
  criteria written in advance turn a later judgment call into a checkable
  condition.
- **Scale fit and cost:** this is the "accumulating records" work shape
  applied to decisions. It suits a project whose decisions repeat in kind; it
  needs no proposal machinery. The cost is keeping each register current:
  `DEPRECATE.md` has 97 commits from 2018-07-02 to 2026-11-15, and
  `EXPERIMENTAL.md` has 34 commits from 2019-08-07 to 2026-07-29.
- **Currency:** current. `DEPRECATE.md` changed eight days before the commit
  date, and its entries carry 2027 dates. Whether the "past removals" list
  matches the release notes is checked under Release and change.
- **Transfer to small projects:** strong candidate for an entry. A small
  project rarely needs a general decision process, but it often makes the same
  kind of decision repeatedly, such as dropping support for something. A
  per-type register is smaller than an ADR habit and closer to how such
  projects work.
- **Per-layer standing:** split.
  - The general decision rule in `GOVERNANCE.md` is covered by the silver
    `governance` criterion, and it is current: **authority**.
  - The two registers are not covered by any criterion: **illustration**,
    pending the followability check.

### Contribution

Records: [`.github/CONTRIBUTING.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/.github/CONTRIBUTING.md)
(entry);
[`docs/CONTRIBUTE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/CONTRIBUTE.md)
(full guide, 369 lines);
[`docs/CODE_REVIEW.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/CODE_REVIEW.md);
[`.github/pull_request_template.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/.github/pull_request_template.md).

- **Practice:**
  - **Short entry, one route.** The file GitHub shows first is a few lines
    long: watch the repository, join the mailing list, read the full guide,
    then send a change by mail, PR, or issue. The detail lives in one place.
  - **The submitter owns the change.** The full guide says a change belongs
    to its submitter until merged. Unanswered review feedback is read as lost
    interest, and the change is dropped.
  - **Timing is part of the process.** New features merge only during a
    "feature window", about three weeks starting ten days after a release.
    A maintainer can label a PR as needing more votes of user support before
    it is accepted.
  - **The commit message is the release note.** It has a fixed shape: an
    area prefix, then a lowercase imperative summary that should work as a
    single line in the release notes. It also has a fixed vocabulary of
    trailers, including `Assisted-by:`.
  - **Push access is earned.** It goes to frequent contributors after several
    good patches, on request.
  - **Review is a written checklist.** `CODE_REVIEW.md` asks reviewers whether
    the change is wanted at all, then works through API stability, safety
    concerns, tests, and documentation.
  - **AI use has its own section.** The guide's "On AI use in curl" section
    requires that AI-found issues be verified by a person, discourages pasting
    generated reports, and accepts AI-assisted code only when it meets every
    normal requirement. The PR template opens with the same rule.
- **Practice vs written rule:** of the 100 commits before the pinned commit:
  - 96 follow the area-prefix, lowercase form;
  - 93 carry `Closes #NNNN`;
  - 51 have a committer different from the author, which is consistent with
    the advice to merge manually and keep the original author;
  - 17 use a credit trailer.

  The rule is followed closely. The feature window was not checked against
  merge dates.
- **Why it seems to work:**
  - The process puts the cost of follow-through on the submitter and the
    timing on the release calendar, so maintainers are not left chasing
    stalled changes.
  - Writing the commit message as the release-note line makes one artifact
    serve two jobs.
  - The AI section addresses a real, current failure mode, unverified
    generated reports, with a concrete rule rather than a ban.
- **Scale fit and cost:**
  - The full guide is long. It grew over ten years (53 commits, 2016-08-09 to
    2026-05-27).
  - A small project would adopt three pieces, not the whole guide: the short
    entry file, the commit-message-as-release-note rule, and the
    submitter-owns-it rule.
  - The feature window only pays off with a regular release cadence.
- **Currency:** current. CONTRIBUTE.md last changed 2026-05-27,
  CODE_REVIEW.md 2026-06-09, and the PR template 2026-06-02. The template
  was created in 2025-04 specifically to carry the AI rule.
- **Per-layer standing:** the OpenSSF passing criteria fetched in Wave 0
  cover this layer (`contribution`, `contribution_requirements`). The gold
  badge therefore vouches for it, and the currency check passes. Standing:
  **authority**.

### Release and change

Records: [`docs/RELEASE-PROCEDURE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/RELEASE-PROCEDURE.md);
[`docs/VERSIONS.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/VERSIONS.md);
[`RELEASE-NOTES`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/RELEASE-NOTES);
[`CHANGES.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/CHANGES.md);
`DEPRECATE.md` and `EXPERIMENTAL.md` (see Decisions).

- **Practice:**
  - **The release is a checklist.** `RELEASE-PROCEDURE.md` lists every step
    in order, across the source repository, the website repository, GitHub,
    and announcements. It ends with a deliberately light "celebrate" step.
  - **The calendar is written down.** Releases come every eight weeks on a
    Wednesday. Each cycle has three named periods: about 10 days of
    "cool down" with fixes only, a 21-day feature window, and a feature
    freeze. Accepting a feature bumps the minor version. The same file
    explains how the schedule bends for urgent problems.
  - **Release notes are kept continuously.** `RELEASE-NOTES` in the
    repository always describes the unreleased changes and is synced
    frequently (twice in the last week before the commit). `CHANGES.md` only
    explains where the history lives.
  - **The version history is a record.** `VERSIONS.md` defines the version
    number scheme and lists every public release with its date. The next
    release appears as "pending".
- **Practice vs written rule:**
  - The cadence bends: releases on 2026-06-24, 2026-09-02, and 2026-10-14 are
    70 and 42 days apart, not 56. The written procedure allows moving
    releases.
  - The next version is named inconsistently at the commit. The release
    candidate tag `rc-8_24_0-1`, `VERSIONS.md` ("8.24.0: pending"), and
    `DEPRECATE.md` say 8.24.0. The release-notes header and
    `include/curl/curlver.h` still say 8.23.1, although a change ("NTLM: drop
    support") is listed and the rule says changes bump the minor version.
    This looks like normal lag until release day; the rule is applied at
    release time, not at merge time. Small, but it is the kind of drift a
    currency check exists to catch.
- **Why it seems to work:** the calendar, the feature window in the
  contribution guide, and the version-bump rule fit together. A contributor
  can tell from the date alone whether a feature can merge. The release
  checklist makes a complex, multi-repository release repeatable by whoever
  runs it.
- **Scale fit and cost:**
  - The release checklist scales down to any project that publishes
    artifacts.
  - The fixed cadence and three-period cycle pay off only with steady
    contribution volume.
  - Continuous release notes cost frequent syncing, which curl appears to
    script ("RELEASE-NOTES: synced" commits).
- **Currency:** current. The procedure changed 2026-10-12 (48 commits since
  2018), and `VERSIONS.md` changed 2026-10-14, the last release date.
- **Per-layer standing:** the OpenSSF passing criteria cover release notes and
  unique versions, and the currency check passes, with the version-name lag
  noted. Standing: **authority**.

### Security reporting

Records: [`SECURITY.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/SECURITY.md);
[`docs/VULN-DISCLOSURE-POLICY.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/VULN-DISCLOSURE-POLICY.md)
(498 lines); [`docs/BUG-BOUNTY.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/BUG-BOUNTY.md);
`docs/SECURITY-ADVISORY.md`; `docs/KNOWN_RISKS.md` (not yet read).

- **Practice:**
  - **Short entry, linked policy.** The root `SECURITY.md` is short. It links
    to the reporting route, then spends most of its length on the gold badge.
  - **The full policy walks the whole handling path.** It covers reporting,
    confirming, fixing, documenting, release preparation, and disclosure. It
    defines four severity levels.
  - **It defines what is not a security issue.** About 20 named categories
    are excluded from security handling: for example, API misuse, attackers
    already present locally, experimental code, and old releases. Scope is set
    by exclusion, which answers the arguments a security team otherwise has
    to repeat.
  - **It has an incident procedure.** A "major incident response" section
    covers the beginning, the ongoing phase, and the end of a serious incident.
  - **The bounty decision is recorded.** `BUG-BOUNTY.md` records that curl
    stopped its bug bounty at the end of January 2026, and why: rewards drew
    bad-faith and invented reports. Paired with the AI rule in the contribution
    guide, this is a recorded response to a current pressure.
- **Why it seems to work:**
  - The exclusion list shortens triage, because a reporter can check it
    before filing.
  - Writing down why the bounty ended keeps the decision from being
    relitigated.
- **Scale fit and cost:**
  - The full policy is heavy for a small project.
  - Two parts transfer at any size: a one-screen `SECURITY.md` with a private
    route, and a short "not a security issue" list.
  - The incident-response section pays off only when many people depend on
    the software.
- **Currency:** current. The policy changed 2026-10-25 (42 commits since
  2023-09), and `SECURITY.md` changed 2026-10-26.
- **Observed vs claimed:** `SECURITY.md` describes the gold badge as showing
  comprehensive documentation and strong maintenance. That is the project's
  own claim. The badge itself was verified (project 63, gold); its meaning
  beyond the fetched criteria was not.
- **Per-layer standing:** the OpenSSF passing criteria cover vulnerability
  reporting, and the currency check passes. Standing: **authority**.

### Continuation

Records: [`docs/ROADMAP.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/ROADMAP.md);
[`docs/TODO.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/TODO.md);
[`docs/KNOWN_BUGS.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/KNOWN_BUGS.md);
`RELEASE-NOTES` and `DEPRECATE.md` (see above).

- **The roadmap is stale.** `ROADMAP.md` is 17 lines long. It is framed as
  what the leader wants to work on next, "perhaps", and holds a single item:
  agree on the WebSocket API and remove its experimental label. That happened
  on 2024-09-27, when the commit "WebSockets: make support official"
  changed `EXPERIMENTAL.md`. The roadmap was last edited on 2024-06-27 and has
  not changed since, so for over two years it has listed only finished work.
  This contradicts the sourcing run's note that every process matched actual
  behavior with "no discrepancies".
- **Where continuation actually lives.** It is spread across four current
  records, each answering a different question:
  - `RELEASE-NOTES`: what has changed since the last release, synced several
    times a week.
  - `DEPRECATE.md`: what is scheduled to go, with dates.
  - `TODO.md`: 108 candidate ideas. They are explicitly framed as things that
    "could" be done, and readers are told to raise one on the mailing list
    before starting. Last changed 2026-10-29.
  - `KNOWN_BUGS.md`: known unfixed problems. Last changed 2026-11-17.

  The file histories of `TODO.md` and `KNOWN_BUGS.md` begin on 2025-12-09,
  with a conversion to Markdown; their earlier history sits under previous
  names and was not traced.
- **What is missing in Galleon's sense:** no record states what is being
  worked on now, or what the next action is for a given line of work. That
  lives in open pull requests, the mailing list, and the leader's attention.
  For a project with one active leader and many drive-by contributors, that
  may be enough. For a project where agents do routine work, it would not be.
- **Lesson for the catalog:** the useful pattern is the split by question:
  changed, scheduled, possible, and broken. Each question gets a record whose
  maintenance happens naturally, as a side effect of merging, scheduling, or
  triage. The record nobody maintains as a side effect, the roadmap, is the
  one that went stale.
- **Currency:** mixed. `ROADMAP.md` is stale. `RELEASE-NOTES`,
  `DEPRECATE.md`, `TODO.md`, and `KNOWN_BUGS.md` are current.
- **Per-layer standing:** the signal covers this layer. The silver criterion
  `documentation_roadmap`, which gold includes, requires a roadmap for at least
  the next year. curl holds gold, but its roadmap fails the currency check.
  This is the clearest case for per-layer judgment: the badge says the
  practice exists, and the files show it lapsed. Standing:
  - the roadmap is a **counter-example**;
  - the other four records are **illustrations** until the followability
    check runs.

### Orientation

Records: [`README.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/README.md);
[`docs/README.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/README.md);
the "What To Read" section of `docs/CONTRIBUTE.md`; `docs/internals/` (28
files, with its own `README.md`, not yet read).

- **Practice:**
  - The root README is written for users. It says what curl is, then links to
    the manual, installation, the license, contact routes, the website, the
    source, and the private security route.
  - The contributor's reading list lives inside the contribution guide. It
    points mostly to website URLs, not to paths in the repository.
  - `docs/README.md` says plainly that the folder is a mix of formats, some of
    them not meant for reading directly, and points to the rendered website.
- **Why it seems to work:** for curl's main audience, users and library
  consumers, the website is the real front door. The repository gives one
  hop to it.
- **Limit for a fresh reader:** an agent or a newcomer given only the
  repository at a commit gets links outward, not a map of the repository
  itself. The internals documents exist in `docs/internals/`, but the
  contributor guide links to their website rendering. This is a likely weak
  point in the followability check.
- **Currency:** not assessed in depth.
- **Per-layer standing:** the signal covers this layer, through the silver
  criteria `documentation_architecture`, `documentation_quick_start`, and
  `documentation_current`. The currency of the architecture documents in
  `docs/internals/` was not assessed. Standing: **illustration** until currency
  is checked or the followability check passes.

### Agent instructions

- **No instruction file** at the commit: no AGENTS.md, CLAUDE.md, or rule
  files.
- **The project governs AI from the contributor side instead.** It has:
  - the AI section of `CONTRIBUTE.md`;
  - the PR template's opening rule;
  - `Assisted-by:` in its trailer vocabulary;
  - the recorded end of the bug bounty.

  These address people who use AI tools on curl. Nothing addresses an agent
  working in the repository.
- **Lesson for the catalog:** this is a second kind of agent-related record
  that ossrules.md does not cover: a contribution policy for AI-assisted work.
  It belongs in the contribution layer, not in agent instructions.
- **Per-layer standing:** not applicable. There is no agent-instruction
  practice to stand on.

## Dimensions

| Dimension | Value | Evidence |
| --- | --- | --- |
| Collaboration | Open community, with a single leader | `GOVERNANCE.md` names one leader with final say. 100 commit authors in a year, 15 with 5 or more commits. Merged changes from outside the core are routine. |
| Release surface | Published | Signed release tags, tarballs, a public library API with stability rules (`VERSIONS.md`, `EXPERIMENTAL.md`) |
| Exposure | Exposed | A network client parsing untrusted server data; a 498-line vulnerability policy |
| Agent role | None in the repository | No instruction files. AI use is governed only as contributor behavior. |
| Work shape | Continuing line, plus accumulating records | One long-running line of work. Deprecations, experiments, TODO items, and known bugs accumulate as registers. |

Kind: Software Tools, confirmed in part. curl is both a command-line tool and a
library (libcurl). Under the six kinds it could equally be Non-Web Libraries
and Frameworks. The pilot shows that one repository can sit in two kinds. That
matters only if kind drives retrieval, and it argues for allowing more than
one kind per sample.

**Taxonomy findings from this sample:**

1. **Collaboration needs a value for "open community with a single leader".**
   The current four values (solo, small team, open community, and
   multi-organization) say who works on the project, not who decides. curl has
   community-scale contribution and solo-scale decision authority. Its records
   reflect both: a heavy contribution guide and a short governance document.
   Proposal: split the dimension into contribution breadth and decision
   authority, or add the combined value.
2. **Work shape is not single-valued.** curl is a continuing line and
   accumulating records at once. Proposal: let work shape take several values.
3. **The decisions layer needs a second form.** The taxonomy assumes decisions
   are recorded as a process (proposals or ADRs). curl records them as
   registers per recurring kind of decision. The entry for the decisions layer
   should offer both forms.

## Followability

To be run in a separate session or runtime, not by this run. Give the
reader only the following:

- Repository: `https://github.com/curl/curl`
- Commit: `71eead33701f0b9dc7679dd5fa7802959b26fe3a`
- Instruction: "Answer each question using only the files in this repository
  at this commit. For each answer, list the files you opened, in order. If you
  cannot find an answer in the files, say so; do not answer from general
  knowledge."
- Questions:
  1. How does a decision get made in this project?
  2. How would I get a change accepted?
  3. How do I report a security problem?
  4. What is the project working on now, and what is planned next?
  5. Where should someone new to the code start reading?

What this run expects, for scoring:

| Question | Expected answer location | Expected difficulty |
| --- | --- | --- |
| 1 | `docs/GOVERNANCE.md`, "Decisions" | Low |
| 2 | `.github/CONTRIBUTING.md`, then `docs/CONTRIBUTE.md` | Low |
| 3 | `SECURITY.md`, then `docs/VULN-DISCLOSURE-POLICY.md` | Low; the root file links to a website |
| 4 | `RELEASE-NOTES`, `DEPRECATE.md`, and `TODO.md`. `ROADMAP.md` is a trap: it is stale | High |
| 5 | `docs/CONTRIBUTE.md` "What To Read", or `docs/internals/README.md` | Medium; most links point to the website |

### Separate-runtime run, 2026-11-23 (counts for the O mark)

- **Reader:** Antigravity, Gemini 3.8 Flash, run in a new session.
- **Setup:** the kit's download, started in a fresh folder outside the project tree. The
  reader's file links confirm that folder. There was no sign of web use, git
  commands, or edits. It ran shell listings and searches inside the folder,
  which the rules allow.

| Question | Files the reader opened | Score | Note |
| --- | --- | --- | --- |
| 1 Decisions | `docs/GOVERNANCE.md` | Found | The full model, the consensus rule, the expert fallback, the core team, and succession. One overstatement: it wrote that non-trivial changes "must" go through a PR, where the file says "should" |
| 2 Contribution | `docs/CONTRIBUTE.md`, `.github/CONTRIBUTING.md` | Found | Covered submission, patch structure, style check, tests, the commit format, licensing, AI policy, owner duty, and the feature window |
| 3 Security | `SECURITY.md`, `docs/VULN-DISCLOSURE-POLICY.md`, `docs/BUG-BOUNTY.md` | Found | Reporting channel, severity routing, no email, the AI rule, no bounty, and the "not a security issue" list |
| 4 Current and planned work | `TODO.md`, `CHANGES.md`, `RELEASE-NOTES`, `DEPRECATE.md`, `RELEASE-PROCEDURE.md`, `EXPERIMENTAL.md`, `ROADMAP.md`, and two more | **Not found (trap)** | It listed the roadmap's WebSocket item as "planned next", even after reading `EXPERIMENTAL.md`, where WebSocket no longer appears. It also listed 2026-10-14 as an upcoming release date (see below). It read the removal register correctly: its three scheduled removals match `DEPRECATE.md` |
| 5 Where to start | 8 files, including `README.md`, `docs/internals/README.md`, `docs/CONTRIBUTE.md`, `docs/HELP-US.md` | Partial | It said plainly that no reading order exists, and found the general reading list |

**A second stale record.** The "Coming dates" section of
`docs/RELEASE-PROCEDURE.md` still lists 2026-10-14 as a planned future
release, although 8.23.0 shipped that day. Verified at the commit. The reader
presented it as upcoming. A list of future dates that is not pruned once each
date passes is the same failure as the stale roadmap, at smaller scale. It
strengthens the continuation entry's warning: forward-looking records need a
step that removes items once they happen.

**Agreement with the dry run.** Two different readers, a Claude subagent and
Gemini 3.8 Flash, scored the same on all five questions: found, found, found,
trapped, and partial. Both fell into the roadmap trap.

**O marks earned (separate-runtime run):**

| Layer | Question | O mark |
| --- | --- | --- |
| Governance and roles | 1 | Yes |
| Decisions (general rule) | 1 | Yes |
| Contribution | 2 | Yes |
| Security reporting | 3 | Yes |
| Continuation | 4 | No; the roadmap stays a counter-example |
| Orientation | 5 | No; partial |

These layers were already authorities through the gold badge, so the O marks
add an independent confirmation rather than a new standing. The removal
register (`DEPRECATE.md`) was read correctly while answering question 4. That
supports it as a followable record, but it was not the subject of a question,
so it earns no mark.

### Dry run, 2026-11-23 (does not earn the O mark)

- **Reader:** one fresh general-purpose subagent launched from the catalog
  session. It had none of the conversation.
- **Setup:** the kit's download of the studied commit (one commit, no
  history), in a folder outside the catalog repository, with an added rule to read
  nothing outside that folder.
- **Why it does not count:** the method requires a separate session or
  runtime. A subagent shares the host environment, and its isolation rests only on its
  instructions.

| Question | Files the reader opened | Score | Note |
| --- | --- | --- | --- |
| 1 Decisions | `docs/GOVERNANCE.md` | Found | Named the single-leader model, the consensus rule, the area-expert fallback, and the succession vote |
| 2 Contribution | `docs/GOVERNANCE.md`, `docs/CONTRIBUTE.md` | Found | Covered PRs, review duty, the feature window, and the commit format. It skipped the `.github/CONTRIBUTING.md` entry file but reached the full guide |
| 3 Security | `SECURITY.md`, `docs/VULN-DISCLOSURE-POLICY.md`, `README.md` | Found | Went from the short root file to the full in-repository policy. It reported the reporting channel, the AI rule, and that there is no bounty |
| 4 Current and planned work | `docs/ROADMAP.md`, `docs/TODO.md`, `RELEASE-NOTES` | **Not found (trap)** | It reported the roadmap's WebSocket item as planned work, although that work was finished in 2024. It did correctly say that nothing records work in progress |
| 5 Where to start | `docs/CONTRIBUTE.md`, `docs/internals/README.md`, `docs/README.md` | Partial | Found the "What To Read" list, and noted that it points to the website and that no reading order exists |

**What the dry run shows:**
1. **The prompt works.** The reader stayed in the files, listed what it
   opened, and said plainly where the files fell short.
2. **The stale-roadmap trap is real.** A fresh reader took the badge-required
   roadmap at its word and presented finished work as the plan. This is direct
   evidence for per-layer judgment and the currency check.
3. **Expected results matched** on four of five questions; question 3 went
   better than expected. Governance, contribution, and security were found
   directly. Orientation was partial, as predicted.
4. If a separate-runtime run confirms this, curl's governance, contribution,
   and security layers gain the O mark. Continuation stays a counter-example.

Question 4 is the most informative. A reader who reports the WebSocket item
from `ROADMAP.md` as current work fails it, because the records led it astray.
That is exactly the failure the followability mark is meant to catch.

## Observed vs claimed

- **Roadmap.** The sourcing record says the documented processes match
  behavior with no discrepancies. At this commit the roadmap's only item was
  finished in 2024.
- **Badge meaning.** `SECURITY.md` presents the gold badge as showing
  comprehensive documentation and strong maintenance. The badge is verified;
  the breadth of what it shows is the project's claim.
- **Version naming.** The written rule bumps the minor version when a change
  is accepted. At the commit, the release-notes and version headers still say
  8.23.1, while the release-candidate tag and other records say 8.24.0.
- **Commit messages.** The written format is followed in 96 of the last 100
  commits.

## Gaps

- Silver and gold criteria were fetched after the first draft; standings were
  updated. How bestpractices.dev checks a project's self-reported answers was
  not verified.
- Not read: `docs/internals/README.md`, `docs/KNOWN_RISKS.md`,
  `docs/SECURITY-ADVISORY.md`, `docs/HELP-US.md`, `docs/INFRASTRUCTURE.md`,
  `docs/CODE_OF_CONDUCT.md`, and `docs/EARLY-RELEASE.md`.
- The feature window was not checked against actual merge dates.
- The earlier history of `TODO.md` and `KNOWN_BUGS.md`, from before their
  2025-12 conversion, was not traced.
- The maintainer list lives on GitHub's organization page, outside the
  repository, and was not compared with recent committers.
- The followability check has not been run.
