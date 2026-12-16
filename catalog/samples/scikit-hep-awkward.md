# scikit-hep/awkward

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `5420777f7c51da25ff84d74355064084d696f17b`
- Kind: Non-Web Libraries and Frameworks; a computational library providing NumPy-like operations on complex, nested, and variable-sized data structures for Python and C++.
- Metadata: Python, C++, and CUDA

## Records found

- By name: `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, `.github/release.yml`, `awkward-cpp/README.md`, `header-only/README.md`, `header-only/examples/pybind11/README.md`, `header-only/examples/cython/README.md`, and `dev/cuda-tests/README.md`
- Only by the content search: none (keyword searches across prose files matched `README.md`, `CONTRIBUTING.md`, and `AGENTS.md`, which were already found by name; additional occurrences in `docs/getting-started/index.md`, `docs/reference/awkwardforth.rst`, `docs/user-guide/how-to-create-records.md`, and `docs/user-guide/how-to-math-statistics.md` were technical documentation describing memory reclamation, Forth conditional evaluation, record schema alternatives, and regression decision trees rather than project governance records)

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Names three active pull request reviewers, designates two authorized release deployers, outlines repository write access for regular contributors, requires maintainer consultation for dependency updates, and links to the external Scikit-HEP Code of Conduct. | `CONTRIBUTING.md` | 2026-10-22 | Yes. No formal in-tree governance charter, steering committee list, voting procedure, or local code of conduct exists. |
| Decisions | Mandates consensus with maintainers for changes affecting core dependencies or supported Python versions, establishes an experimental decorator requirement for unfinalized public interfaces, and directs roadmap and deprecation tracking to an external wiki. | `CONTRIBUTING.md`, `README.md`, `AGENTS.md` | 2026-11-18 | Yes. Architecture decision records (ADRs) and deprecation logs are not maintained inside the git repository. |
| Contribution | Instructs contributors on submitting issues, opening early draft pull requests, accepting reviewer commits, squash merging via Conventional Commits, following regression test naming rules, and complying with AI contribution policies. | `CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/bug-report.yml`, `.github/ISSUE_TEMPLATE/feature-request.yml`, `.github/ISSUE_TEMPLATE/performance-bug-report.yml`, `.github/ISSUE_TEMPLATE/documentation.yml` | 2026-10-22 | None. |
| Release and change | Details independent deployment steps for the Python package and the compiled C++ package, describes manual trigger workflows for binary wheels, covers documentation version switcher updates, and configures automated changelog generation from Conventional Commit labels. | `CONTRIBUTING.md`, `.github/release.yml`, `AGENTS.md` | 2026-10-22 | None. |
| Security reporting | The repository provides no security document, contact address, or vulnerability disclosure workflow, noting only that emergencies permit direct commits to the main branch. | `CONTRIBUTING.md` | 2026-10-22 | Yes. No security policy or vulnerability reporting mechanism exists in the repository. |
| Continuation | Directs defect reporting, feature discussions, and usage inquiries to GitHub Issues and Discussions, and points contributors to an external GitHub Wiki for project roadmaps and deprecation plans. | `README.md`, `CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/config.yml` | 2026-11-18 | Yes. Active project milestones, backlogs, and roadmaps are hosted on external GitHub web services rather than in repository files. |
| Orientation | Explains library purpose through conceptual overviews and execution benchmarks, provides developer installation guides using uv or pip, links to API references and tutorials, and includes dedicated README files for C++ headers and CUDA testing containers. | `README.md`, `docs/index.md`, `awkward-cpp/README.md`, `header-only/README.md`, `dev/cuda-tests/README.md` | 2026-11-19 | None. |
| Agent instructions | Outlines the two-package layout, uv workspace synchronization commands, testing workflows, test naming requirements, kernel generation mechanisms from declarative YAML specifications, cross-backend parity invariants, and policies governing automated contributions. | `AGENTS.md`, `CONTRIBUTING.md` | 2026-10-22 | None. |

## Practices worth noting

1. Two-package decoupling in a single repository (`AGENTS.md`, `CONTRIBUTING.md`, `pyproject.toml`, `awkward-cpp/pyproject.toml`). The project isolates fast-evolving pure Python code from slow-compiling C++ kernel binaries, pinning exact internal versions to prevent multi-hour compilation cycles during everyday Python development while guaranteeing ABI stability.
2. Declarative kernel specification as a single source of truth (`AGENTS.md`, `kernel-specification.yml`). A central YAML file defines all low-level kernel signatures and Python reference implementations, from which automated scripts generate C++ headers, Python ctypes bindings, CUDA signatures, and test suites across all supported execution backends.
3. Test filenames linked directly to issue and pull request identifiers (`AGENTS.md`, `CONTRIBUTING.md`, `dev/validate-test-names.py`). Regression test files must embed the relevant issue or PR number, enforced by automated validation scripts, ensuring clear historical context and straightforward single-test invocation.
4. Transparent and accountable AI contribution policy (`CONTRIBUTING.md`). The project accepts AI-assisted code while requiring human contributors to understand, verify, and defend all proposed changes, prohibiting automated issue generation and mandating clear disclosure of AI tool usage.
5. Automated release note categorization driven by Conventional Commits (`.github/release.yml`, `.github/workflows/pr-type-label.yml`, `CONTRIBUTING.md`). Conventional Commit prefixes in PR titles automatically apply GitHub labels, allowing GitHub release tooling to generate organized release notes by category without manual changelog authoring.

## Stale or misleading records

- `README.md` refers contributors and users to an external GitHub Wiki for the roadmap, project plans, and deprecation schedule, leaving the repository devoid of versioned in-tree roadmaps or lifecycle records.
- `CONTRIBUTING.md` recommends `pre-commit run -a` for local linting, whereas `AGENTS.md` instructs developers and automated tools to use `prek -a --quiet` (or `nox -s lint`), presenting divergent formatting tools across documentation files.
- `CONTRIBUTING.md` indicates that rules for de-marking experimental APIs and decorating classes, modules, and keyword arguments remain undecided and depend on an external discussion thread, leaving stability criteria incomplete in repository prose.

## Dimensions

- Contribution breadth: many, with evidence: git commit history shows 82 distinct non-merge authors, and `.all-contributorsrc` records dozens of individuals recognized for code, maintenance, documentation, and infrastructure work.
- Decision authority: a small group, with evidence: `CONTRIBUTING.md` names three designated pull request reviewers (Ianna Osborne, Tai Sakuma, and Andres Rios Tascon) and two release deployers (Ianna Osborne and Tai Sakuma), requiring formal maintainer discussion before modifying core dependencies or Python version support.
- Release surface: published, with evidence: wheels and source packages are published to PyPI (`awkward` and `awkward-cpp`), conda packages to conda-forge, and nightly development builds to the Scientific Python repository on Anaconda Cloud.
- Exposure: exposed, with evidence: high public visibility as a Scikit-HEP ecosystem component funded by multiple NSF grants, integrated into scientific analysis frameworks, and formally cited via Zenodo DOIs.
- Agent role: restricted by policy and bounded, with evidence: `CONTRIBUTING.md` enforces a policy mandating human accountability, code comprehension, and disclosure of AI assistance, while `AGENTS.md` provides bounded operational instructions regarding build commands, kernel generation pipelines, and test conventions.
- Work shape: continuing line, several workflows, and ordered pipeline, with evidence: continuous development on the main branch alongside long-term maintenance on `main-v1` (continuing line); differentiated packaging, documentation, and nightly wheel jobs across pure-Python and compiled C++ components (several workflows); and a strict kernel authoring sequence from YAML specifications to code generation, C++ and CUDA implementations, and multi-backend verification (ordered pipeline).

## Gaps

- External Scikit-HEP governance documents and Code of Conduct enforcement procedures located outside this repository.
- Contents and currency of the roadmap, plans, and deprecation schedule hosted on the external GitHub Wiki.
- Discussions and historical decisions documented exclusively on external GitHub Discussions and Issues.
- Private security reporting policies, as no dedicated security guidelines or contact channels are documented within the repository.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 989 stars, last push
2026-11-22.

| Draft claim | Check | Result |
| --- | --- | --- |
| `CONTRIBUTING.md` has an AI-assisted contributions section | read, lines 23 to 36 | Confirmed. The contributor stays the author; end-to-end automated issues or pull requests are not appropriate; disclose *significant* AI help in the pull request description; non-conforming pull requests may be closed. The section discloses that it was itself written with ChatGPT's help |
| Three named reviewers; one review is enough to merge | lines 40 to 46 | Confirmed |
| Two named people can deploy releases | Releases section | Confirmed (Ianna Osborne and Tai Sakuma) |
| Merging share | GitHub API, last 100 merged | New: ianna 73, TaiSakuma 13, ariostas 12, henryiii 2. All three named reviewers merge, so a small group decides day to day |
| Direct commits to `main` only in emergencies, by the reviewing team | line 308 onward | Confirmed |
| `@experimental` rule; when the mark is removed is undecided | line 238 | Confirmed. **Reclassified:** an open decision stated in the record is honest, not stale |
| Roadmap, plans, and deprecations live on the GitHub Wiki | `README.md` line 146 | Confirmed. **Reclassified:** an external pointer, not stale; its currency is unchecked |
| `CONTRIBUTING.md` says `pre-commit`, `AGENTS.md` says `prek` | `grep` | **Qualified:** `AGENTS.md` names `pre-commit` as the fallback, so the two agree. Minor |
| `validate-test-names.py` and PR-type labelling exist | `ls` | Confirmed |
| 82 non-merge authors | `git log` | Confirmed. Top authors: Jim Pivarski 982, Angus Hollands 607, Ianna Osborne 262 of 3,021 |
| No security policy | GitHub API | **Corrected:** no file, but private vulnerability reporting is **on** in settings |
| The study changed no files | `git status` | Confirmed |

**Judgment calls:**
- **Exposure:** **low**. The draft cites visibility and funding, but the
  taxonomy asks whether a flaw harms others. Awkward processes the user's own
  scientific data in memory; a flaw costs correctness, not security.
- **Agent role:** **bounded**. The policy limits automation without banning
  it, unlike zigbee-herdsman's.
- **Stale records:** after the audit, none of the draft's three stand.

**Standing:** illustration for the AI-contribution-policy entry (the
"author stays responsible, disclose significant help" middle ground), for
governance at small-group scale (named reviewers and deployers in one file),
and for decisions (an open question recorded as open). Continuation is
external (Wiki). Held for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS, about
113,400 tokens (the largest in the batch), no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | Three named reviewers (one review merges), direct commits only by that team, two named release deployers | Found |
| 2. How a change gets accepted | Issue or discussion first, branch naming, early draft pull request, Conventional Commit titles, tests, the AI policy | Found |
| 3. Private security report | Not in the files | Correct for the files. **Followability failure:** private reporting is on in settings |
| 4. Current and planned work | Not in the files; roadmap on the Wiki; the `@experimental` question open in a named discussion | Correct, with both external pointers found |
| 5. What an agent reads first and must not do | `AGENTS.md`, `CONTRIBUTING.md` and its AI section, the kernel specification, the `@experimental` docstring | Found |

**O marks:** governance and roles, contribution, agent instructions, and
decisions (the open question recorded as open). Continuation is external.

## Source deprecation search

Run 2026-11-24 under the method's new step 4 (source and packaging files,
read only for dates and versions).

The JAX backend warns at runtime that it is deprecated and will be removed
in "a future release", with no version (`src/awkward/jax.py` and two backend
modules). A deprecation notice without a schedule; the Wiki may hold the
schedule, unchecked.
