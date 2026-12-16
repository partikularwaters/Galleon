# Galleon

**Your project should explain itself.**

To the human directing it. To the coding agent working in it. To whoever picks it up next.

Galleon is a guide kit: four skills, companion guides, and a catalog of studied practices, kept as plain files a coding harness reads and follows. Galleon directs the work but executes none of it. The harness runs the model and its tools, while the project keeps the records, so swapping the provider or the harness leaves the project files standing.

## The problem: every new session starts behind

Coding agents can do real work on a project, but the project can still lose its working understanding between sessions. When the purpose lives in chat history and the rules live in one person's memory, every new session pays to reconstruct them, so the human becomes the recurring source of context: re-explaining what matters, what is settled, and what may change.

More capability does not fix that, because a testing skill or a plugin helps with a task while the project itself still needs an account of what it is and how it works. Without that account, each new session spends its first effort rebuilding understanding that should already belong to the project.

## The answer: the project files are the framework

Galleon guides a project toward its own contracts: where context belongs, who owns a decision, what a job may change, what counts as evidence, and how work continues between sessions. Those contracts live beside the work, in named files a human or an agent can inspect.

```text
Human:        find the work -> inspect its artifacts -> decide what proceeds
                                  |
                         Project-owned records
                                  |
Coding agent: find the owner -> read its contract -> do bounded work
```

The foundation is Interpretable Context Methodology (ICM) by Jake Van Clief and David McDermott: filesystem structure, local contracts, and readable handoffs can organize sequential, human-reviewed agent work.

| Without project-owned records           | With them                                |
| --------------------------------------- | ---------------------------------------- |
| Rules live in chat history and memory   | Rules live in named project files        |
| Each session re-asks the same questions | A fresh session reads its way in         |
| The human relaunches context every time | The human reviews decisions and evidence |
| Agent output is hard to check later     | Every gate leaves an inspectable file    |

## Capability is not direction

Models today are capable because they learned from enormous amounts of real code and real projects, and that training is also what makes their answers sound trustworthy even when the answer is a guess. Ask one for directions and you get a prediction. Some predictions are excellent, some are poor, some are slop, and the model presents both with the same confidence. Galleon puts human expertise and craft first and uses the model to apply them.

That expertise lives in the catalog. Its practices come from projects that shipped and maintained real systems, and each one was read at a pinned commit with the marks showing the evidence behind it. When structure faces a gap, it asks the model to find which studied practice fits this project's size, risks, and work shape, and to show the fit so you can judge it yourself. The model still reads, drafts, and checks, but the direction comes from people who did the work before you, in options you can inspect.

| Asking the model for directions                     | Guiding the model with studied practice              |
| --------------------------------------------------- | ---------------------------------------------------- |
| Direction comes from training patterns              | Direction comes from projects read at pinned commits |
| Quality varies and hides its variance               | Marks, limits, and counter-examples show the support |
| Generic advice tends to import someone else's shape | Options are filtered by this project's dimensions    |
| Nothing remains to revisit after the session        | The accepted option is copied in as a project record |

## How work runs: propose, approve, build, check

Galleon work moves gate by gate, because each step is judged against the artifact the previous step produced. Structure proposes a shape and stops. Scaffold then builds only the approved plan. And audit checks the work against that plan before recording a verdict. The user accepts or sends work back at every gate, since passing checks supply evidence while acceptance remains a separate human decision.

```text
galleon-structure            galleon-scaffold             galleon-audit
reads the project     ->     builds only the       ->     checks the work
proposes the shape           approved write set          against the plan
        |                            |                           |
   your approval                 your approval              your verdict:
                                                              accept / send back

galleon-catalog: called on demand by any of the three when a gap is named.
```

| Skill                 | One job                                                                                        | Gate it stops at                     |
| --------------------- | ---------------------------------------------------------------------------------------------- | ------------------------------------ |
| `galleon-structure` | Find the project's conventions, name its unsettled gaps, propose the smallest justified shape  | Shape approval                       |
| `galleon-scaffold`  | Build only the approved plan, run project checks, record verified state                        | Plan approval, then handoff to audit |
| `galleon-audit`     | Check the work clause by clause, verify custom checks before trusting them, record the verdict | Accept or send back                  |
| `galleon-catalog`   | Return fitting studied options for a named gap, or name the existing contract that covers it   | The user's choice among options      |

Structure starts from the project's own evidence. It reads the conventions file or its equivalent first, then the authority and routing files, then a names-only listing if neither exists. It never needs to read the whole repository to learn how the project names and owns things. Existing project contracts win where they already cover a job. Where none cover it, structure proposes the smallest shape that fits the project's terms, conventions, and patterns, and labels it a proposal until the user approves.

## Choose studied paths, not habits

Repeated project questions have studied answers. The catalog holds them across eight layers (governance and roles, decisions, contribution, release and change, security reporting, orientation, continuation, and agent instructions), drawn from 57 projects read at pinned commits. Each entry carries marks showing why a practice counts as authority, illustration, or counter-example.

Options come in two labeled kinds: one is evidence-based and the other is a Galleon preference. Observed practice comes from real projects, while a Galleon recommendation offers one refined path per gap beside those options for the user to choose among. A recommendation is proposed only when the gap is named and no project contract already covers it. What the user accepts is copied into the project and becomes its own record, so the work continues without the skill installed.

