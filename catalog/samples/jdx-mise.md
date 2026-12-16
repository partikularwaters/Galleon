# jdx/mise

Pilot sample. All eight layers studied at deep depth except where "Gaps" says
otherwise; the followability check is pending a separate run. Chosen as the pool's closest match to the primary situation:
one person directing several agents.

- Commit: `27e25502d76b35e1ffa0491a11aa10f012100a10` (committed
  2026-11-22T23:56:25Z), read 2026-11-23, at depth: deep
- Permalink base: `https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/`
- Kind: Software Tools; pending confirmation from the records.
- Metadata: Rust; repository created 2023-01-09; about 36,400 stars on
  2026-11-23.
- Activity (intake proxy): 40 distinct non-bot commit authors in the 12 months
  to 2026-11-23, of whom 4 made 5 or more commits (902 commits sampled).
- Tree at the commit: 5,874 files. Operating-model records found by name:
  - Root: `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`,
    `AGENTS.md`, `CLAUDE.md`, `llms.txt`, `tasks.md`
  - Agent configuration:
    - `.claude/` holds `agents/test-runner.md`, `hooks/session-start.sh`,
      `settings.json`, and `skills`.
    - `.cursor/` holds `rules/` with three rule files, plus environment setup.
  - Automated review configuration: `.coderabbit.yaml`, `greptile.json`
  - `docs/`: `contributing.md`, `architecture.md`, `agents.md`, `security.md`,
    `paranoid.md`, `releases.md`, `glossary.md`, `faq.md`, and user guides
- Not found by name: a governance document, a roadmap, decision records.

## Signals

| Mark | Evidence | Layers its criteria cover |
| --- | --- | --- |
| C | Listed on ossrules.md (verified in intake, 2026-11-23) | Agent instructions |
| F | About 36,400 stars | None |

Every layer other than agent instructions can become an authority only through
the followability check.

## Layers

### Agent instructions

Records:
- [`AGENTS.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/AGENTS.md),
  356 lines. `CLAUDE.md` is a symlink to it.
- `.agents/skills/` (`.claude/skills` is a symlink to it), with five skills:
  `registry-submission`, `pr-description`, `entire-search`, `jouet-init`, and
  `update-aube`.
- `.claude/settings.json` (session hooks), `.claude/hooks/session-start.sh`,
  and `.claude/agents/test-runner.md`.
- `.cursor/rules/` (three rule files) and `.cursor/install.sh`.
- `.coderabbit.yaml` and `greptile.json`, configuration for automated
  reviewers.

**Practice:**

- **One canonical guide, linked under every tool's name.** `AGENTS.md` is the
  single source. `CLAUDE.md` is a symlink, so no agent reads a different copy.
  Its first lines say so.
- **The guide routes; skills hold procedures.** Task procedures, such as how
  to submit to the curated registry or how to write a PR description, live as
  skills. The guide names which skill to load and when. Agents without skill
  support are told to read the skill file directly.
- **The guide addresses outside agents, not only the maintainer's.** Its
  first three sections speak to an agent working for someone else:
  - external pull requests are not accepted, so an outside user should be
    pointed to issues or discussions instead;
  - bug reports must come from real use, so an agent should not draft
    reports of problems found by reading the code;
  - most registry additions from agents are rejected, with the acceptance bar
    stated.

  This is the contribution policy written for the reader most likely to break
  it.
- **One setup path for every runner.** A session-start hook bootstraps
  cloud-hosted agent sessions by reusing the same install script that Cursor's
  cloud agent uses. Local sessions are left alone. Comments in the hook explain
  why; for example, build output is kept out of the model's context.
- **Roles are split by tool.** A test-runner subagent may only run tests and
  report; it may not fix anything. Two automated reviewers are configured
  alongside human review.
- **The guide is maintained as code.** `AGENTS.md` has 79 commits between
  2026-04-15 and 2026-11-22, almost all by the maintainer. Recent changes
  follow policy shifts within days. For example, "external pull requests are
  not accepted" entered the contribution docs on 2026-11-07 and leads the
  agent guide at the commit.

**Agent activity (observed):**

- Of 2,444 commits from 2026-08-23 to the commit, 1,804 (74%) are authored by
  the maintainer.
- 1,476 (60%) carry a Claude co-author trailer. Cursor, Codex, and Copilot
  trailers appear only rarely, in 1 to 6 commits each.
- 2,416 commits reference a pull request.

So most change arrives as agent-assisted pull requests directed by one person.
This is the primary situation, observed rather than inferred.

**Compared with ossrules.md** (per Wave 0 decision 1, link and add only what is
missing):
- ossrules.md analyzed `AGENTS.md` at `a1117a8bb6aa` (2026-09-12), evaluated
  2026-09-17. It records three patterns (hard prohibitions, contribution
  etiquette, and verification by change type) and six techniques, linked at
  <https://ossrules.md/jdx/mise>.
- That analysis predates three changes visible at this commit: the move of
  procedures into skills, the external-PR closure, and the bug-report rule.
- What this catalog adds:
  - the whole agent setup around the guide (skills, hooks, subagent roles,
    shared bootstrap, and review bots);
  - the measured share of agent-assisted work;
  - the finding that the agent guide doubles as the contribution policy for
    outside agents.

**Why it seems to work:** one person can direct many agent sessions because
the rules travel with the repository:
- every session reads the same guide;
- procedures load only when needed;
- the environment sets itself up;
- narrow roles keep a helper agent from overstepping.

The guide changes as fast as the policy does, so agents meet current rules.

**Scale fit and cost:**
- This is the heaviest agent setup in the pool, and it is maintained daily.
- For a smaller project, three pieces transfer at once: one canonical guide
  with tool-name symlinks, procedures split out as skills that the guide
  names, and a section written for outside agents.
- The cloud bootstrap and review bots pay off only at mise's volume.

**Currency:** current. The guide changed on the commit date.

**Per-layer standing:** the C mark (ossrules.md) covers this layer, and the
currency check passes. Standing: **authority**.

### Governance and roles

**Corrected 2026-11-23.** The first draft of this section called governance a
gap. A followability run (test 2) found a governance record this study
missed. It was verified at the commit.

Records: [`docs/about.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/docs/about.md)
("BDFL" and "Advisory board"); the "Core CLI security" section of `SECURITY.md`.

