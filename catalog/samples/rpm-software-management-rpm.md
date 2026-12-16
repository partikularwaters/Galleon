# rpm-software-management/rpm

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `4c609d887e076bf6b34d0a361e9996a7ee1c5f64`
- Kind: System Software; core Linux package management utility, build engine, and underlying shared libraries.
- Metadata: C, C++

## Records found

- By name: `.github/CODEOWNERS`, `.github/copilot-instructions.md` (symlink to `AGENTS.md`), `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `AGENTS.md`, `CLAUDE.md` (symlink to `AGENTS.md`), `CODING_STYLE.md`, `CONTRIBUTING.md`, `CREDITS`, `docs/README.md`, `GEMINI.md` (symlink to `AGENTS.md`), `INSTALL`, `README`, `tests/pinned/README`, `tests/README.md`
- Only by the content search: `docs/manual/about.md`, `docs/manual/plugins.md`, `docs/manual/tags.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Designates the GitHub team as universal code owner for review, references collective maintainers handling pull requests, notes that translation review is delegated to Fedora Weblate, and credits historical founders. | `.github/CODEOWNERS`, `CONTRIBUTING.md`, `CREDITS`, `README` | 2024-09-20 (`.github/CODEOWNERS`), 2026-09-27 (`CONTRIBUTING.md`), 2021-03-18 (`CREDITS`), 2023-10-31 (`README`) | Yes; no formal governance charter, election model, steering committee, or maintainer onboarding documentation exists in the repository. |
| Decisions | Routes new design proposals to GitHub Discussions to maintain a top-post design outline until solidifying into an issue, sets criteria for general-purpose features over narrow use cases, and documents that downstream distribution policies override upstream defaults. | `.github/ISSUE_TEMPLATE/feature_request.md`, `CONTRIBUTING.md`, `docs/manual/about.md` | 2024-01-09 (`.github/ISSUE_TEMPLATE/feature_request.md`), 2026-09-27 (`CONTRIBUTING.md`), 2025-10-30 (`docs/manual/about.md`) | Yes; there is no architecture decision record (ADR) directory or log of accepted proposals. |
| Contribution | Defines submission requirements including human-only authorship, real-name git commits matching CREDITS format, atomic PRs, mandatory test coverage, man-page documentation via scdoc templates, local CI verification via container test harness, and strict C/C++ style rules. | `CONTRIBUTING.md`, `CODING_STYLE.md`, `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md` | 2026-09-27 (`CONTRIBUTING.md`), 2026-08-09 (`CODING_STYLE.md`), 2024-01-22 (`.github/ISSUE_TEMPLATE/bug_report.md`), 2024-01-09 (`.github/ISSUE_TEMPLATE/feature_request.md`) | No |
| Release and change | Automates source tarball generation, checksum computation, and artifact attachment to published GitHub releases via container builds; explains Doxygen tarball inclusion; and documents release-pinned test digest updates. | `.github/workflows/artifact.yml`, `docs/README.md`, `tests/pinned/README` | 2026-08-31 (`.github/workflows/artifact.yml`), 2025-09-03 (`docs/README.md`), 2024-02-09 (`tests/pinned/README`) | Yes; no written release guide, release checklist, or branch management documentation is present in the repository, and there is no in-tree NEWS or CHANGELOG file. |
| Security reporting | References security considerations in cryptographic library selection, warns against deprecated OpenPGP parsers, and notes security integrity in contributor policies, but provides no dedicated vulnerability disclosure instructions. | `CONTRIBUTING.md`, `INSTALL` | 2026-09-27 (`CONTRIBUTING.md`), 2026-08-31 (`INSTALL`) | Yes; no `SECURITY.md`, reporting email address, security advisory process, or PGP reporting key is documented in the repository. |
| Continuation | Records deprecated package tags ignored by the engine, programs removal milestones for deprecated Lua APIs, and notes that reference documentation remains incomplete while features are documented incrementally. | `docs/manual/tags.md`, `rpmio/rpmlua.cc`, `docs/manual/about.md` | 2026-08-26 (`docs/manual/tags.md`), 2026-07-20 (`rpmio/rpmlua.cc`), 2025-10-30 (`docs/manual/about.md`) | Yes; no forward-looking roadmap file or milestone tracker is tracked in the repository tree. |
| Orientation | Introduces the package manager, outlines project documentation layout across websites, man pages, and GitHub Pages, provides detailed build and dependency configuration steps, and explains containerized test execution. | `README`, `INSTALL`, `docs/README.md`, `tests/README.md` | 2023-10-31 (`README`), 2026-08-31 (`INSTALL`), 2025-09-03 (`docs/README.md`), 2026-08-31 (`tests/README.md`) | No |
| Agent instructions | Prohibits AI coding agents from generating or editing code, composing commit messages, writing pull request descriptions, replying to reviews, or opening pull requests and issues, directing agents to inform users that human authorship is required. | `AGENTS.md` (and symlinks `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`) | 2026-09-27 (`AGENTS.md`) | No |

