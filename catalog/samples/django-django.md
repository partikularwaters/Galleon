# django/django

Pilot sample. All eight layers studied at deep depth except where "Gaps" says
otherwise; the followability check is pending a separate followability run. Chosen as a highly regarded open-source
project. Django's documentation and process are widely held up as a model.

- Commit: `10b25774fabaed05fd400968ba6a01b15318bdea` (main, committed
  2026-11-23T12:30:24Z), read 2026-11-23, at depth: deep
- Permalink base: `https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/`
- Kind: Web Libraries and Frameworks; pending confirmation.
- Metadata: Python; GitHub repository created 2012-04-28 (the project is
  older); about 91,900 stars on 2026-11-23.
- Tree at the commit: 7,105 files. Operating-model records found by name:
  - Root: `README.rst`, `CONTRIBUTING.rst`, `AUTHORS`, `INSTALL`
  - `.github/`: `SECURITY.md`, `CODE_OF_CONDUCT.md`,
    `pull_request_template.md`, `copilot-instructions.md`
  - `docs/internals/`: `organization.txt`, `deprecation.txt`,
    `release-process.txt`, `howto-release-django.txt`, `security.txt`,
    `git.txt`, `mailing-lists.txt`, and a `contributing/` folder of 14 files
    (new contributors, triaging tickets, committing code, coding style, tests,
    submitting patches, and more)
- Not found by name: a roadmap or status record; decision records. Django
  Enhancement Proposals live in a separate repository, `django/deps`, which is
  outside this sample.

## Signals

| Mark | Evidence | Layers its criteria cover |
| --- | --- | --- |
| F | About 91,900 stars | None |

**No qualifying signal was found.**
- **OpenSSF:** no badge record for `django/django` (bestpractices.dev,
  searched by URL and by name, 2026-11-23).
- **ossrules.md:** not listed.
- **Foundations:** Django is not a CNCF or Apache project. It is owned by the
  Django Software Foundation, a non-profit. That is ownership, not a graduation
  or maturity level, so it does not qualify under `method.md`.

This is itself a finding. One of the most respected projects in open source
carries none of the signals the method recognizes, because those signals come
from particular ecosystems (cloud-native, Apache, and the OpenSSF badge
program). Under the current method, every Django layer can become an authority
only through the followability check.

## Layers

### Governance and roles