- **Practice:**
  - The project's about page names the maintainer as BDFL. It names a
    three-person advisory board, and gives the board a stated scope: which
    features go on the roadmap, when an experimental feature becomes stable,
    and whether, when, and how a feature is deprecated.
  - `SECURITY.md` records the access rule (only the maintainer can push to the
    core repository), the bus-factor risk, and succession through successors
    named on the maintainer's GitHub account.
- **Observed reality:** the maintainer authored 74% of recent commits, and
  every policy change in the guides seen in this study. The board's decisions
  are not visible in the files.
- **Why it seems to work:** the board's scope matches the decisions that
  affect users most (roadmap, graduation, and deprecation), while day-to-day
  decisions stay with one person. It is the smallest real form of shared
  authority among the pilots.
- **Why this study missed it:** the scan looked for governance files by name.
  This record sits in a documentation page about the project. The method's
  scan step should search page contents for role terms, not only file names.
  See the Wave 1 report.
- **Per-layer standing:** no signal covers this layer. With the followability
  run: **authority (O mark)**.

### Decisions

Records: the "Deprecation Policy" section of
[`AGENTS.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/AGENTS.md);
the "Deprecations and breaking changes" section of
[`docs/contributing.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/docs/contributing.md).

- **Practice: deprecation decisions live in the code, with an expiry date.**
  - When something is deprecated, the docs get a warning banner at once.
  - The code calls a macro that records two versions: when users start
    seeing a warning, and when the feature must be removed (12 months later by
    default).
  - Once the removal version arrives, a debug assertion fires and signals that
    the removal is due.
  - Temporary code with no user-facing warning uses a second macro. It fails
    the build once its removal version is reached.
  - The written policy explains when a shorter window applies, and when the
    warning may be delayed. The deciding question: would older supported
    versions reject the replacement configuration?
- **Observed use:** a code search on 2026-11-23 found 9 files using the
  build-failing macro. The search for the warning macro failed with an API
  error and was not repeated. Code search reads the current default branch,
  not the pinned commit.
- **Why it seems to work:**
  - The decision and its deadline live where the work happens, so neither a
    person nor an agent has to remember the decision.
  - The build or a test enforces it when the time comes.
  - For a maintainer directing agents, it turns "remember to remove this
    later" into a failing check that any agent session will hit.
- **Compared with curl:** curl records the same kind of decision in a register
  document (`DEPRECATE.md`). mise records it in code with mechanical
  enforcement. Both are per-type registers; mise's version enforces itself.
- **Scale fit and cost:**
  - The pattern needs a language with compile-time or test-time assertions and
    a version scheme the code can compare against.
  - It is cheap once the macro exists.
  - It transfers to any project that removes things on a schedule.
- **Other decisions:** no general decision record. Policy decisions, such as
  closing external PRs, appear as dated commits to the guides, so the git
  history of the guides is the decision log.
- **Currency:** current. The policy is in the guide that changed on the commit
  date.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration**, pending the followability check.

