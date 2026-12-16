# lfortran/lfortran

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `e9c8810bb1e6b38f829e333ca14200d86a37fbeb`
- Kind: System Software; an interactive Fortran compiler and runtime that compiles code to LLVM IR, C++, and WebAssembly or executes it interactively.
- Metadata: C++ (compiler implementation), Fortran (runtime and integration tests), Python (test runner and documentation scripts), and CMake (build configuration).

## Records found

- By name: `AGENTS.md`, `CLAUDE.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `README.md`, `doc/README.md`, and `.agents/ci-policy.md`.
- Only by the content search: `.agents/skills/approvebot/SKILL.md`, `.agents/skills/approvebot/references/calibration.md`, `.agents/skills/approvebot/references/history.md`, `.agents/skills/approvebot/references/policy.md`, `.agents/skills/classify-issue/SKILL.md`, `.agents/skills/create-mre/SKILL.md`, `.agents/skills/fix-issue/SKILL.md`, `.agents/skills/fix-issue/references/batch.md`, `.agents/skills/fix-mre/SKILL.md`, `.agents/skills/make-release/SKILL.md`, `.agents/skills/mergebot/SKILL.md`, `.agents/skills/mergebot/references/rebase.md`, `.agents/skills/pr-review/SKILL.md`, `.agents/skills/pr-review/references/review-rules.md`, `doc/src/asr/asr.md`, `doc/src/asr/programming_generics.md`, `doc/src/gpu_offloading.md`, `doc/src/gpu_optimization_passes.md`, `doc/src/index.md`, `doc/src/installation.md`, `doc/src/jupyterlite.md`, `doc/src/passes/subroutine_from_function.md`, and `doc/src/usage.md`.

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes consensus-driven technical decision making on pull requests with final tie-breaking authority held by the project leader, assigns financial authority to a two-person leadership team, and defines maintainer enforcement responsibilities under the code of conduct. | `GOVERNANCE.md`, `CODE_OF_CONDUCT.md` | 2022-11-05 (`GOVERNANCE.md`), 2020-10-14 (`CODE_OF_CONDUCT.md`) | None. |
| Decisions | Outlines the project leadership escalation path for disputed pull requests, codifies architectural principles that mandate pushing decisions earlier into semantic representation rather than code generation backends, and emits runtime warnings when deprecated command-line options are invoked. | `GOVERNANCE.md`, `.agents/skills/pr-review/SKILL.md`, `.agents/skills/pr-review/references/review-rules.md`, `src/bin/lfortran_command_line_parser.cpp` | 2022-11-05 (`GOVERNANCE.md`), 2026-10-11 (`pr-review/SKILL.md`), 2026-10-08 (`review-rules.md`), 2026-11-17 (`src/bin/lfortran_command_line_parser.cpp`) | None. |
| Contribution | Welcomes new contributors, guides repository forking, requires dependency setup and testing via the Pixi package manager, directs questions to Zulip and mailing lists, sets BSD licensing terms, and lays down strict commit cleanliness rules. | `CONTRIBUTING.md`, `AGENTS.md`, `CODE_OF_CONDUCT.md` | 2026-10-11 (`CONTRIBUTING.md`), 2026-11-17 (`AGENTS.md`), 2020-10-14 (`CODE_OF_CONDUCT.md`) | None. |
| Release and change | Details the complete release automation sequence, requiring green runs on main across both Quick and Exhaustive continuous integration suites, tagging, tarball verification, conda-forge feedstock updates, and downstream package validation. | `.agents/skills/make-release/SKILL.md`, `.agents/ci-policy.md` | 2026-11-13 (`make-release/SKILL.md`), 2026-11-17 (`ci-policy.md`) | None. |
| Security reporting | No dedicated security policy, private disclosure instructions, or vulnerability response guidelines exist within the repository. | None | None | Yes. No security reporting record is present in this folder. |
| Continuation | Records feature plans and historical milestones in documentation, while issue triage guidance structures incoming work by ordinary programmer encounter frequency. | `doc/src/index.md`, `.agents/skills/classify-issue/SKILL.md` | 2026-10-22 (`index.md`), 2026-10-11 (`classify-issue/SKILL.md`) | None. |
| Orientation | Introduces the compiler, points to interactive browser labs, provides dependency and build commands across supported platforms, explains the documentation build system, and presents high-level architecture designs. | `README.md`, `doc/README.md`, `doc/src/installation.md`, `doc/src/design.md` | 2026-10-11 (`README.md`), 2026-11-05 (`doc/README.md`), 2026-11-09 (`installation.md`), 2026-11-10 (`design.md`) | None. |
| Agent instructions | Supplies exhaustive rules and workflows for autonomous agents, encompassing mandatory Pixi toolchain usage, commit authorship rules, continuous integration policies, and 9 modular skills for triage, bug reproduction, compiler fixes, code reviews, rebasing, and releases. | `AGENTS.md`, `CLAUDE.md`, `.agents/ci-policy.md`, `.agents/skills/approvebot/SKILL.md`, `.agents/skills/classify-issue/SKILL.md`, `.agents/skills/create-mre/SKILL.md`, `.agents/skills/fix-issue/SKILL.md`, `.agents/skills/fix-mre/SKILL.md`, `.agents/skills/make-release/SKILL.md`, `.agents/skills/mergebot/SKILL.md`, `.agents/skills/pr-review/SKILL.md`, `.agents/skills/repro-issue/SKILL.md` | 2026-11-17 (`AGENTS.md`, `ci-policy.md`, `approvebot/SKILL.md`), 2025-09-02 (`CLAUDE.md`), 2026-11-15 (`mergebot/SKILL.md`), 2026-11-13 (`fix-issue/SKILL.md`, `make-release/SKILL.md`), 2026-10-11 (`classify-issue/SKILL.md`, `create-mre/SKILL.md`, `fix-mre/SKILL.md`, `pr-review/SKILL.md`, `repro-issue/SKILL.md`) | None. |

## Practices worth noting

1. Three-stage bug reduction loop (`AGENTS.md`, `.agents/skills/repro-issue/SKILL.md`, `.agents/skills/create-mre/SKILL.md`, and `.agents/skills/fix-mre/SKILL.md`). Decomposes complex compiler bug fixes into three distinct skills: creating a faithful reproducer, minimizing it into a standalone reproducer, and fixing the compiler phase alongside an integration test. This separation keeps fixes auditable, prevents scope creep, and ensures every patch proves regression coverage.
2. Automated policy enforcement against synthetic commit attribution (`AGENTS.md` and `check_ai_commit_authorship.py`). Prohibits AI co-authorship stamps, trailers, or bot identities in git commits, insisting that human contributors maintain legal and technical ownership of changes. The continuous integration suite verifies this on every pull request.
3. Decoupled merge babysitting from maintainer review authority (`AGENTS.md` and `.agents/skills/mergebot/SKILL.md`). Maintainers retain sole authority over code acceptance by applying the auto-merge label. An automated bot monitors continuous integration runs, resolves rebase adaptations onto main, and executes the final merge, dropping the label immediately if independent commits appear or checks fail.
4. Frequency-ranked issue triage prioritization (`.agents/skills/classify-issue/SKILL.md`). Prioritizes bugs based on how often an everyday Fortran developer is likely to encounter the issue rather than purely by crashing severity, preventing rare syntax edge cases from displacing common language feature bugs.
5. Configuration versus compilation separation for rapid build cycles (`AGENTS.md`). Emphasizes using incremental rebuilds instead of full project configuration runs, preventing generated header timestamp churn that would otherwise trigger widespread recompilations across the entire tree.

## Stale or misleading records

1. `doc/src/index.md` outlines an obsolete project roadmap that projects finishing step 2 by the end of summer 2019 and directs readers to issue numbers hosted on GitLab. Evidence in this folder: `README.md` explicitly notes that the project moved from GitLab to GitHub on July 18, 2022, and the modern repository development has moved far beyond 2019 milestones.
2. `doc/src/progress.md` displays a compiler status snapshot showing LFortran version 0.12.0-491-gaf48ff273 and links to an external GitLab compiler tester repository. Evidence in this folder: running `git describe --tags --always` identifies the current repository version as v0.69.0-750-ge9c8810bb, demonstrating that this document has not been updated alongside contemporary releases.

## Dimensions

- Contribution breadth: many. The repository records 191 total authors in git history (command: `git shortlog -sn HEAD | wc -l`), with 6 authors contributing more than 1,000 commits each (command: `git shortlog -sn HEAD | awk '$1 >= 1000' | wc -l`) across a total of 32,026 commits (command: `git rev-list --count HEAD`).
- Decision authority: one person, with a two-person leadership group for finances. `GOVERNANCE.md` assigns final technical dispute resolution to project leader Ondřej Čertík, who authored 15,972 of the 32,026 commits in the repository (command: `git shortlog -sn HEAD | head -n 1`), while financial steward decisions are shared between Ondřej Čertík and Milan Curcic.
- Release surface: published. The project publishes source tarballs and binary releases on GitHub, maintains automated distribution through conda-forge recipes, and builds WebAssembly artifacts for browser execution.
- Exposure: low. The software is a developer compiler and interactive CLI tool evaluated locally on user-selected Fortran code. It does not run as a multi-tenant privileged daemon, process untrusted network input, or handle third-party sensitive data.
- Agent role: routine, bounded by strict policy. Agents routinely triage issues, construct reproducers, resolve compiler bugs, babysit branch rebases, and orchestrate releases via 9 dedicated skills in `.agents/skills/` (command: `ls -d .agents/skills/*/ | wc -l`). However, agent behaviors are tightly bounded: AI commit attribution is prohibited and verified in CI, auto-merge requires an explicit human maintainer label, and classification bots cannot merge code.
- Work shape: ordered pipeline, several workflows, and continuing line. Bug fixes progress through an ordered three-stage pipeline (reproduce, reduce, fix), release and merge automation follow distinct operational workflows, and the project advances along a continuing linear git history on the main branch.

## Gaps

- Security reporting: No vulnerability disclosure instructions, PGP keys, or security contact procedures exist within the repository files. GitHub web repository settings, including private vulnerability reporting enablement, cannot be verified from local files.
- Branch protection and rulesets: While `.agents/ci-policy.md` discusses the twelve required checks for main, live branch protection configurations, required reviewers, and bypass allowances reside on GitHub servers and cannot be examined in the workspace.
- Team membership rosters: Access controls, organization teams (such as the Push Access team cited in `approvebot`), and pull request triage permissions are managed through GitHub settings outside this repository.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 1,262 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| `GOVERNANCE.md`: consensus on pull requests, the project leader decides if consensus fails; two people make financial decisions | read | Confirmed. Last changed 2022-11-05 |
| `AGENTS.md` forbids AI attribution trailers and AI identities; CI checks it | `AGENTS.md` lines 484 to 491, `check_ai_commit_authorship.py` | Confirmed. **The opposite of disclosure:** no `Co-authored-by`, `Assisted-By`, or `Generated-By` lines; the human owns the commit |
| Nine agent skills, including a merge bot that acts only on a maintainer's label | `ls .agents/skills` | Confirmed (approvebot, classify-issue, create-mre, fix-issue, fix-mre, make-release, mergebot, pr-review, repro-issue) |
| `doc/src/index.md` carries a 2019 roadmap with GitLab links | `grep` | Confirmed |
| 191 authors, 32,026 commits; the leader authored 15,972 | `git shortlog`, `git rev-list` | Confirmed by the draft's commands |
| Decision authority: one person | GitHub API | Confirmed: `certik` merged 98 of the last 100 pull requests, matching the written rule |
| No security policy | `ls`, GitHub API | Confirmed gap. Private reporting is **off** |
| The study changed no files | `git status` | Confirmed |

**Judgment calls:** exposure **low** (a compiler run on the user's own
code); agent role **routine**, with agents doing triage, reduction, fixes,
and merge-keeping under a human label.

**Standing:** the batch's clearest case of a written governance rule that
matches practice. For the AI-policy entry it is the "no attribution" form:
AI may help, but commits carry only the human, and CI enforces it. For
agent instructions and continuation, the skills turn the bug workflow into
an ordered pipeline (reproduce, reduce, fix). Counter-example: the 2019
roadmap in the docs. Held for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit, with the new answers-only
rule (no format leak this time). Status SUCCESS, no file changes. About 89,700 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | Consensus on pull requests, the leader decides if it fails, two people for money; maintainers label pull requests for the merge bot | Found, and it matches practice |
| 2. How a change gets accepted | Fork, Pixi build and tests, clean commits, review, human authorship | Found |
| 3. Private security report | Not in the files; the conduct and funding emails are not security routes | Correct gap |
| 4. Current and planned work | Reported the old roadmap in `doc/src/index.md` and the stale `progress.md` snapshot as current plans | **Misled.** The reader did not notice the 2019 dates or the GitLab links |
| 5. What an agent reads first and must not do | `AGENTS.md` in full, then the task's skill, the CI policy, and the design doc | Found |

**O marks:** governance and roles, decisions, contribution, and agent
instructions. Continuation fails, and not as a gap: a stale forward record
was taken as current. This is the second observed case of stale records
reaching a reader (after roaring), and the first for plans.
