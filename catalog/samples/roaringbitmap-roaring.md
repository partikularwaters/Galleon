# RoaringBitmap/roaring

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `340bdf64f4bf3d3367950d9ae37b15cb5003b269`
- Kind: Non-Web Libraries and Frameworks; a compressed bitset data structure library implemented in Go for fast integer set operations.
- Metadata: Go

## Records found

- By name: `.github/pull_request_template.md`, `AGENTS.md`, `AUTHORS`, `CONTRIBUTORS`, `README.md`, `roaring64/BSI_BENCHMARKS.md`, and `testfrozendata/README`
- Only by the content search: none

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and
change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Enumerate historical authors for copyright attribution and community contributors, but define no governance structure, leadership positions, or decision-making procedures. | `AUTHORS`, `CONTRIBUTORS` | 2020-09-28 | Yes; no formal governance, maintainer definition, or succession rules exist in repository records. |
| Decisions | Record hardware configuration, benchmark measurements, and compatibility boundaries for specific 64-bit BitSliceIndexing operations, but define no architectural decision record process. | `roaring64/BSI_BENCHMARKS.md` | 2026-07-22 | Yes; no architectural decision record framework or technical decision records exist. |
| Contribution | Specify pull request requirements, testing steps, code formatting commands, smat fuzzing routines, and a mandatory before-and-after benchmark reporting template. | `.github/pull_request_template.md`, `README.md` | 2026-11-12 | No; pull request expectations, test commands, fuzzing instructions, and performance reporting formats are fully documented. |
| Release and change | No repository records document release procedures, versioning criteria, deprecation policies, or historical changelogs. | none | none | Yes; releases and changelogs are tracked only through Git tags without in-repo documentation. |
| Security reporting | Advise callers to validate untrusted serialized input for security, but define no vulnerability reporting process, security contact address, or disclosure policy. | `README.md` | 2026-11-12 | Yes; no security policy or vulnerability reporting mechanism exists in the repository. |
| Continuation | Note follow-up optimization work for 32-bit BitSliceIndexing parity and point users to the Google Group mailing list, but maintain no formal roadmaps or issue milestones. | `README.md`, `roaring64/BSI_BENCHMARKS.md` | 2026-11-12 | Yes; no project roadmap or milestone tracking records exist in repository files. |
| Orientation | Introduce the Roaring bitmap format, compare algorithmic trade-offs against alternatives, cite academic literature, provide code examples, explain concurrency constraints, and document test fixtures. | `README.md`, `testfrozendata/README` | 2026-11-12 | No; comprehensive documentation introduces newcomers to data structure mechanics, API usage, benchmarks, and data fixtures. |
| Agent instructions | Instruct automated agents on triaging bug reports against API contracts, executing test suites, running type conversion cleanups, and keeping assembly optimizations synchronized with generic fallbacks. | `AGENTS.md` | 2026-06-11 | No; explicit, actionable guidelines govern agent behavior, bug triage expectations, and codebase conventions. |

## Practices worth noting

- Mandatory fuzz verification before PR acceptance: Contributor pull requests are instructed to run smat fuzzing harnesses for several minutes to detect crashes and malformed edge cases in bitmap operations prior to merging (`.github/pull_request_template.md`).
- Structured before-and-after benchmark submission tables: The pull request template requires contributors to supply benchmark results covering execution time, memory allocated per operation, and allocation counts in a fixed tabular layout (`.github/pull_request_template.md`).
- Explicit triage rules for automated bug reports: The project provides guidance explaining the library serialization contract, instructing agents and human triagers to reject recurring false-positive bug reports regarding untrusted input (`AGENTS.md`).
- Paired assembly and generic fallback maintenance rules: Contributors and agents are instructed to ensure any architecture-specific assembly optimization is mirrored in generic Go fallback files to preserve cross-platform compatibility (`AGENTS.md`).
- In-tree optimization benchmark records: Significant algorithm optimizations record reproducible local benchmark results, hardware environments, and exact commands in markdown files alongside the affected package (`roaring64/BSI_BENCHMARKS.md`).

## Stale or misleading records

- `CONTRIBUTORS` and `AUTHORS`: Both records claim to provide official lists of contributors and authors, but `AUTHORS` was last changed on 2018-05-29 and `CONTRIBUTORS` was last changed on 2020-09-28. Git history shows 57 additional unique contributors have authored commits since October 2020.
- `README.md`: The fuzzy testing section documents third-party `go-fuzz` tooling using `go get` commands that fail or are deprecated under modern Go versions, whereas the repository and PR template utilize Go native fuzzing. In addition, the contributor instructions recommend setting `GO111MODULE=on`, an environment variable that has been obsolete since Go 1.16.

## Dimensions