The catalog ships as a pinned snapshot with a hash per entry. A live check against the catalog home happens only when declared and approved. Offline, freshness is marked unknown. When a newer catalog release exists, a declared live check probes the upstream snapshot first and fetches only the changed entries, with hashes verified before use. Adding studies within the existing layers needs no skill change, so the catalog can keep growing between releases.

## Work survives between sessions

Continuity is a file updated as a side effect of finishing work. One screen is enough:

```text
Last true: 2026-12-10, commit abc1234

Done (checked)   - 2026-12-10 Added export guard; checked: tests pass.
Open             - Windows path check fails on network drives. Owner: maintainer.
Next             - Add a network-drive case to the guard tests.
Planned          - Ship 1.2 with the guard. Check by: 2027-01-15.
```

Done lines name the check that verified them. Planned lines carry a check-by date, so stale plans stay visible. The staleness rule belongs to the project: write one in the agent guide, or leave it blank and let readers flag an old stamp. Decisions live in registers by kind, so deprecations, removals, and graduations each get a home a reader can check. Release history lives in release notes, and the state record links to both instead of copying them.

## A small project, shaped

```text
project/
  AGENTS.md             working agreement and routing
  memory/
    CONTEXT.md          how state is recorded and recovered
    state.md            done, open, next, planned
  docs/
    decisions/
      deprecations.md   per-kind decision register
  work/                 one folder per non-trivial change, when work starts
  src/                  native application code
  tests/                native tests
```

This tree is one worked example. Existing homes stay authoritative where they already work. Structure proposes the smallest arrangement the job earns, and the user approves it before anything is created.

## Deterministic helpers, when checks must be mechanical

Skills carry the judgement calls, while mechanical checks belong to scripts and project tests, because a check that must always hold should not depend on a model remembering it. Four optional, dependency-free helpers (Python 3, with Node.js 22+ fallbacks) cover the checks projects reach for most. A fifth, the write-set guard, is Python-only today:

| Helper            | Home      | What it checks                                   |
| ----------------- | --------- | ------------------------------------------------ |
| Token estimator   | structure | Approximate reading cost of named files          |
| Collision preview | scaffold  | Whether proposed sibling names are already taken |
| File inventory    | audit     | Which selected files changed, by SHA-256         |
| Link checker      | audit     | Whether named local Markdown targets exist       |
| Write-set guard   | scaffold  | Whether changed paths stayed inside the write set recorded before the work |

Helpers report evidence, but they approve nothing, so acceptance still comes from the audit verdict and your decision. The write-set guard record is self-attested, because the builder records the approved set before the work, so a passing guard check proves consistency with the record only. Audit cross-checks the record approved set, the baseline exclusions, and the changed paths inside the set against the accepted plan exact write set before the verdict relies on the guard result. Custom checks beyond these follow the guide owned by `galleon-audit`, which means the script and its output save with the work and print their evidence for anyone to inspect. The audit re-runs each script and runs a negative check before anyone trusts it, and a check that cannot run is recorded as UNKNOWN with the exact command and reason.

## Evidence and limits

The four-skill edition completed an end-to-end chain proof in December 2026 on a disposable project. Structure proposed a shape but did not invoke the catalog; the operator caught that omission, a separate catalog lookup supplied amendments, scaffold built exactly the approved write set, and an independent audit passed every clause. You gated live at all three approvals.

The proof covers one synthetic project and one run, so read it as a strong signal rather than proof for every project. Its first audit pass ran at a weaker separation tier (same model, fresh session for builder and checker), and a rerun on a different model passed at the stronger tier. Free endpoints froze repeatedly during the proof because free allowances ran out, which is why long sessions now get a one-line probe first. Earlier editions recorded automated tests, helper parity results, and three CLI continuation trials, and those results qualify the helper scripts (which moved unchanged into this edition) without qualifying the new skills as bootstrap evidence. An independent unfamiliar-reader trial against the shipped kit is still pending, and detail and limits live in [Verification and limits](docs/verification.md).

## Start using Galleon

Clone or download this repository. Then ask your coding agent:

```text
Read docs/getting-started.md. Preview installing Galleon's four skills in this
project's supported skill directory. Stop on existing names, do not replace them.
After installation, show what was installed and how to start a fresh session
that can discover it.
```

Then give it one real job. Structure will propose, you will approve or send back, scaffold will build only what was approved, and audit will check the result before you accept it.

Installation is manual or agent-assisted today; there is no one-command installer. [Getting started](docs/getting-started.md) covers names, collisions, and first use. [Forms and guidance](docs/resources.md) maps each need to its owning skill and companion files.

## Why "Galleon"

Galleon grew out of Banka, named for a small boat. The new name keeps the family but changes what the vessel stands for. In Galleon, the ship is the project itself. Its purpose, decisions, boundaries, and current state are the cargo. People and coding agents are the crew, and they change from session to session. What matters is that the project carries its own understanding through those changes, so whoever comes aboard next inherits a project, not a transcript.

The name is not about size, because Galleon starts from the smallest structure that works and adds only what real work earns. The nautical language stops at the name: the skills and records use plain words, so human and agent read the same thing.

*Let tools evolve. Keep the project intelligible.*

Original work is [MIT licensed](LICENSE). ICM is the conceptual precedent, not a claim of universal runtime compatibility. No version tag or release archive has been published for this edition.
