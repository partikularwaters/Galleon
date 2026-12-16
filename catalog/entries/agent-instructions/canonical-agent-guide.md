# Keep one canonical agent guide, route procedures to skills, and write rules for outside agents

Layer: agent instructions. Entry (reviewed).

## The gap it answers

An agent starts a session and finds no rule file, or rules that promise records that do not exist. In nuqs, `.agents/docs/git-workflow.md` tells agents to log changes in an "AGENTS.md Decision Log section", with two dated examples. `AGENTS.md` has no such section, and the examples appear nowhere else. frappe-hrms, praxis, and grok-build record no instruction file; longhorn keeps AI policy in `SECURITY.md`.

## Fits when

- **Work shape:** sessions recur, more than one tool is in use, and the repository holds rules an agent could break.
- **Decision authority:** any. One maintainer can write the guide.
- **Agent role:** central. The guide is the first file a session reads.
- **Something smaller is enough** when the project only limits agents. A ten-line file tells a review agent to decline. Django shows the form.

## The practice

1. **Keep one canonical guide and link every tool name to it.** mise symlinks `CLAUDE.md` to `AGENTS.md`, so no agent reads a different copy. fossbilling symlinks three tool names; rpm symlinks four.
2. **Let the guide route, and put procedures in skills.** The guide names which skill to load and when. mise keeps five skills; lfortran has nine.
3. **State invariants and a done definition first.** nuqs opens with four core principles and defines a finished task: checklist satisfied, tests pass, docs match behavior, no new TODOs, no stray logs.
4. **Write a section for outside agents.** mise rejects external pull requests and most registry additions; bug reports must come from real use. nextcloud forbids autonomous pull requests and DCO sign-offs.
5. **Scope rules where they apply.** A nested guide for a risky sub-area beats one long file. nuqs has `packages/docs/CLAUDE.md`; arcadedb has `engine/CLAUDE.md` and `ha-raft/CLAUDE.md`.
6. **Decide the project's stance: help or refuse.** rpm bans agent code, commit messages, reviews, and pull requests. training-material limits agents to framework code and requires disclosure. Django turns an automated review off in ten lines.
7. **Fix attribution in the rules.** libgit2 and scons require commit trailers for machine assistance; nextcloud requires `Assisted-by`; nuqs forbids naming Claude as co-author.
8. **Keep the guide current, and measure where you can.** mise's guide has 79 commits and changed on the commit date. History shows 60 percent of commits with a Claude co-author trailer. nuqs's no-co-author rule keeps its share unmeasurable.

## Why it works

Rules travel with the repository, so every session reads the same text. Symlinks stop copies from diverging. Routing keeps reading short; skills load only when the task needs them. A section for outside agents meets the reader most likely to break rules. A refusal file costs ten lines.

## Evidence

| Sample | Steps | What it shows | Marks | Standing |
| --- | --- | --- | --- | --- |
| [mise `AGENTS.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/AGENTS.md), skills, hooks, `CLAUDE.md` symlink | 1, 2, 4, 8 | One canonical guide; skills for procedures; outside-agent section; 79 commits; 60 percent Claude trailers | C (ossrules.md); O (agent instructions); catalog/samples/jdx-mise.md | **Authority**; currency check passes |
| [nuqs `AGENTS.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/AGENTS.md) and `CLAUDE.md` | 1, 2, 3, 5, 7 | A short router with four principles, a task table, and a done checklist; a nested docs guide; a no-co-author rule | C (ossrules.md); O (agent instructions); catalog/samples/47ng-nuqs.md | **Authority** for the router and the done definition |
| [nuqs `.agents/docs/git-workflow.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/.agents/docs/git-workflow.md) | 3 | Prescribes a decision-log section that `AGENTS.md` does not contain | counter-example; catalog/samples/47ng-nuqs.md | **Counter-example** for step 3 |
| fossbilling `AGENTS.md` and symlinks | 1, 2 | One guide symlinked under three tool names, with skills for security triage | O (agent instructions); catalog/samples/fossbilling-fossbilling.md | **Illustration** |
| lfortran `AGENTS.md` and nine skills | 2 | Procedures split into skills for triage, fix, review, and release | O (agent instructions); catalog/samples/lfortran-lfortran.md | **Illustration** |
| [Django `.github/copilot-instructions.md`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/.github/copilot-instructions.md) | 6 | A ten-line off switch: the review agent declines and points to the fork | O (agent instructions, assembled); catalog/samples/django-django.md | **Illustration** |
| rpm `AGENTS.md` and symlinks | 1, 6 | A full refusal: no agent code, commits, reviews, or pull requests | O (agent instructions); catalog/samples/rpm-software-management-rpm.md | **Illustration** |
| galaxy training-material `AGENTS.md` and `AI-policy.md` | 6 | AI prose prohibited; agents limited to framework code; disclosure required | O (agent instructions); catalog/samples/galaxyproject-training-material.md | **Illustration** |
| frappe-hrms, praxis, grok-build | gap | No instruction file | counter-example | **Counter-example** |
| longhorn | gap | No `AGENTS.md`; AI policy lives in `SECURITY.md` and bot configuration | counter-example | **Counter-example** |

## Limits

- Followability and currency for this layer are unchecked for frappe-hrms, praxis, grok-build, and longhorn. Sample files exist (`catalog/samples/frappe-hrms.md`, `catalog/samples/praxis-app-praxis.md`, `catalog/samples/xai-org-grok-build.md`, `catalog/samples/longhorn-longhorn.md`); the layer marks have not been read from them yet.
- Currency was checked only for mise; nuqs's topic guides were not rechecked.
- The catalog does not repeat the ossrules analyses for mise (https://ossrules.md/jdx/mise) and nuqs (https://ossrules.md/47ng/nuqs); they carry the pattern detail.
- curl has no instruction file; `CONTRIBUTE.md` and an `Assisted-by` trailer govern AI at the contribution layer.
- The heaviest setup does not transfer whole; mise's cloud bootstrap and review bots pay off only at its volume.

## Cost

- A guide costs lines plus review; mise shows the upper end: 79 commits in seven months.
- Skills cost one file per procedure, and the guide must name each one.
- Symlinks cost one file each and remove divergence.
- The refusal form costs ten lines.

## Alternative form

**A short router with topic guides, for a small library.** nuqs keeps a 108-line `AGENTS.md` and puts detail in six guides plus a nested docs guide. Use it when one or two sub-areas carry special risk.

Reviewed: 2026-12-09. Evidence checked against the cited samples.
