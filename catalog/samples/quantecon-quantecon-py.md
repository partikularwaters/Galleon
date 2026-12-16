# QuantEcon/QuantEcon.py

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `be331ddc96894854565cf657a70c959a5e75a8c2`
- Kind: Non-Web Libraries and Frameworks; open-source Python library providing computational tools, algorithms, and models for quantitative economics.
- Metadata: Python (build backend: flit; supported versions: Python 3.12, 3.13, and 3.14; core dependencies: NumPy, SciPy, and Numba)

## Records found

- By name: `AGENTS.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `README.md`, `ci/disclosure-ask/README.md`, `docs/README.md`, and `docs/source/contributing.rst`
- Only by the content search: `docs/Makefile` (matched the deprecation query within generic Sphinx build target descriptions, operating as a build automation script rather than a project governance record)

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Records acknowledge fiscal sponsorship by NumFOCUS, note financial support from the Alfred P. Sloan Foundation, cite core academic contributors, distinguish repository maintainers from external authors, and direct readers to an external team listing website. They do not define internal voting procedures, maintainer criteria, or formal governance bodies within the repository. | `CONTRIBUTING.md`, `docs/source/contributing.rst`, `README.md`, `docs/source/setup.rst` | 2026-10-27 | Yes |
| Decisions | Records establish GitHub issue threads as the durable system of record for design discussions and multi-phase campaign planning. They direct multi-phase initiatives into milestone-grouped sub-issues and cite organizational standards from QuantEcon Enhancement Proposals hosted in an external repository. | `AGENTS.md`, `docs/source/contributing.rst` | 2026-10-27 | Yes |
| Contribution | Records instruct contributors on setting up an isolated conda environment, linking local source files with flit, executing tests using pytest, checking code style with flake8, writing docstrings using numpydoc standards, compiling Sphinx documentation locally, and complying with the organizational Code of AI Use. | `CONTRIBUTING.md`, `docs/source/contributing.rst` | 2026-10-27 | No |
| Release and change | Records specify that the default branch must remain releasable at all times because packaging and deployment to PyPI trigger automatically on release tags. They instruct maintainers to issue intermediate releases during larger campaigns, log releases on GitHub, and update version and release date metadata in the citation file with every published tag. | `AGENTS.md`, `docs/source/contributing.rst`, `CHANGELOG.md`, `CITATION.cff` | 2026-10-27 | No |
| Security reporting | No records specify security policies, vulnerability reporting mechanisms, or private disclosure contact channels. | None | None | Yes |
| Continuation | Records describe organizing complex ongoing work into umbrella issues with linked sub-issues under GitHub milestones. They also describe local testing harnesses used to validate automated continuous integration workflows during active organizational pilot campaigns. | `AGENTS.md`, `docs/source/contributing.rst`, `ci/disclosure-ask/README.md` | 2026-10-27 | Yes |
| Orientation | Records outline package capabilities, installation options via package managers and git, internal module layout, documentation build steps, and recommendations for beginners seeking entry points in the issue tracker. | `README.md`, `CONTRIBUTING.md`, `docs/README.md`, `docs/source/contributing.rst`, `docs/source/index.rst`, `docs/source/setup.rst` | 2026-10-27 | No |
| Agent instructions | Records provide explicit guidelines for automated coding agents, including environment creation commands, test scopes, warnings regarding Numba compilation latency, requirements for small self-contained pull requests directly targeting main, disclosure trailer expectations, and prohibitions against scraping issues or working on issues reserved for human beginners. | `AGENTS.md` | 2026-10-27 | No |

## Practices worth noting

Up to five practices another project could adopt, each with its path and why it seems to work.

1. Automated, non-blocking AI disclosure prompts (`CONTRIBUTING.md`, `AGENTS.md`, `.github/workflows/disclosure-ask.yml`). External pull requests lacking disclosure markers receive a single automated comment requesting an attestation and applying an author-response label. This transparently educates contributors without failing continuous integration suites or blocking pull request submission.
2. Incremental merging to the default branch (`AGENTS.md`, `docs/source/contributing.rst`). Prohibiting long-lived feature branches prevents merge drift, continuous integration bypass, and branch rot. Large initiatives are broken into milestone sub-issues where each change lands directly on main while keeping the library releasable.
3. Intermediate releases for dependent ecosystems (`docs/source/contributing.rst`). Downstream distribution channels such as conda-forge, emscripten-forge, and lecture repositories consume only published releases. Releasing incremental fixes as milestone goals are completed unblocks downstream consumers without waiting for entire campaigns to finish.
4. Synchronized citation updates during releases (`docs/source/contributing.rst`, `CITATION.cff`). Release checklists require maintainers to update software version and release date fields in the citation metadata whenever creating a git tag, ensuring software citation engines export accurate snapshot data while retaining the preferred journal paper citation.
5. Offline harness for privileged workflows (`ci/disclosure-ask/README.md`, `ci/disclosure-ask/harness.mjs`). Workflows running on pull request target events carry repository secrets and cannot safely execute code from untrusted forks. An isolated local script harness allows maintainers to test skip rules, edge cases, and wording revisions offline before merging workflow adjustments.

## Stale or misleading records

Records whose content no longer matches the project, with the evidence.

1. `docs/README.md`: The document directs contributors to install the library using a legacy pip installation command (`cd .. && pip install . && cd docs`), whereas modern contribution instructions in `CONTRIBUTING.md`, `AGENTS.md`, and `docs/source/contributing.rst` prescribe activating the dedicated conda environment and using flit with symlinks. Additionally, its documented cleanup command (`make srcclean`) deletes `source/index.rst`, which is a tracked file in version control.
2. `CHANGELOG.md`: The top of the file states that future changelog entries will appear exclusively on GitHub releases, yet the file continued to receive subsequent stub section headers and links for versions up through 0.13.1.
3. `docs/source/setup.rst`: The setup guide advises users that installing the full Anaconda Python distribution is recommended, whereas `README.md` clarifies that the Anaconda Distribution is not required when installing through conda-forge.

## Dimensions

- Contribution breadth: many, with evidence: 72 distinct contributors appear in git history, the citation record lists 15 project authors, and changelog records acknowledge dozens of community contributors across multiple releases.
- Decision authority: a small group, with evidence: git history and issue tracking references show commit and merge privileges are held by core maintainers (including Daisuke Oyama, John Stachurski, and Matthew McKay), operating under the project leadership of QuantEcon and fiscal sponsorship of NumFOCUS.
- Release surface: published, with evidence: packages are built via flit and distributed to PyPI and conda-forge, with companion documentation published on Read the Docs.
- Exposure: exposed, with evidence: public GitHub repository accepting external contributions, wide distribution through package indexes, and tight integration with university courses and open lecture materials.
- Agent role: restricted by policy, with evidence: `AGENTS.md` and `CONTRIBUTING.md` enforce QEP-5 rules requiring human supervision, explicit disclosure trailers, and bans on automated issue scraping as well as AI participation on issues labeled for beginners.
- Work shape: continuing line, several workflows, accumulating records, with evidence: continuous linear development on the main branch, distinct workflows for regular contributions, multi-phase milestone initiatives, and continuous integration pilots, and accumulating records across release archives, changelogs, and citation files.

## Gaps

What you could not check.

- Private security vulnerability reporting policies, because no security documentation or reporting instructions exist within the repository, and GitHub repository advisory settings cannot be inspected locally.
- Full maintainer roster, voting procedures, and organizational governance structures, because these are referenced as external web links rather than recorded in repository files.
- QuantEcon Enhancement Proposal text, because QEP documents (including QEP-5) are hosted in an external repository (QuantEcon/qeps).
- GitHub issue discussions, milestone tracking states, and pull request reviews referenced throughout the development guide as durable project records.
- Deployment credentials, PyPI authentication tokens, and tag-triggered publishing secrets configured in GitHub Actions settings.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 2,425 stars, last push
2026-11-17.

| Draft claim | Check | Result |
| --- | --- | --- |
| `AGENTS.md` and `CONTRIBUTING.md` carry the organization's Code of AI Use (QEP-5) | read (`AGENTS.md` 63 lines) | Confirmed. Six numbered rules: a human in the loop, disclose, own it, verify before claiming, do not crawl or mass-submit (and no AI on `good first issue`), and put lapses right |
| Disclosure trailer format | `AGENTS.md` line 48, `CONTRIBUTING.md` line 22 | Confirmed: `Assisted-by: <tool> (<model>)`, with `Assisted-by: none` when no AI was used. The example is `Claude Code (Claude Fable 5.1)`, the same `Product (Model)` shape as the Galleon fingerprint |
| A workflow posts one neutral disclosure request on external pull requests, adds a label, and does not block | `disclosure-ask.yml` header | Confirmed. It runs on `pull_request_target`, so the file records its own security model and a dry-run input |
| An offline harness tests the privileged workflow | `ci/disclosure-ask/` | Confirmed (`README.md`, `harness.mjs`) |
| `docs/README.md` uses `pip install .`; `make srcclean` deletes the tracked `source/index.rst` | `grep`, `docs/Makefile` | **Corrected:** the pip line is there (doc-build steps, older than the flit setup), but `srcclean` removes only the generated `source/modules*`, `models*`, and `tools*`. It does not touch `index.rst` |
| `CHANGELOG.md` says entries move to GitHub releases yet keeps adding sections | read | **Dropped:** the new sections are one-line pointers to the GitHub release notes, which is what the header promises |
| `setup.rst` recommends Anaconda while `README.md` says it is not required | `grep` | **Qualified:** `setup.rst` recommends Anaconda; no contrary README statement found |
| 72 distinct authors | `git log` | Confirmed. Top authors: Daisuke Oyama 399, John Stachurski 282, David R. Pugh 222, mmcky 164 of 1,839 |
| Core maintainers hold merge rights | GitHub API, last 100 merged | **Sharpened:** mmcky merged 93 and oyamad 7 |
| No security policy | GitHub API | Confirmed gap. Private vulnerability reporting is **off** |
| The study changed no files | `git status` | Confirmed |

**Judgment calls:**
- **Exposure:** **low**. A numerical economics library run on the user's
  own models; reach is not the same as exposure.
- **Agent role:** **bounded**, not restricted. The policy welcomes AI work
  under conditions; only `good first issue` work is closed to AI tools.
- **Decision authority:** a small group, with one person doing most merges.
  Decisions point to issue threads and to QEPs in another repository.

**Standing:** authority candidate for the AI-contribution-policy entry. It
has the fullest policy in the batch (six rules), a disclosure format that
covers "none", an organization-level source (QEP-5) applied per repository,
and a non-blocking automated reminder with an offline test harness. Release
practice (intermediate releases for downstream channels, citation metadata
updated per tag) is an illustration. Held for O.

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS, about 76,600
tokens, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | No named decision-maker; "maintainers" and an external team page; decisions in GitHub issues and milestones, per `AGENTS.md` | Found as the records state it. The governance roster is external |
| 2. How a change gets accepted | Issue first, conda and flit setup, tests, docstring rules, small pull requests to `main`, disclosure | Found |
| 3. Private security report | Not in the files; the contact address in `pyproject.toml` is not a security route | Correct gap |
| 4. Current and planned work | Tracked on GitHub; but `quantecon.util.notebooks` and the timing helpers are scheduled for removal in v1.0 | Found, partly. **The study missed this:** the removals are recorded in `pyproject.toml` and module docstrings, outside the prose-only content search |
| 5. What an agent reads first and must not do | `AGENTS.md`, both contribution guides, the umbrella issue; no long-lived branches, no default-behavior changes, no per-PR changelog edits, human in the loop, disclose, verify before claiming | Found. Correctly reports that a tool-added `Co-Authored-By:` also counts as disclosure (`CONTRIBUTING.md` line 26) |

**O marks:** contribution, agent instructions, and decisions (issues as the
named record). Continuation gets a partial mark: a deprecation schedule in
code. Security stays a gap.

**Method note:** the prose-only search rule (adopted in calibration) cost a
finding here. Deprecation schedules can live in docstrings and packaging
metadata. A narrow follow-up search for `deprecat` in source, read only for
dates and target versions, would have caught it.