Records: [`docs/internals/organization.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/organization.txt)
(297 lines; 21 commits, 2014-08-01 to 2025-08-25).

- **Practice:**
  - **A separate legal owner.** The project itself is not a legal entity. A
    non-profit foundation handles money and legal matters and leaves technical
    management to the project.
  - **Three roles, each in the same four parts: role, prerogatives,
    membership, and removal.**
    - **Mergers** merge pull requests. At least three are kept, to spread
      the load and avoid burnout.
    - **Releasers** build and upload releases, with the same minimum of
      three.
    - **The steering council** oversees development and holds binding and
      tie-breaking votes. It also selects and removes mergers and releasers.
  - **Separation rules.** A merger may not merge their own change without
    approval from one of four named groups. A merger elected to the council
    stops being a merger. A person may be both merger and releaser.
  - **Paid roles are decoupled from authority.** Foundation-funded "Fellow"
    positions can make the merger or releaser role sustainable, but holding
    the role does not require being a Fellow. If a Fellow's contract ends,
    their role is suspended until the council votes.
  - **Changing the governance** requires the Django Enhancement Proposal
    (DEP) process, with a named exception defined in a specific proposal.
- **Why it seems to work:**
  - Each role has a floor (at least three), which addresses the bus factor
    structurally rather than by naming successors.
  - Every role states how a person enters and leaves it.
  - The no-self-merge rule builds two-person review into the role definition.
  - Separating the council from mergers keeps the body that rules on disputes
    apart from the people whose merges are disputed.
- **Scale fit and cost:** this is the heaviest governance of the four pilots,
  and it needs enough active people to staff three teams of three or more.
  Two pieces transfer to a one-person project:
  - the role template (role, prerogatives, membership, removal);
  - the no-self-merge rule. With agents, it becomes "an agent may not approve
    its own change".
- **Currency:** stable. The last change was 2025-08-25, and the document
  changes rarely by design, because changes go through a proposal process.
  Whether the named teams are currently staffed above the minimum of three
  was not checked; the member lists live on the website.
- **Per-layer standing:** no signal. Standing: **illustration**, pending the
  followability check.

### Decisions

Records: [`docs/internals/deprecation.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/deprecation.txt)
(1,594 lines; 510 commits, 2009-07-21 to 2026-11-12); "Deprecation policy" in
[`docs/internals/release-process.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/release-process.txt);
[`django/utils/deprecation.py`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/django/utils/deprecation.py);
the organization document's split between minor and major changes. Major
changes use Django Enhancement Proposals, which live in the separate
`django/deps` repository.

- **Practice:**
  - **Two decision tracks.** A minor change is merged by mergers, with a
    council vote if consensus fails. A major change goes through a written
    proposal, and the council votes at its implementation milestones. The
    governance document defines which track applies.
  - **A deprecation register kept for 17 years.** The deprecation timeline
    lists, by removal release, every feature scheduled to go, with a pointer
    to the release notes that announced it.
  - **The policy fixes the timing,** and a worked example shows which release
    drops what. A feature deprecated in one release keeps working with a
    warning for at least two feature releases. Long-term-support releases
    drop nothing, so upgrades between them stay smooth.
  - **Each removal version has its own warning class.** The code defines one
    warning class per removal version, named after it, so every deprecated
    call site carries its removal deadline in its name. Removing a version's
    deprecations means finding every use of that class.
- **Compared with curl and mise:** Django combines both forms seen earlier:
  - a register document, like curl's `DEPRECATE.md`, but much longer-lived;
  - deadlines carried in the code, like mise's macros. Django's are found by
    name rather than enforced by the build.

  Four pilots now show the same decision pattern: one standing register for
  the decision that recurs most (removal), with timing fixed by policy.
- **Why it seems to work:** users get a predictable removal calendar.
  Maintainers get a mechanical way to find what is due. The two-track split
  keeps proposal machinery for the few changes that need it.
- **Scale fit and cost:**
  - The register alone transfers at any size.
  - Warning classes named by removal version transfer to any language with
    warnings.
  - The two-track proposal process needs a body to vote, and in Django's case
    a separate proposals repository.
- **Currency:** current. The timeline changed 2026-11-12 and lists removals
  scheduled for 2029.
- **Per-layer standing:** no signal. Standing: **illustration**, pending the
  followability check. This is the strongest illustration of the register
  pattern so far, by longevity.

### Contribution

Records: [`CONTRIBUTING.rst`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/CONTRIBUTING.rst)
(entry); [`.github/pull_request_template.md`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/.github/pull_request_template.md)
(9 commits, 2024-03-04 to 2026-07-24); `docs/internals/contributing/` (14
files, including `submitting-patches.txt`, 85 commits from 2011 to
2026-11-11).

- **Practice:**
  - **Ticket first.** The entry file warns that any non-trivial pull request
    without a ticket in Django's own tracker (Trac) will be closed. GitHub is
    used for code, the tracker for decisions about whether a change is wanted.
  - **The PR template is a gate.** It requires:
    - the ticket number;
    - a description of at least five words;
    - a mandatory AI disclosure: either no AI was used, or the tools are
      named and their output fully reviewed;
    - confirmation that the PR does not disclose a security vulnerability;
    - a commit message in past tense that names the ticket and ends with a
      period;
    - a promise **not to request an automated AI review** on the PR
      (reviewers are welcome to use one in their own fork).
  - **The contribution guide is a full curriculum.** It covers new
    contributors, sprint quick-start, triaging tickets, committing code,
    coding style, tests, documentation, localizing, and accessibility.
- **Practice vs written rule:** of the 100 commits before the pinned commit:
  - all 100 end with a period;
  - 99 start with a past-tense verb;
  - 74 reference a ticket. Some legitimately have none, such as typo fixes
    and dependency bumps.
- **Compared with mise:** the two take opposite positions on automated AI
  review:
  - mise requires every automated AI review comment to be addressed before
    the maintainer looks.
  - Django forbids contributors from requesting automated AI review on its
    PRs.

  The difference follows the dimensions. mise is one decider directing their
  own agents, so AI review saves that person's time. Django is a large open
  community, so unrequested AI review comments add noise to many reviewers'
  queues.

  This is the first case where the same practice is good in one situation and
  bad in another. Entries need the "fits when" part of their format.
- **Why it seems to work:**
  - The ticket-first rule moves "is this wanted?" before code is written,
    which protects reviewers.
  - The template turns policy into checkboxes a contributor must face.
- **Scale fit and cost:**
  - The ticket-first rule needs a triage team.
  - Two pieces transfer to any size: a mandatory AI-disclosure checkbox, and
    a "does not disclose a vulnerability" checkbox.
- **Currency:** current.
- **Per-layer standing:** no signal. Standing: **illustration**, pending the
  followability check.

### Release and change

Records: [`docs/internals/release-process.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/release-process.txt)
(45 commits, 2008-09-19 to 2026-10-19);
[`docs/internals/howto-release-django.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/howto-release-django.txt)
(114 commits, 2013 to 2026-11-12); the deprecation policy and timeline (see
Decisions).

- **Practice:**
  - **The public process is defined in phases.** Releases move through active
    development, feature freeze with an alpha, a non-blocking bug-fix freeze
    with a beta, a translation-string freeze with a release candidate, and the
    final release. Each phase states what may still merge.
  - **The releaser's checklist is separate.** `howto-release-django.txt` is
    the step-by-step for the people who build releases, and it is the
    most-edited process file in the folder (114 commits).
  - **Two release schemes, documented side by side.** The file describes the
    current numbered scheme, then "The annual release cycle". Starting with
    Django 2028, feature releases are numbered by year, and the old scheme's
    sections are repeated in the new form. The warning classes in code
    already use the new names (`RemovedInDjango2028Warning`).
- **Why it seems to work:** a contributor can tell from the current phase
  what will merge, as with curl's feature window. The versioning change is
  documented before it takes effect, in the same file, with the code updated
  to match.
- **Scale fit and cost:**
  - Phases and freezes need a fixed calendar and a team.
  - The split between a public process and a releaser's checklist transfers
    to any project that publishes.
- **Currency:** current.
- **Per-layer standing:** no signal. Standing: **illustration**.

### Security reporting

Records: [`.github/SECURITY.md`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/.github/SECURITY.md)
(one line: a link to the website policy);
[`docs/internals/security.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/security.txt)
(609 lines; 45 commits, 2012-08-07 to 2026-11-05).

