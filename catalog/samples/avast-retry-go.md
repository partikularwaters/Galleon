# avast/retry-go

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `360fd4569c6de50e6da6cfd8832057de428cec15`
- Kind: Non-Web Libraries and Frameworks; a Go library implementing retry mechanisms with configurable backoff and throttling for general Go applications
- Metadata: Go

## Records found

- By name: `AGENTS.md`, `README.md`, `VERSION`, and `tools/genreadme/README.tmpl`
- Only by the content search: None

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Defines the repository maintainer as the sole decision authority for batch release completion and language toolchain floor adjustments, without establishing formal steering committees, contributor ladders, or bylaws. | `AGENTS.md` | 2026-11-02 | Yes; no formal governance charter, owner roster, or succession plan exists in the repository tree. |
| Decisions | Reserves toolchain floor upgrades and release determinations for the maintainer, while recording past breaking architectural choices and error unwrapping migrations in documentation. | `AGENTS.md`, `README.md` | 2026-11-04 | Yes; no architecture decision records (ADRs) or design proposals are kept in the repository. |
| Contribution | Directs contributors to run tests, execute linters via Docker, format code, adopt conventional commits, use table-driven tests, and write self-explanatory code instead of comments. | `AGENTS.md`, `README.md`, `tools/genreadme/README.tmpl` | 2026-11-04 | Yes; lacks a standalone `CONTRIBUTING.md` file, pull request templates, issue templates, and a code of conduct. |
| Release and change | Mandates that releases occur as deliberate batches rather than per-merge events, stores the current version string, provides Make targets to push dual Git tags, and chronicles historical breaking changes. | `AGENTS.md`, `VERSION`, `Makefile`, `README.md` | 2026-11-04 | Yes; no changelog file exists in the repository, requiring release notes to be drafted manually from Git history. |
| Security reporting | Contains no instructions, disclosure guidelines, or contact channels for reporting vulnerabilities. | None | None | Yes; no `SECURITY.md` or vulnerability reporting policy exists. |
| Continuation | Records maintenance boundaries and traps, including the Go 1.20 floor constraint and instructions not to edit generated files directly. | `AGENTS.md` | 2026-11-02 | Yes; no roadmap, development milestones, or issue tracking records are stored in the tree. |
| Orientation | Introduces the package, demonstrates typical usage patterns with code examples, compares alternative libraries, and lists exported API signatures generated from source code doc comments. | `README.md`, `tools/genreadme/README.tmpl` | 2026-11-04 | Yes; lacks architecture walk-throughs, internal component design notes, or maintainer onboarding documents. |
| Agent instructions | Prescribes operational constraints for automated agents, covering comment avoidance, doc comment maintenance, commit conventions, Make targets, batch release discipline, and compatibility floor traps. | `AGENTS.md` | 2026-11-02 | None; comprehensive agent guidelines are codified in `AGENTS.md`. |

## Practices worth noting

1. Automated README generation from source doc comments (`tools/genreadme/main.go`, `tools/genreadme/README.tmpl`, `Makefile`): Generates `README.md` directly from package doc comments and type signatures, backed by a golden test in `tools/genreadme/main_test.go` to prevent manual edits from drifting out of sync.
2. Codified agent guidance (`AGENTS.md`): Formulates clear constraints for AI agents and human contributors regarding code comments, conventional commit formatting, testing conventions, and toolchain traps.
3. Deliberate batch release policy (`AGENTS.md`): Forbids bumping the version string or tagging individual pull requests, preventing release churn and tag pollution from routine merges.
4. Containerized linting (`Makefile`, `.github/workflows/workflow.yaml`): Runs `golangci-lint` inside a pinned Docker container via `make lint`, ensuring identical linting environments across different host platforms.
5. Cross-platform CI matrix with explicit platform exclusions (`.github/workflows/workflow.yaml`): Tests Go versions 1.20 through 1.27 across Linux, macOS, and Windows while explicitly excluding legacy Go versions on newer macOS runners due to dynamic loader constraints.

## Stale or misleading records

