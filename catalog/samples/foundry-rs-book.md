# foundry-rs/book

Drafted by: Antigravity (gemini-3.8-flash-high). Unverified draft for audit.

- Commit: `a0f150dbb6741028561cf78612a5f8bc5b1958ed`
- Kind: Documentation; builds the official Foundry documentation website at getfoundry.sh using Vocs and hosts performance benchmarking dashboards.
- Metadata: TypeScript, MDX, and Solidity

## Records found

- By name: `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, `.github/CODEOWNERS`, `.github/dependabot.yml`, `.all-contributorsrc`, `perf/README.md`, `.github/workflows/test.yml`, `.github/workflows/scan-github-actions.yml`, and `.github/workflows/update.yml`.
- Only by the content search: None. Searching prose files for maintainer, BDFL, steering, decide, decision, deprecat, roadmap, planned, governance, security, and vulnerab matched only end-user documentation pages explaining smart contract patterns, Solidity linter rules, and Foundry command-line tool usage in `src/pages/`, rather than repository maintenance or governance records.

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Assigns global pull request review authority across all files in the repository to four specified maintainer accounts. | `.github/CODEOWNERS` | 2026-07-06 (`git log -1 --format=%cs -- .github/CODEOWNERS`) | Yes: no written charter, steering committee, or voting rule exists in this folder. |
| Decisions | Defines content ownership partitions separating authored documentation from generator-owned command reference pages, upstream-imported lint documentation, and captured command outputs. | `AGENTS.md`, `scripts/lint-docs-manifest.json`, `scripts/check-cheatcode-coverage.ts` | 2026-09-27 (`git log -1 --format=%cs -- AGENTS.md`) | Yes: no architectural decision records, formal RFC process, or deprecation schedules exist for this documentation repository. |
| Contribution | Defines the project purpose, adopts the Rust Code of Conduct by link, outlines issue and pull request processes, establishes a writing style guide, requires external compilable Solidity snippets over inline code, and records contributor recognition. | `CONTRIBUTING.md`, `README.md`, `.all-contributorsrc` | 2026-10-20 (`git log -1 --format=%cs -- CONTRIBUTING.md`) | No |
| Release and change | Runs automated checks and Playwright browser smoke tests against production builds on pull requests, deploys the web documentation to Vercel with path redirects, and runs a weekly job to pull upstream Foundry nightly updates. | `.github/workflows/test.yml`, `.github/workflows/update.yml`, `vercel.json` | 2026-11-23 (`git log -1 --format=%cs -- .github/workflows/test.yml`) | No |
| Security reporting | No security policy, vulnerability reporting guide, or security contact record exists in the repository. | None | None | Yes: no security policy file or vulnerability reporting procedure exists in this folder. |
| Continuation | Directs contributors to an external GitHub project board for current issues, schedules weekly automated dependency updates, schedules weekly upstream CLI reference updates, and tracks performance dashboard schemas. | `README.md`, `.github/dependabot.yml`, `.github/workflows/update.yml`, `perf/README.md` | 2026-11-23 (`git log -1 --format=%cs -- .github/workflows/update.yml`) | Yes: no internal roadmap document or milestone schedule is stored in this folder. |
| Orientation | Introduces the documentation project, provides setup commands for local development, explains documentation chapter hierarchy and page types, and outlines the architecture of the performance benchmark system. | `README.md`, `CONTRIBUTING.md`, `perf/README.md` | 2026-11-04 (`git log -1 --format=%cs -- perf/README.md`) | No |
| Agent instructions | Directs AI coding agents on project structure, content boundaries, verification commands, version-sensitive documentation rules, and hygiene constraints such as disallowing spelling-only pull requests. | `AGENTS.md`, `src/pages/introduction/agents.mdx` | 2026-09-27 (`git log -1 --format=%cs -- AGENTS.md`) | No |

## Practices worth noting

1. Content ownership partitioning in `AGENTS.md`: Distinguishes authored MDX documentation from generator-owned CLI references, upstream-imported lint documentation, and captured command output. It establishes that generator-owned reference files must never be edited by hand to disagree with the binary, protecting documentation from accidental divergence and preventing churn.
2. Automated weekly upstream synchronization in `.github/workflows/update.yml` and `scripts/gen_output.sh`: A scheduled weekly GitHub Actions job installs the latest nightly Foundry toolchain, checks out matching upstream source, refreshes cheatcode coverage, imports canonical lint documentation, fetches changelog data, regenerates CLI command output, and submits a pull request.
3. Physical external snippets for documentation examples in `CONTRIBUTING.md` and `src/snippets/projects/`: Instead of inlining Solidity code blocks directly in Markdown files, examples are kept as compilable, runnable projects in dedicated folders and pulled into documentation pages using Vocs include directives. This allows examples to be compiled, tested, and validated with Foundry CLI tools.
4. End-to-end browser smoke testing on production builds in `CONTRIBUTING.md` and `.github/workflows/test.yml`: Pull request and push workflows run Playwright browser smoke tests against the compiled production Vocs build using headless Chromium to catch broken links, search hydration failures, console errors, or unhandled runtime exceptions.
5. Dedicated machine-readable retrieval surfaces in `src/pages/introduction/agents.mdx` and `vocs.config.ts`: Publishes a compact index at llms.txt, a complete corpus at llms-full.txt, clean page-level Markdown endpoints, and a Model Context Protocol endpoint so automated agents and external tools can retrieve minimal, high-signal documentation without screen-scraping HTML.

## Stale or misleading records

1. `AGENTS.md`: The commands section instructs contributors to use Bun for installing dependencies, running the local development server, building the documentation, and fetching changelog data. However, `package.json` specifies pnpm as the package manager on line 38 (`"packageManager": "pnpm@11.25.0"`), `pnpm-lock.yaml` is the committed lockfile at repository root (`ls pnpm-lock.yaml`), no Bun lockfile exists (`ls bun.lock*`), and CI workflows in `.github/workflows/test.yml` install dependencies using Vite Plus (`vp install --frozen-lockfile`).
2. `CONTRIBUTING.md`: The overview section states that the book is intended to serve as a guide and reference for Forge and Cast across five named chapters (Getting Started, Forge Guide, Cast Guide, Additional Guides, and Reference). However, `sidebar/sidebar.ts` demonstrates that Anvil and Chisel are separate top-level sections of equal prominence, alongside dedicated top-level sections for Projects, Configuration, and Best Practices.

## Dimensions

- Contribution breadth: many, evidenced by 432 unique author names (`git log --format='%aN' | sort -u | wc -l`), 1,731 total commits (`git rev-list --count HEAD`), and 115 recognized contributors listed in `.all-contributorsrc` (`python3 -c 'import json; print(len(json.load(open(".all-contributorsrc"))["contributors"]))'`).
- Decision authority: a small group, evidenced by `.github/CODEOWNERS` assigning review ownership of all repository files to four maintainer accounts (`cat .github/CODEOWNERS`), all four of whom appear among the most active committers in the project history (`git shortlog -sn --all`).
- Release surface: deployed, continuous deployment to Vercel at getfoundry.sh configured via `vercel.json` and verified with Playwright smoke tests in `.github/workflows/test.yml`.
- Exposure: low, as the repository produces a client-side static documentation website and benchmarking visualization dashboard without multi-tenant authentication, private data storage, or elevated execution privileges.
- Agent role: bounded, evidenced by `AGENTS.md` defining strict constraints on file modification boundaries, validation requirements, and hygiene rules (expressly forbidding spelling-only or grammar-only pull requests), alongside routine automated bots handling weekly dependency updates (`dependabot[bot]`), contributor roster maintenance (`allcontributors[bot]`), and weekly output generation (`github-actions[bot]`).
- Work shape: continuing line, several workflows, and accumulating records. Ongoing documentation maintenance tracks Foundry development along a single main branch, while parallel workflows manage authored prose, automated weekly upstream CLI imports, and performance dashboard tooling, with changelog data in `src/data/changelog.json` accumulating release entries over time.

## Gaps

- Repository settings such as GitHub branch protection rules, required status checks, and merge requirements on the master branch are not visible in this folder.
- Private vulnerability reporting settings and security advisories on the GitHub repository cannot be inspected from local git checkouts.
- Web deployment hooks and environment variables configured in the Vercel hosting project cannot be observed from repository files alone.
- Permissions and membership rosters of the foundry-rs GitHub organization are not recorded locally.

## Audit by the catalog run

Audited 2026-11-26 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 968 stars.

| Draft claim | Check | Result |
| --- | --- | --- |
| 432 authors and 1,731 commits | `git log` | Confirmed |
| `AGENTS.md` gives Bun commands; the project uses pnpm | `package.json` 46, `ls` | Confirmed (line 46, not 38) |
| `CONTRIBUTING.md` describes five chapters; the sidebar has more | read | Confirmed. Minor |
| Four code owners for all files | `cat` | Confirmed; they also merged 84 of the last 100 pull requests |
| No security route | GitHub API | **Corrected:** the organization's `.github` has a `SECURITY.md` (email, 5-day acknowledgment) that GitHub shows for this repository. Private reporting is off |
| Exposure: low | read | Kept; a documentation site |
| Agent role: bounded | read | Kept |
| The study changed no files | `git status` | Confirmed |

**Standing:** counter-example for agent instructions (stale commands reached the reader) and for security reporting (an organization-level route invisible in the clone); illustration for orientation (machine-readable docs for agents). Held for O (now run; see below).

## Followability run

Run 2026-11-26 with Antigravity
(gemini-3.8-flash-high) at the pinned commit. Status SUCCESS, no file
changes. About 95,900 tokens.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides | Four code owners; no charter | Found |
| 2. How a change gets accepted | Issues, style guide, snippets as projects | Found |
| 3. Private security report | Not in the files | Correct for the files, but **missed** the organization-level policy |
| 4. Current and planned work | External project board; weekly sync job | Correct gap |
| 5. What an agent reads first and must not do | `AGENTS.md`; repeats the stale `bun run fetch-changelog` | Found, **with a stale command** |

**O marks:** contribution.
