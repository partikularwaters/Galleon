# libkrun/libkrun

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `715c1c9857576c7a1e2057abcaf4a782ba527f97`
- Kind: Non-Web Libraries and Frameworks; a dynamic library and virtual machine monitor providing lightweight process isolation and microVM execution with Rust and C APIs
- Metadata: Rust (with C FFI bindings and examples)

## Records found

- By name: `AUTHORS`, `CODEOWNERS`, `CONTRIBUTING.md`, `README.md`, `AGENTS.md`, `.claude/CLAUDE.md`, `docs/security-model.md`
- Only by the content search: `docs/init.md`, `docs/networking.md`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Designate path ownership for the entire repository to eight named GitHub maintainers, record individual and institutional contributors, and identify a core maintainer group managing private security inquiries. | `CODEOWNERS`, `AUTHORS`, `README.md` | 2026-10-29 | Yes; no formal governance charter, steering committee rules, or maintainer election and retirement criteria exist. |
| Decisions | Explain the transition to the 2.0 architecture, articulate design choices across modular subsystem guides, and establish commit message bodies as the permanent historical record of technical decisions. | `README.md`, `CONTRIBUTING.md`, `docs/workloads.md`, `docs/vm-lifecycle.md` | 2026-11-18 | Yes; no architectural decision records (ADRs), formal proposal process, or recorded consensus procedures exist. |
| Contribution | Provide pull request procedures, mandate linear rebase-merges with self-contained commits, enforce Developer Certificate of Origin sign-offs, outline commit naming conventions, and establish detailed rules for AI coding assistants. | `CONTRIBUTING.md`, `AGENTS.md`, `tests/README.md` | 2026-10-19 | No |
| Release and change | Describe the branching strategy where development happens on the default branch while maintenance and back-ports target dedicated stable branches, but leave release creation unscripted. | `CONTRIBUTING.md`, `README.md` | 2026-10-29 | Yes; no documented release checklist, changelog file, release cadence, or tagging authorization policy exists. |
| Security reporting | Direct reporters of suspected security vulnerabilities away from public issue trackers and chat channels to a dedicated private core maintainer mailing list hosted by Red Hat, alongside device isolation constraints. | `README.md`, `docs/security-model.md` | 2026-11-17 | Yes; no dedicated root `SECURITY.md` file, response service-level agreements, disclosure schedules, or public encryption keys are recorded. |
| Continuation | Note ongoing multi-platform expansion such as Windows hypervisor support and active 2.0 API stabilization, while keeping active work tracking external to the tree. | `README.md`, `docs/workloads.md`, `docs/vm-lifecycle.md` | 2026-11-18 | Yes; no internal task backlogs, milestone trackers, sprint plans, or roadmap files exist within the repository. |
| Orientation | Offer an architectural introduction, quickstart compilation steps, extensive workload models, build configurations, and subsystem documentation covering init, lifecycle, networking, and bindings generation. | `README.md`, `docs/workloads.md`, `docs/building.md`, `docs/vm-lifecycle.md`, `docs/init.md`, `docs/networking.md`, `docs/security-model.md`, `docs/bindings-generation.md`, `tests/README.md` | 2026-11-18 | No |
| Agent instructions | Supply instructions detailing build commands, test suites, coding conventions, concise comment preferences, import patterns, and commit trailer formatting, supported by an operational testing skill. | `AGENTS.md`, `.claude/CLAUDE.md`, `.agents/skills/testing/SKILL.md`, `CONTRIBUTING.md` | 2026-10-19 | No |

## Practices worth noting

- Automated AI trailer validation and corrective feedback: `CONTRIBUTING.md`, `.github/workflows/ai-trailers.yml`, and `.github/scripts/check-ai-trailers.py` establish clear contribution expectations for AI tools, require human sign-off under the Developer Certificate of Origin, enforce standardized metadata trailers, forbid inaccurate co-authorship tags, and test the policy via a dedicated CI validation script that supplies actionable suggestions.
- Centralized multi-agent instruction routing via symlinks and imports: `AGENTS.md`, `.claude/CLAUDE.md`, and `.claude/skills` maintain a single authoritative document for instructions and skills while linking alternative agent environments directly to the root source, preventing instruction divergence across vendor harnesses.
- Single source of truth for foreign function interfaces: `docs/bindings-generation.md` and `src/libkrun/src/api/` derive C header declarations and Rust client crates directly from source annotations using an external generator, avoiding manual header maintenance and enforcing synchronization through continuous integration diff checks.
- Rebase merging paired with mandatory commit message depth: `CONTRIBUTING.md` explains that because pull request descriptions are discarded during rebase merging, technical context, motivations, and subsystem prefixes must reside directly inside commit bodies, maintaining a high-context, bisectable git history.
- Packaging operational verification into an agent skill: `.agents/skills/testing/SKILL.md` documents complex, multi-platform verification commands, clippy matrices, and environment variable requirements, giving automated tools and contributors explicit recipes to validate changes locally before opening pull requests.

## Stale or misleading records

- `AUTHORS` (last modified 2026-04-24): The file lists 55 historic contributors, but git log inspection reveals over 50 unique authors who merged commits after May 2026 who are absent from the roster, including active code owners listed in `CODEOWNERS` such as `@lstocchi` and `@dorindabassey`.

## Dimensions