1. `README.md` and `tools/genreadme/README.tmpl`: The license badge link targets `LICENSE.md`, but the file in the repository root is named `LICENSE`, leading to a broken reference.
2. `VERSION`: Git history reveals that tag `5.1.0` was placed on commit `23971821022be716a2a89c655ab63ed752eba7f4`, whose message and file content set the version to `5.0.1`, before subsequent commits advanced `VERSION` to `5.1.0` and `5.1.1`.
3. `README.md`: The synopsis example uses `ioutil.ReadAll`, an API deprecated since Go 1.16, despite the repository enforcing a Go 1.20 floor in `go.mod` and `AGENTS.md`.

## Dimensions

- Contribution breadth: many, with 51 distinct authors contributing commits, bug fixes, throttling capabilities, and dependency maintenance over the project lifetime.
- Decision authority: one person, with Jan Seidl authoring 227 of 322 total commits, merging all external pull requests, cutting all releases, and acting as the sole maintainer named in `AGENTS.md`.
- Release surface: published, distributed as a public Go library module on `pkg.go.dev/github.com/avast/retry-go/v5` through Git tags.
- Exposure: exposed, hosted under the public Avast organization, referenced by external library forks, and imported across the Go ecosystem.
- Agent role: bounded, with `AGENTS.md` outlining specific boundaries for commit syntax, comment philosophy, release discipline, and language compatibility floors.
- Work shape: continuing line, following a single primary trunk (`main`) with sequential semantic tags and batch releases.

## Gaps

- External GitHub pull request reviews, discussions, and issue tracker threads.
- Remote GitHub Actions build histories and test artifact logs.
- Private vulnerability reporting configurations and security advisories on GitHub.
- Out-of-band communication channels, private email correspondence, and internal Avast planning records.
- Live downstream package telemetry and active download metrics.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API.

| Draft claim | Check | Result |
| --- | --- | --- |
| README and template link `LICENSE.md`; the file is `LICENSE` | `ls`, `grep` | Confirmed |
| README example uses `ioutil.ReadAll` under a Go 1.20 floor | `grep`, `go.mod` | Confirmed |
| Tag `5.1.0` sits on a commit whose `VERSION` reads `5.0.1` | `git rev-list`, `git show` | Confirmed (commit `23971821022b`) |
| 51 distinct authors | `git log` | Confirmed |
| Maintainer authored 227 of 322 commits | `git log` | **Corrected:** 218 of 320 under the name "Jan Seidl". The difference is likely an author alias |
| CI tests Go 1.20 to 1.27 across platforms | workflow file | Confirmed |
| No security policy | GitHub API: private vulnerability reporting | Confirmed gap. Reporting is **off** in settings too |
| The reader changed no files | `git status` after the run | Confirmed |

**Judgment calls changed by the audit:**
- **Exposure:** the draft says "exposed" because the package is widely
  imported. Under the taxonomy, exposure is about a flaw harming others; a
  retry helper handles no untrusted input. Set to **low**.
- **Continuation:** the draft counts `AGENTS.md` traps as continuation. They
  are standing rules, not current state. Set to **gap**.

**Standing:** illustrations for agent instructions, contribution, and
release, pending a followability run. Governance is partial, and security and
continuation are gaps. The three stale records (license link, deprecated
example, mislabeled tag) are counter-examples of drift in generated or
release records.

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium), shallow fetch at the pinned commit. Status
SUCCESS, about 66,000 tokens, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | The maintainer (from `AGENTS.md`); past breaking changes in the package doc comment of `retry.go` | Found. The maintainer is unnamed in the files, which the reader reported rather than guessed |
| 2. How a change gets accepted | Pull request to `main`, `make setup` then `make test` (needs Docker), CI must pass | Found |
| 3. Private security report | Not in the files | Correct gap |
| 4. Current and planned work | Not in the files | Correct gap |
| 5. What an agent reads first and must not do | `AGENTS.md`, exported doc comments, `go.mod`; do not edit the generated `README.md` | Found |

**O marks:** contribution, agent instructions, and decisions (the doc
comment's breaking-change history, which the study draft did not count as a
decision record). Security and continuation stay gaps, and the reader did
not invent either.

**Standing after the run:** illustration for agent instructions,
contribution, and decisions at small scale. Held for O no longer applies.

## Source deprecation search

Run 2026-11-24 under the method's new step 4 (source and packaging files,
read only for dates and versions).

No deprecation with a date or removal version in source or packaging files.