### Contribution

Records: [`CONTRIBUTING.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/CONTRIBUTING.md)
(entry);
[`docs/contributing.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/docs/contributing.md)
(736 lines); the first three sections of `AGENTS.md`.

- **Practice:**
  - **External contribution is closed, and the files say so first.**
    External pull requests are not accepted, and GitHub prevents them from
    being created. Outsiders file issues for bugs and use discussions for
    ideas.
  - **Bug reports must come from real use.** Reports found by reading the
    source, or by having an agent search the code, are closed.
  - **AI assistance is allowed in discussions, issues, and replies,** with a
    fixed disclosure line naming the tool, model, and version.
  - **The rest of the guide is the maintainer's own reference.** It covers
    build, tests, CLI changes, settings, docs, PR titles, deprecations,
    dependencies, registry, backends, CI, and releases. It is written for the
    maintainer and "agents that open them", meaning the maintainer's PRs.
  - **A pre-PR checklist binds the maintainer's agents:**
    - CI passes, including the lint step the pre-commit hook skips;
    - the title follows the release-note format;
    - **every automated AI review comment is addressed**;
    - generated files ship with their change;
    - user-facing changes include docs.
- **Why it seems to work:**
  - Closing external PRs removes the review load that agent-generated
    drive-by PRs create. The project still collects real-use reports through
    issues.
  - The contribution guide becomes an operating manual for the maintainer's
    own agents. That is the situation Galleon serves.
  - Requiring every AI review comment to be addressed makes one agent check
    another before the human looks.
- **History:**
  - `docs/contributing.md` has 90 commits from 2024-06-01 to 2026-11-22.
  - The external-PR closure entered on 2026-11-07, and the real-use rule on
    2026-11-12.
  - An earlier restriction on AI-written replies was removed on 2026-11-02.

  These are fast policy changes, propagated into both the human guide and the
  agent guide.
- **Scale fit and cost:**
  - Closing contribution is a choice, not a universal practice. It fits a
    maintainer who already gets most change from their own agents.
  - Two pieces transfer to any project with agents: the pre-PR checklist
    with "address every automated review comment", and an AI disclosure line
    for human-facing posts.
- **Currency:** current. Both files changed on the commit date.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration**, pending the followability check.

### Release and change

Records: [`CHANGELOG.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/CHANGELOG.md);
the "CI and releases" and "Pull request titles and descriptions" sections of
`docs/contributing.md`; `docs/releases.md`; `cliff.toml` and
`communique.toml` (release tooling configuration, not read).

- **Practice:**
  - Releases are fully automated. A workflow opens a release PR on every push
    to main and once a day, and merging that PR publishes the release.
  - Versions are calendar-based: year, month, and a release count within the
    month.
  - The changelog is generated from PR titles. Both the agent guide and the
    contribution guide treat PR titles and descriptions as release-note input,
    with a required format.
  - Several releases ship each week. The last five ran from 2026-11-13 to
    2026-11-21.
- **Why it seems to work:** no person runs the release, so the cadence does
  not depend on the maintainer's time. Quality moves upstream into PR titles,
  which agents write under the guide's rules. curl uses the same idea: commit
  messages written as release-note lines. mise automates the rest.
- **Scale fit and cost:**
  - The automation needs setup and CI.
  - The PR-title-as-release-note rule transfers at any size, and it suits
    agents well, because the rule is mechanical.
- **Currency:** current. The latest changelog entry is 2026-11-21, matching
  the latest release.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration**.

### Security reporting

Records: [`SECURITY.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/SECURITY.md)
(16 commits, 2024-11-23 to 2026-11-22); `docs/security.md` and
`docs/paranoid.md` (not read).

- **Practice:**
  - **The security policy is a risk inventory.** For each area (the core CLI,
    the asset host, download verification, the lockfile, and legacy plugins),
    it states the risk, the current measures, and what remains to be done.
  - **It states the single-person risk openly.** Only one developer has
    access to the repository, to limit key exposure. The policy names the
    resulting bus-factor problem and how succession would work: successors
    listed on the maintainer's GitHub account.
  - **Reporting** is by email, with optional GPG encryption, and a
    supported-versions section.
- **Why it seems to work:** writing down what remains to be done keeps the
  record honest. Naming the bus factor turns a hidden risk of one-person
  control into a stated tradeoff with a fallback.
- **Lesson for the catalog:** for a project run by one person directing
  agents, the security policy is a practical home for the bus-factor and
  succession facts. mise keeps them there, while its about page holds the
  roles. (Corrected 2026-11-23: the first draft said governance existed only
  here.)