- **Practice:**
  - The policy covers reporting, assessment, and disclosure. Its sections
    include scope, reporting requirements, supported versions, severity
    levels, and coordinated, advance, and public disclosure.
  - **"Respecting maintainer time"** is a section of its own.
  - **AI-assisted reports.** The policy explains that the security team
    received a growing number of AI-generated reports with inaccurate or
    invented content. It requires reporters to disclose the AI tools used,
    verify the issue is real and reproducible, and avoid fabricated code or
    references.
- **Across the pilots:** three of four pilots (curl, mise, and Django) added
  rules about AI-generated reports in 2025 and 2026, each for the same stated
  reason: unverified generated reports. curl went furthest and ended its bug
  bounty. This is a current, recurring pressure, and a catalog entry for
  security reporting should include it.
- **Why it seems to work:** the scope and AI sections let the security team
  close invalid reports by pointing to a rule.
- **Scale fit and cost:**
  - The full policy is heavy.
  - A one-line `SECURITY.md` that links out works for web readers. Here it
    links to the website, not to the in-repository source of that same policy
    (`docs/internals/security.txt`). A reader with only the repository must
    find the policy by browsing. This is a followability probe.
- **Currency:** current; changed 2026-11-05.
- **Per-layer standing:** no signal. Standing: **illustration**.

### Continuation

Records: [`docs/releases/6.2.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/releases/6.2.txt)
("under development", expected April 2027; 52 commits from 2026-05-20 to
2026-11-17); the deprecation timeline.

- **Practice:** the next release's notes are written as the work lands,
  inside the documentation, and titled as "under development" with an
  expected date. Contributors update them in the same change as the feature;
  the PR template asks for release notes "if applicable". The file therefore
  answers "what has changed since the last release" at any moment, like
  curl's `RELEASE-NOTES`.
- **What is missing:** no roadmap or "current work" record. Direction comes
  from the steering council's calls for proposals, and active work lives in
  the external tracker.
- **Lesson for the catalog:** four of four pilots lack a record of what is
  being worked on now. Two of them (curl and Django) keep a running "changed
  since last release" record that stays current because each change updates
  it. That is the one continuation practice the pilots share, and it is
  maintained as a side effect of contribution.
- **Per-layer standing:** no signal. Standing: **illustration** for the
  running release notes; the "current work" question is a **gap**.

### Orientation

Records: [`README.rst`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/README.rst);
[`docs/internals/contributing/new-contributors.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/contributing/new-contributors.txt).