- Contribution breadth: many, with 93 distinct commit authors across the repository history and 57 authors contributing since late 2020
- Decision authority: one person, with lead maintainer Daniel Lemire authoring the majority of commits and merging over 90 percent of all pull requests
- Release surface: published, distributed as a Go module under semantic version tags on pkg.go.dev
- Exposure: exposed, heavily relied upon in production by databases, search engines, and infrastructure platforms to process untrusted data
- Agent role: bounded, governed by explicit guidance in `AGENTS.md` for bug triage and development conventions, with recorded automated optimization commits from Perfloop Agent
- Work shape: continuing line, several workflows, characterized by continuous incremental performance enhancements and SIMD optimizations across 32-bit and 64-bit packages alongside automated continuous integration matrices

## Gaps

- Pull request review discussions, issue tracker conversations, and triage workflows managed externally on GitHub.
- Automated release publishing scripts and tag creation workflows, which are managed outside the repository tree.
- Private security vulnerability reporting policies or advisory workflows, which are not documented in the repository.
- Informal communication or decision coordination conducted over email, private chats, or community calls.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 2,954 stars, last push
2026-11-12.

| Draft claim | Check | Result |
| --- | --- | --- |
| `AGENTS.md` tells agents to close AI-generated deserialization reports as documented behavior | read in full (36 lines) | Confirmed. The guide names the functions, the `Validate()` contract, and the fuzz harnesses that back it |
| Pull request template asks for a smat fuzz run and before-and-after benchmarks | read in full | Confirmed. Template last changed 2025-10-22, not 2026-11-12 as the Contribution row implies |
| `README.md` documents `go-fuzz` via `go get` and sets `GO111MODULE=on` | `grep` | Confirmed (lines 144 and 378 to 382), while the template uses native Go fuzzing |
| `AUTHORS` (2018-05-29) and `CONTRIBUTORS` (2020-09-28) are stale; 57 authors since October 2020 | `git log` | Confirmed |
| 93 distinct authors | `git log` names | Confirmed as distinct author names. Calibration's 97 came from another count; neither merges aliases |
| Daniel Lemire merges over 90 percent of pull requests | GitHub API, last 100 merged pull requests | Confirmed: 97 of 100. He also authored 718 of 1,344 commits |
| Perfloop Agent commits | `git log` | Confirmed |
| No security policy | GitHub API | Confirmed gap. Private vulnerability reporting is **off** |
| The study changed no files | `git status` | Confirmed |

**Missed by the draft:** `AGENTS.md` has drifted too. It cites
`popcnt_amd64.s` and `_compat.go` fallbacks, and neither exists at this
commit (the files are `popcnt_avx2_amd64.s`, `popcnt_avx512_amd64.s`, and
`_generic.go`). It also places the README's validation example "around lines
250-272"; the comment is at line 226. An agent guide that points at moved
code is a small counter-example for the agent-instructions entry.

**Judgment calls:**
- **Exposure:** kept at **exposed**. The library decodes bytes that callers
  may take from untrusted sources, and its own guide exists because of that
  attack surface. Its stance is that validation is the caller's duty.
- **Decisions:** `BSI_BENCHMARKS.md` records evidence for one optimization,
  not a decision. Kept as a gap.

**Standing:** illustration for agent instructions (the triage rule, which is
the AI-contribution-policy entry's best example of a guide aimed at
*reports* rather than code) and for contribution (fuzz and benchmark
template). Counter-examples: stale author lists, README fuzz section, and
the guide's file names. Held for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS, no file
changes. About 67,200 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | No governance or maintainer list in the files; `AUTHORS` lists nine copyright authors; design rationale scattered across the README and benchmark notes | Correct gap. The files never name the person who merges 97 of 100 pull requests |
| 2. How a change gets accepted | Pull request with tests, `go fmt`, `make unconvert`, fuzzing, and benchmarks, from the template and `AGENTS.md` | Found |
| 3. Private security report | Not in the files | Correct gap |
| 4. Current and planned work | No roadmap; one follow-up note in `BSI_BENCHMARKS.md` and scattered TODO comments | Correct, with the one local note found |
| 5. What an agent reads first and must not do | `AGENTS.md`, the template, the deserialization doc comments; no cgo, keep 32-bit and 64-bit consistent, mirror assembly changes in fallbacks | Found, **but the reader repeated the guide's stale file names** (`popcnt_amd64.s`, `_compat.go`) as instructions |

**O marks:** contribution and agent instructions. The agent-instructions
mark comes with a caveat: drift in a guide passes straight to the agent
that reads it. This is the first observed case in the catalog, and the
reason the currency check matters for agent guides.

## Source deprecation search

Run 2026-11-24 under the method's new step 4 (source and packaging files,
read only for dates and versions).

No deprecation with a date or removal version in source or packaging files.