## Practices worth noting

- Programmatic deprecation with removal enforcement (`rpmio/rpmlua.cc`, `rpmio/lposix.cc`): the runtime checks package target versions against explicit introduction (`4.20.0`) and removal (`5.99.0`) versions, issuing non-fatal warnings before hard-failing in the removal release.
- Pinned digest regression testing (`tests/pinned/README`): test outputs that vary by version or timestamp metadata are tracked in git-staged digest files, and updating them requires running a dedicated build target (`make pinned`) so that changes to binary packaging outputs must be consciously reviewed during version bumps.
- Single-source agent policy via symlinks (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`): a single policy file is symlinked across tool-specific discovery paths, ensuring consistent instructions across different agent frameworks without duplicating maintenance text.
- Mandatory pre-submission local CI via containerization (`CONTRIBUTING.md`, `tests/README.md`): to protect maintainer review bandwidth, contributors must run containerized CI passes locally (`make ci`) using Podman before pull requests are considered ready for review.
- Discussion-first feature gate (`.github/ISSUE_TEMPLATE/feature_request.md`): raw feature requests are diverted to GitHub Discussions, requiring authors to maintain an evolving design summary in the original post until a viable design is ready to become an implementation issue.

## Stale or misleading records

- `CONTRIBUTING.md`: contains an unresolved phrasing placeholder in the submission guidelines (`they (should/should not) be submitted separately`).
- `CREDITS`: claims to list individuals who contributed code, documentation, and tests, but the file has not been updated since 2021-03-18 (`git log -1 --format=%cs -- CREDITS`), omitting regular contributors who authored dozens of commits across 2025 and 2026 (for example, Petr Viktorin, Jakub Jelen, Daan De Meyer, and Karolina Surma). It also contains a duplicate entry for Ruediger Oertel on lines 157 and 161 (`grep -n "Ruediger Oertel" CREDITS`).
- `docs/manual/plugins.md`: states that the documented plugin hook structure represents the hooks available as of RPM 4.12.0, even though the current project version defined in `CMakeLists.txt` is 6.1.90.

## Dimensions

- Contribution breadth: many. Over the repository history, 347 distinct author names appear in git commits (`git log --format="%aN" | sort -u | wc -l`), 225 contributor names are listed in the CREDITS file (`grep -v "^[A-Z#]" CREDITS | grep -v "^$" | wc -l`), and 61 distinct authors have contributed commits since 2025-01-01 (`git shortlog -sn --no-merges --since="2025-01-01" | wc -l`).
- Decision authority: a small group. Code ownership is assigned universally to `@rpm-software-management/rpm-team` (`.github/CODEOWNERS`). A small core group of maintainers commits the majority of changes: out of 18,051 total commits (`git rev-list --count HEAD`), Panu Matilainen accounts for 8,486 commits, Jeff Johnson for 3,145 commits, and Erik Troan for 1,612 commits (`git shortlog -sn --no-merges HEAD | head -n 3`). Out of 683 non-merge commits since 2025-01-01 (`git rev-list --count --no-merges --since="2025-01-01" HEAD`), three maintainers contributed 586 commits: Panu Matilainen with 398 commits, Michal Domonkos with 151 commits, and Florian Festi with 37 commits (`git shortlog -sn --no-merges --since="2025-01-01" | head -n 3`).
- Release surface: published. Releases are distributed as signed source tarballs (`.tar.bz2`) with checksum files attached via GitHub Actions (`.github/workflows/artifact.yml`), supplying shared libraries (`librpm`, `librpmio`, `librpmbuild`, `librpmsign`), header files (`include/rpm/*.h`), and binaries to operating system distributions.
- Exposure: exposed. RPM executes with root privileges to install, update, and erase packages on operating systems. It parses untrusted network-retrieved package archives, validates cryptographic signatures, unpacks file systems, and runs scriptlets during transaction processing. Recent commits address vulnerability handling directly (for example, commit `4c609d887` fixing spec command injection, and commit `1b48b8c4e` adding a test for CVE-2026-95521).
- Agent role: restricted by policy. `AGENTS.md` and `CONTRIBUTING.md` forbid AI tools from writing or altering code, writing commit messages, composing pull request text, or opening discussions and issues, requiring all contributions to be authored and accounted for by humans.
- Work shape: continuing line. Development progresses along a continuous main branch (`master`) over 18,051 commits (`git rev-list --count HEAD`), with feature branches integrated through atomic pull requests and changes pinned to release milestones in `tests/pinned/`.

## Gaps

- GitHub repository settings: branch protection rules on `master`, required status checks, required approval counts, and whether GitHub Private Vulnerability Reporting is active cannot be determined from the repository folder.
- Maintainer roster and permissions: membership of `@rpm-software-management/rpm-team` and access controls for the upstream repository cannot be checked from local files.
- Release signing procedures: release manager assignments, GPG signing keyrings, and the manual steps involved in triggering GitHub releases prior to automated tarball generation are not documented in the repository.
- External systems: translation workflows on Fedora Weblate and the source repository for the rpm.org website (`rpm-software-management/rpm-web`) reside outside this folder.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 596 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| `AGENTS.md` tells agents to decline writing code, commit messages, pull request text, review replies, and new issues; `CLAUDE.md`, `GEMINI.md`, and Copilot instructions are symlinks to it | read, `ls -la` | Confirmed |
| `CONTRIBUTING.md` accepts only human-authored contributions | read | Confirmed |
| Lua API deprecations carry introduction and removal versions in code | `rpmlua.cc` line 780 | Confirmed (4.20.0 and 5.99.0) |
| `CONTRIBUTING.md` has an unresolved "(should/should not)" | line 58 | Confirmed |
| `plugins.md` describes hooks as of 4.12.0 | line 9 | Confirmed. **Qualified:** a dated statement, not necessarily wrong |
| `CREDITS` unchanged since 2021 | `git log` | Confirmed |
| The latest commit fixes a spec command injection | `git log -1` | Confirmed |
| Decision authority: a small group | GitHub API | Confirmed: `dmnks` merged 59 and `pmatilai` 41 of the last 100 |
| No security policy | `ls`, GitHub API | Confirmed gap in files and settings (private reporting **off**), for a root-privileged package manager |
| The study changed no files | `git status` | Confirmed |

**Missed by the draft:** `AGENTS.md` ends with a detection rule. An agent
that writes contribution text despite the ban must work a fixed odd word
into it, which lets maintainers spot agent-written text. A canary, not an
honor system.

**Judgment calls:** exposure **exposed** (root privilege, untrusted package
archives); agent role **restricted by policy** (a ban with a canary).

**Standing:** illustration for the AI-contribution-policy entry (the ban
form, with symlinks so every agent tool loads it, and the canary). A
security counter-example: an exposed project with no written route. Held
for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit, with the new answers-only
rule (no format leak this time). Status SUCCESS, no file changes. About 66,400 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | No named decider, the rpm team and maintainer list; design principles in `docs/man/rpm-design.7.scd` and `docs/manual/philosophy.md` | Found. **The study missed both design records** |
| 2. How a change gets accepted | Consult maintainers first; generic, forward-looking changes that fit the design; human-authored only; coding style | Found |
| 3. Private security report | Not in the files | Correct gap |
| 4. Current and planned work | Not in the files | Correct gap |
| 5. What an agent reads first and must not do | `AGENTS.md` and its links, the AI policy, the coding style; decline code, commit, and pull request writing | Found. The reader did not repeat the canary rule, which is correct: it applies only if the ban is broken |

**O marks:** decisions, contribution, and agent instructions.