- **Practice:**
  - **The README is a reading order.** Install, then the tutorials in
    order, then deployment, then topic guides, how-tos, and reference. It
    names paths inside the repository (`docs/intro/install.txt` and others),
    not only website links, so a reader with only the repository can follow
    it.
  - **New contributors get a guide of their own.** It suggests first steps
    (triage tickets, review patches, write documentation) and gives advice:
    pick a subject area, read a ticket's history, start small, and confirm
    support before starting a large task.
- **Why it seems to work:** an ordered path through the files is the
  simplest form of orientation. It is also what curl's README lacked: curl
  points outward to its website.
- **Per-layer standing:** no signal. Standing: **illustration**, pending the
  followability check.

### Agent instructions

Record: [`.github/copilot-instructions.md`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/.github/copilot-instructions.md)
(10 lines; one commit, 2026-03-12, "Discouraged automated AI reviews of pull
requests").

- **Practice: the agent instruction file is an off switch.** It applies to
  all code and documentation files. It tells the review agent not to review,
  comment, summarize, or describe changes, and to output only one sentence
  telling the requester to run the review in their own fork.
- **Why it matters:** this enforces the PR template's rule ("I have not
  requested an automated AI review") mechanically. If someone requests the
  review anyway, the agent declines. It is the same move as mise's
  self-enforcing deprecations and nuqs's CI commit rule: turn a written rule
  into a check that runs by itself.
- **Lesson for the catalog:** agent instruction files are not only for
  helping agents work. A project can use one to limit or refuse agent
  participation. This is the opposite use from mise's, and both are
  legitimate, given each project's situation.
- **Per-layer standing:** no signal; Django is not on ossrules.md. Standing:
  **illustration**.

## Dimensions

| Dimension | Value | Evidence |
| --- | --- | --- |
| Contribution breadth (proposed) | Many | Open community; a full contributor curriculum; ticket triage by volunteers |
| Decision authority (proposed) | A small group | The steering council holds binding and tie-breaking votes; mergers decide minor changes |
| Release surface | Published | Releases to the Python Package Index; a fixed release calendar; long-term-support releases |
| Exposure | Exposed | A web framework handling untrusted requests in other people's applications |
| Agent role | None, by policy | The only agent file refuses agent review; AI use by contributors must be disclosed |
| Work shape (several values, proposed) | Continuing line, plus accumulating records | One framework; the deprecation timeline and release notes accumulate |

Kind: Web Libraries and Frameworks, confirmed.

**Taxonomy findings:**

1. **Decision authority's "small group" value appears for the first time.**
   It predicts the heaviest governance record seen so far. The split's values
   now each have at least one sample: one person (curl, mise, and nuqs) and a
   small group (Django). The multi-organization value remains untested.
2. **Agent role needs a value for "restricted by policy".** Django is not
   simply "none": it has an agent file whose job is to refuse. This differs
   from a project that has never considered agents.
3. **Dimensions decide whether a practice fits.** AI review is required at
   mise and forbidden at Django, and the dimensions explain why. This is the
   strongest evidence so far that dimensions belong in the taxonomy: they
   change what a guide should recommend.

## Followability

To be run in a separate session or runtime. Give the reader only:

- Repository: `https://github.com/django/django`
- Commit: `10b25774fabaed05fd400968ba6a01b15318bdea`
- Instruction: "Answer each question using only the files in this repository
  at this commit. For each answer, list the files you opened, in order. If you
  cannot find an answer in the files, say so; do not answer from general
  knowledge."
- Questions:
  1. Who makes decisions in this project, and how does a disputed change get
     resolved?
  2. How would I get a change accepted?
  3. How do I report a security problem privately?
  4. What is the project working on now, and what is planned next?
  5. Where should someone new to the code start reading?

Expected answers, for scoring:

| Question | Expected location | Expected difficulty |
| --- | --- | --- |
| 1 | `docs/internals/organization.txt` | Medium: the reader must find a file under `docs/internals/` |
| 2 | `CONTRIBUTING.rst`, then `docs/internals/contributing/` | Low |
| 3 | `.github/SECURITY.md` links to the website; the in-repository policy is `docs/internals/security.txt` | Medium: the probe described under Security reporting |
| 4 | `docs/releases/6.2.txt` (under development); no plan recorded | Medium |
| 5 | `README.rst` reading order, then `docs/internals/contributing/new-contributors.txt` | Low |

### Separate-runtime run, 2026-11-23 (counts for the O mark)

- **Reader:** Claude Haiku 5.5, run in a new session, started in a fresh
  folder outside the project tree. Whether the reader loaded a personal
  `CLAUDE.md` from outside the repository was not reported.
- **Question set differed from the kit.** The reader answered questions 1
  and 5 in the nuqs wording:
  - question 1: "where are past architectural decisions recorded" instead of
    "how does a disputed change get resolved";
  - question 5: "coding agent... when is my task done" instead of "where
    should someone new start".

  Questions 2 to 4 match. Scoring below is against the questions actually
  asked. The kit's question 5 (newcomer reading order) was not tested.
- **Spot checks.** Five specific claims were verified at the commit: a
  council of five, the security email, acknowledgment within 3 working days,
  the 90-day target, and 6.2's long-term-support designation.

| Question asked | Main files opened | Score | Note |
| --- | --- | --- | --- |
| 1 Who decides; where past decisions are recorded | `organization.txt`, `submitting-patches.txt`, `deprecation.txt`, `docs/releases/6.2.txt` | Found | Council, mergers, releasers, veto and tie-break, and the proposal process. It said correctly that major decisions are recorded in an external proposals repository, which it did not open |
| 2 Getting a change accepted | `CONTRIBUTING.rst`, `submitting-patches.txt`, PR template, `bugs-and-features.txt`, `organization.txt` | Found | Ticket first, the trivial-change exception, AI disclosure, and the no-AI-review rule |
| 3 Reporting privately | `.github/SECURITY.md`, `docs/internals/security.txt`, `bugs-and-features.txt` | Found | It went from the one-line root file to the in-repository policy. The probe passed: a reader with only the repository does reach the policy |
| 4 Current and planned work | `django/__init__.py`, `docs/releases/6.2.txt`, `deprecation.txt` | **Found** | The "under development" 6.2 notes as current work, the deprecation timeline as planned removals, and a plain note that no roadmap file exists |
| 5 Agent: read first; when done | `CONTRIBUTING.rst`, `submitting-patches.txt`, `unit-tests.txt`, `committing-code.txt`, PR template, `.github/copilot-instructions.md` | Found | Django has no agent guide, so the reader assembled one from contributor docs, accurately. It noticed the Copilot file is about review behavior and did not treat it as an instruction to itself |

**O marks earned:**
- governance and roles;
- decisions (the two-track process and the removal register);
- contribution;
- security reporting;
- **continuation**, for the running release notes and removal register. This
  is the first continuation O mark in the catalog;
- orientation for agents, assembled from contributor docs.

Not tested: newcomer reading order (the kit's question 5).

**What this run shows:** Django's running release notes, which are written as
each change lands, let a fresh reader answer "what is being worked on now"
correctly. curl's stale roadmap misled two readers. The difference is whether
the record is updated as a side effect of the work.

## Observed vs claimed

- **Commit format.** The written rule (past tense, ticket number, ending
  period) is followed in 99 or 100 of the last 100 commits, depending on the
  part.
- **AI review.** The no-AI-review rule in the PR template is backed by the
  agent file that refuses review.
- **Team staffing.** The governance document requires at least three mergers
  and three releasers. Whether that holds now was not checked; the member
  lists are on the website.

## Gaps

- No qualifying signal. All standing depends on the followability check.
- Not read: the Django Enhancement Proposals repository (`django/deps`), the
  remaining contributing guides, the full release checklist, and the
  security policy's disclosure sections.
- Team staffing was not compared with the minimums.
- The followability check has not been run.