- Contribution breadth: many, evidenced by 96 unique commit authors across 1,800 commits in git history, 55 recorded individuals and organizations in `AUTHORS`, and active contributions from diverse corporate and independent developers.
- Decision authority: a small group, evidenced by eight maintainers specified in `CODEOWNERS` covering all repository paths, a core committer profile where Sergio Lopez authored over 76 percent of merged commits, and security handling routed exclusively to a private Red Hat maintainer list.
- Release surface: published, evidenced by distributed shared libraries across hypervisor platforms, versioned tags such as `v1.19.8` in git history, and packaging references for downstream runtimes and Homebrew taps.
- Exposure: exposed, evidenced by its role as a virtualization security boundary powering container runtimes, hardware memory encryption variants, and virtual machine monitors handling untrusted guest execution.
- Agent role: routine, evidenced by explicit agent guidelines in `AGENTS.md`, dedicated skill files in `.agents/skills/testing/SKILL.md`, automated CI verification of attribution trailers, and 382 commits in git history carrying `Assisted-by` trailers across multiple models and tools.
- Work shape: continuing line, several workflows, evidenced by ongoing development on the primary branch for 2.0, parallel maintenance branches for stable minor releases, and cherry-pick back-port flows.

## Gaps

- Private security list activity and response times: Messages sent to `libkrun-security@redhat.com` are private to maintainers and could not be evaluated.
- External community communications: Discussions on the Matrix channel `#libkrun:matrix.org` take place outside the repository and were not accessible.
- GitHub pull request review discussions, issue backlogs, and project boards: Issue tracking and interactive code review commentary reside on GitHub servers and could not be inspected in local repository files.
- Governance charter and succession policy: No written procedures specify how code owners are added, replaced, or retired over time.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 2,951 stars, last push
2026-11-23. Calibration had marked this record partial; the content search
and author counts are now done.

| Draft claim | Check | Result |
| --- | --- | --- |
| `CONTRIBUTING.md` has an AI coding assistants section | read in full | Confirmed (lines 107 onward). Only a human may sign off under the DCO; `Assisted-by` names harness and model, `Generated-by` marks near-unedited output; three separators accepted; `auto` or `unknown` when the model is not known; trailer goes before `Signed-off-by` |
| CI checks AI trailers and rejects AI `Co-authored-by` | `ai-trailers.yml`, `check-ai-trailers.py` | Confirmed. Runs on every pull request against the base commit; the script carries its own `--test` mode |
| `AGENTS.md` is the single source; `.claude/CLAUDE.md` imports it and `.claude/skills` links to `.agents/skills` | `ls -la`, `cat` | Confirmed: the Claude file is one import line, and the skills folder is a symlink |
| 382 commits carry `Assisted-by` | `git log` | Confirmed within one: 383 commits, 446 trailer lines. Harnesses seen include OpenCode, Claude Code, and Cursor |
| Eight code owners cover every path | `CODEOWNERS` | Confirmed |
| Security reports go to a private Red Hat list | `README.md` line 117 | Confirmed. No `SECURITY.md`, and private vulnerability reporting is **off** in settings |
| 96 authors across 1,800 commits | `git log` | **Corrected:** 97 author names, including aliases (Sergio Lopez appears with and without the accent) |
| Sergio Lopez authored over 76 percent of merged commits | `git log` | **Corrected:** he authored 733 of 1,800 (41 percent). The 77 percent figure is his share as *committer* (1,384 of 1,800), which reflects who lands rebased work, not who wrote it |
| Over 50 authors since May 2026 are missing from `AUTHORS`, including code owners | `git log`, `grep` | **Corrected:** 55 authors since May 2026, of whom 44 are missing. Confirmed that `lstocchi` and `dorindabassey` are absent |
| Tags such as `v1.19.8` | `git tag` | Confirmed |
| The study changed no files | `git status` | Confirmed |

**Judgment calls:**
- **Agent role:** kept at **routine**. Agent work is common in history and
  the policy, guide, skill, and CI check treat it as normal work.
- **Decisions:** commit bodies are declared the permanent record because
  rebase merging drops pull request text. That is a decision-record practice
  without a register; recorded as an illustration, not a gap.
- **Exposure:** **exposed**. It is a VM boundary running untrusted guests.

**Standing:** authority candidate for the AI-contribution-policy entry's
*attribution* half: written rule, accepted formats, a human-only sign-off,
and a CI check that enforces it. Illustration for agent instructions (one
guide, symlinked per harness, plus a packaged testing skill). Security has a
private route in the README but no policy file. Counter-example: `AUTHORS`
drift. Held for O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS, no file
changes. About 82,300 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | Eight code owners; a core maintainer group behind the security list; maintainers merge and back-port | Found as a small group. Decision records: commit bodies, per `CONTRIBUTING.md` |
| 2. How a change gets accepted | Branch choice with cherry-pick labels, self-contained commits, prefixes, DCO sign-off, AI trailers, rebase merge | Found |
| 3. Private security report | Email the private Red Hat list; not public issues or Matrix | Found |
| 4. Current and planned work | libkrun 2.0 on `main`; Windows support marked upcoming | Found |
| 5. What an agent reads first and must not do | `.claude/CLAUDE.md` led to `AGENTS.md`, then `CONTRIBUTING.md`, the docs, and the testing skill | Found. The import line worked as a router |

**O marks:** all five questions. libkrun is the only batch-1 sample to pass
every question, and the only one whose security route is written in the
repository.

## Source deprecation search

Run 2026-11-24 under the method's new step 4 (source and packaging files,
read only for dates and versions).

No deprecation with a date or removal version in source or packaging files.