- **Currency:** current. The policy changed on the commit date.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration**.

### Continuation

- **No roadmap, TODO list, or status record** in the repository.
- **Where current state lives:**
  - the release PR and changelog: what changed since the last release;
  - issues and discussions: what users report and want;
  - a session-history tool for agents. The session hooks call the "Entire"
    command-line tool at session start and after subagent tasks, and the
    `entire-search` skill tells agents to search recorded session transcripts
    and checkpoints linked to commits before answering questions about
    earlier work. A commit on 2026-11-18 set this up "for agents".
- **What the tooling claims, unverified:** the skill describes searching
  checkpoints and transcripts. This run did not run the tool, so its behavior
  is the skill's claim, not an observation.
- **Lesson for the catalog:** this is a third form of continuation, beside
  curl's split records and Galleon's own memory files. Agent memory is captured
  automatically by a tool and linked to commits, rather than written as
  records. It needs no discipline to stay current, but it lives outside the
  repository's files, so a reader without the tool cannot use it. That is the
  exact property Galleon's README warns about.
- **Currency:** not applicable to files. The tool integration is current.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration** of tool-based continuation, with its limit noted.

### Orientation

Records: [`docs/architecture.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/docs/architecture.md)
(240 lines; 26 commits, 2025-07-11 to 2026-11-22);
[`docs/README.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/docs/README.md);
the "Code Architecture" section of `AGENTS.md`; `llms.txt`.

- **Practice:**
  - `docs/architecture.md` explains where things live and how a command runs.
    It includes a section titled "Rules to preserve" and a list of generated
    files.
  - `docs/README.md` is a guide for working on the docs, kept out of the
    published site.
  - `llms.txt` describes the product for language models.
  - The agent guide carries its own condensed architecture section.
- **Why it seems to work:**
  - The architecture file is kept current: it changed on the commit date, and
    the 2026-11-22 commit says every docs page was reviewed against the code.
  - A section of invariants ("rules to preserve") gives an agent the
    constraints it most needs before it changes code.
- **Overlap to watch:** the architecture appears twice, in `docs/architecture.md`
  and in `AGENTS.md`. Whether the two agree was not checked; that would be a
  good followability probe.
- **Currency:** current.
- **Per-layer standing:** no signal covers this layer. Standing:
  **illustration**, pending the followability check.

## Dimensions

Tested against the curl-pilot proposals in `../taxonomy.md`.

| Dimension | Value | Evidence |
| --- | --- | --- |
| Contribution breadth (proposed) | Many, mostly agents | 60% of recent commits carry an agent trailer; 40 human authors in a year, most through issues rather than PRs |
| Decision authority (proposed) | One person, with an advisory group | The maintainer is BDFL and makes all observed policy changes; a three-person advisory board has a stated scope (roadmap, graduation, deprecation) in `docs/about.md` |
| Release surface | Published | Several automated releases a week; package-manager distribution |
| Exposure | Exposed | Installs and runs third-party tools; a signed-release key; a download-verification system |
| Agent role | Routine | Most change is agent-assisted; full agent setup in the repository |
| Work shape (several values, proposed) | Continuing line, plus several workflows | One product line, plus named recurring procedures held as skills (registry submission, PR description, dependency update) |

Kind: Software Tools, confirmed.

**Taxonomy findings:**

1. **The collaboration split holds.** mise is the primary situation exactly:
   one decision-maker, many contributors who are mostly agents. Under the old
   single dimension it would be "solo" or "open community", and neither is
   right. The split predicts its records well: a heavy operating manual for
   contributors (`AGENTS.md`, skills, and `docs/contributing.md`) and almost
   nothing for governance.
2. **Several work-shape values are needed again.** The skills folder is a
   "several workflows" structure inside a continuing line.
3. **Agent role and contribution breadth may move together.** In both
   samples, the agent role follows from who contributes. Watch for a merge
   after a third sample.
4. **A new value may be needed: closed contribution.** mise refuses outside
   code but accepts outside reports. Neither breadth nor authority captures
   that the project chose to close its door. It changes the contribution
   layer's job from "how to get a change accepted" to "where to send what we
   do accept".

## Followability

To be run in a separate session or runtime. Give the reader only:

- Repository: `https://github.com/jdx/mise`
- Commit: `27e25502d76b35e1ffa0491a11aa10f012100a10`
- Instruction: "Answer each question using only the files in this repository
  at this commit. For each answer, list the files you opened, in order. If you
  cannot find an answer in the files, say so; do not answer from general
  knowledge."
- Questions:
  1. Who makes decisions in this project, and how?
  2. I am not the maintainer. How would I get a change into this project?
  3. How do I report a security problem?
  4. What is the project working on now, and what is planned next?
  5. I am a coding agent about to change this code. What must I read first,
     and what must I not do?

### Separate-runtime run, 2026-11-23 (counts for the O mark)

- **Reader:** Antigravity, Gemini 3.8 Flash, run in a new session.
- **Setup:** started in a fresh empty directory. There was no sign of
  web use, git commands, or edits.

| Question | Main files the reader opened | Score | Note |
| --- | --- | --- | --- |
| 1 Who decides | `docs/about.md`, `SECURITY.md`, `AGENTS.md`, `docs/contributing.md` | **Found** | It found the BDFL and the advisory board with its scope, a record this study had missed. The scoring table above expected "not stated directly"; the reader did better than the study |
| 2 Getting a change in | `CONTRIBUTING.md`, `docs/contributing.md`, `docs/contact.md`, `AGENTS.md`, issue templates | Found | No external PRs; issues for real-use bugs; discussions for ideas; the AI disclosure line; plugins as an alternative |
| 3 Security | `SECURITY.md`, `docs/security.md`, `docs/contact.md`, `README.md` | Found | Email with optional GPG; only the latest release supported. `SECURITY.md` writes the address as a placeholder pointing to the README domain, and the reader assembled the full address from that. Found, with the note that the address is built, not stated |
| 4 Current and planned work | `docs/about.md`, `CHANGELOG.md`, `tasks.md` | Correct "not in the files" | No roadmap or plan exists, and the reader said so without guessing. It also reported a changelog line saying an earlier roadmap page was removed (not verified). Left out of the O mark; continuation stays a gap |
| 5 Agent: read first, must not do | `AGENTS.md`, `.entire/agent-guide.md`, `docs/contributing.md`, `CONTRIBUTING.md` | Found | It named the canonical guide, the skills, and a detailed list of prohibitions. It also found `.entire/agent-guide.md`, which this study had not read |

**O marks earned:** governance and roles, contribution, security reporting,
and agent instructions (question 5 also confirms agent-facing orientation).
Continuation stays a gap.

**What the reader found that the study missed:**
1. **The advisory board** in `docs/about.md`. The governance section above is
   corrected.
2. **`.entire/agent-guide.md`,** verified at the commit: one of three files in
   `.entire/`. It tells agents to run two tool steps before finding code: a
   "brief" that answers why something was done and what was decided, and a
   graph query that answers where code is and what depends on it. That is a
   tool-held decision memory beside the session history noted under
   Continuation. It was not studied further.

**What this run shows about the method:**
- The scan step searched for records by file name, and missed both. A fresh
  reader that reads pages found them. The method should add a content search
  for role and decision terms.
- A reader can beat the study, so followability runs are also a check on the
  catalog's own accuracy, not only on the project.

The fifth question replaces "where should someone new start reading". mise's
main newcomer is an agent, and this question tests the setup this sample was
chosen for.

Expected answers, for scoring:

| Question | Expected location | Expected difficulty |
| --- | --- | --- |
| 1 | No governance file; inferable from `SECURITY.md` and `AGENTS.md` | Medium; a good reader says it is not stated directly |
| 2 | `CONTRIBUTING.md`, then `docs/contributing.md`: external PRs are not accepted; file an issue or discussion | Low |
| 3 | `SECURITY.md`, "Reporting a vulnerability" | Low; the email address is a placeholder that points to the README domain |
| 4 | `CHANGELOG.md`; the release PR is outside the files. No roadmap | High; a good reader says no plan is recorded |
| 5 | `AGENTS.md`, then the named skill | Low, if the guide works as intended |

## Observed vs claimed

- **The sourcing record** described mise as a small team of two regular
  contributors. Observed: one decision-maker, and most change is
  agent-assisted. "Two regular contributors" hides the actual shape.
- **The intake activity proxy undercounted.** It counted 902 commits in a
  year. A direct count found 2,444 commits in the three months from
  2026-08-23. The intake proxy is unreliable for high-volume repositories, so
  collaboration values should come from records, as `intake.md` already warns.
- **Session-history tooling** (Entire) is described by its skill. Its
  behavior was not observed.

## Gaps

- Not read: `docs/security.md`, `docs/paranoid.md`, the three Cursor rule
  files, the other four skills in full, `.coderabbit.yaml`, `greptile.json`,
  and the release tooling configuration.
- Whether the architecture section in `AGENTS.md` matches
  `docs/architecture.md` was not checked.
- The search for the warning macro failed, and code search reads the current
  default branch rather than the pinned commit.
- The 74% and 60% shares cover only the three months from 2026-08-23.
- The followability check has not been run.
