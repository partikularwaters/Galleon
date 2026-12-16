# ghostty-org/ghostty

Batch 1 sample (candidate 6), drafted by DeepSeek (chat, web search on)
in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 60ed54bedd121fa2b40b4845a2226c564d00e56e, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/
- Kind: Application Software; a terminal emulator with a native GUI and an embeddable C and Zig library
- Metadata: Zig and native platform UI; repository created 2022-03-29; about 64,956 stars and 4,020 forks as of 2026-12-06
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API's first page (100 entries) is full, so at least 100 distinct people
  - Decision authority: one person; evidence: CODEOWNERS, a prose document in the CODEOWNERS file, states the project follows a BDFL model with @mitchellh as BDFL holding the final say in all decisions (gate-verified wording)
  - Release surface: published; evidence: the README calls Ghostty stable and links a Download route
  - Exposure: low; evidence: the README describes a native GUI application or embeddable library, not a hosted network service
  - Agent role: bounded; evidence: AGENTS.md limits agents to build, test, formatting, and review tasks and forbids creating issues or pull requests (gate-verified: "Never create an issue." and "Never create a PR." appear verbatim)
  - Work shape: several workflows; evidence: CODEOWNERS lists separate font, GTK, localization, macOS, packaging, renderer, shell, and terminal subsystems, each with its own maintainers

## Signals

C (curated): ossrules.md lists this project, https://ossrules.md/ghostty-org/ghostty, with patterns contribution-etiquette, hard-prohibition, and verification-matrix, covering the agent-instructions layer. The listing was evaluated on 2026-09-14 against an earlier revision of AGENTS.md; the current file at the pinned commit (last changed 2026-10-27) still carries the prohibitions the listing describes, verified directly at the gate.

OpenSSF Best Practices badge: no project for ghostty was found on bestpractices.dev in the sources checked.

Foundation status: none.

The agent-instructions layer therefore carries a verified signal; the remaining layers stand as Illustration.

## Layers

### Governance and roles

Records: [CODEOWNERS](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/CODEOWNERS) (a prose governance document kept in the CODEOWNERS file: the subsystem maintainer model, maintainer responsibilities, and how one becomes a maintainer); [CONTRIBUTING.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/CONTRIBUTING.md) (the vouch gate for first-time contributors); [AI_POLICY.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/AI_POLICY.md) (states maintainers are exempt from the outside-contributor AI rules); [.github/VOUCHED.td](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/.github/VOUCHED.td) (the current vouch list)

Practice: CODEOWNERS gives final authority to @mitchellh as BDFL and delegates subsystem authority to maintainers by mutual agreement. Subsystem maintainers can approve or reject pull requests, moderate their areas, and make roadmap and design decisions for their subsystems, with the BDFL able to override. New maintainers are proposed by the community and decided by the BDFL together with existing maintainers. CONTRIBUTING adds a vouch system: first-time contributors must open a Vouch Request discussion, and unvouched pull requests are closed automatically. The pinned head commit is itself the vouch bot's update to VOUCHED.td, so the gate is visibly running.

Why it seems to work: Final authority is unambiguous while day-to-day decisions are delegated to named subsystem maintainers. The vouch gate gives maintainers a low-cost checkpoint before outside code reaches review.

Scale fit and cost: The model fits a project with many platform and subsystem boundaries because each area has a responsible group. The cost is continuing maintainer recruitment, vouch moderation, and BDFL availability for overrides or disputes.

Currency: Current. CODEOWNERS last changed 2026-08-15, CONTRIBUTING on 2026-04-19, AI_POLICY on 2026-02-03, and VOUCHED.td on 2026-12-06, the pinned head commit itself.

### Decisions

Records: [README.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/README.md) (the roadmap and status table); [CONTRIBUTING.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/CONTRIBUTING.md) (how discussion becomes an actionable issue); [CODEOWNERS](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/CODEOWNERS) (assigns design and roadmap decisions to subsystem maintainers under the BDFL)

Practice: The repository has no separate ADR, RFC, or decision-register file in the root tree or .github tree. Decisions are made through GitHub discussions and issue triage, with accepted feature issues representing scoped decisions. The README roadmap records the high-level plan and marks steps complete or incomplete but gives little reasoning. CODEOWNERS supplies the authority rule for subsystem design and roadmap decisions.

Why it seems to work: GitHub discussions and issues keep decision traffic close to the work, and the roadmap gives outsiders a simple status view. The model avoids maintaining a second decision log, but the reasons behind decisions are not kept as repository records.

Scale fit and cost: This fits a fast-moving project that already uses discussions heavily. The cost is traceability: a reader cannot reconstruct from repository files why most decisions were made.

Currency: Current. README last changed 2026-11-07, CONTRIBUTING on 2026-04-19, and CODEOWNERS on 2026-08-15, while the project had commits on 2026-12-06.

### Agent instructions

Records: [AGENTS.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/AGENTS.md) (41 lines: build, test, and formatting commands plus issue and PR rules); [AI_POLICY.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/AI_POLICY.md) (disclosure, human-understanding, and media rules); [HACKING.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/HACKING.md) (routes contributors to AGENTS.md and the agent commands); [.agents/commands/review-branch](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/.agents/commands/review-branch) (a review prompt that forbids writing code); [.agents/skills/writing-commit-messages/SKILL.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/.agents/skills/writing-commit-messages/SKILL.md) (commit message style)

Practice: AGENTS.md tells agents how to build and test Zig and libghostty-vt, how to format Zig and Swift, and which directories hold the shared core, macOS app, and GTK app. It explicitly says never create an issue and never create a PR, and it prescribes what to do instead if the user asks for either. AI_POLICY requires disclosure of the tool and extent of AI assistance, requires a human who fully understands the code, bans AI-generated media, allows maintainers to use AI at their discretion, and provides for a public denouncement list. HACKING.md points to AGENTS.md and vetted prompts in .agents/commands. The review-branch command says to produce only a review summary and not write code. The commit-message skill defines subsystem prefixes, subject style, references, and workflow.

Why it seems to work: The instructions are short, command-oriented, and routed from HACKING.md. They give an agent enough to build, test, and review without granting authority to open issues or pull requests. The AI policy sets a social boundary around disclosure and human understanding.

Scale fit and cost: The files are cheap to keep and easy for agents to load. The cost is moderation and social friction from the denouncement and honeypot rules, and the rules depend on maintainers enforcing them.

Currency: Current. AGENTS.md last changed 2026-10-27, HACKING.md on 2026-11-26, AI_POLICY.md on 2026-02-03, the commit-message skill on 2026-08-09, and review-branch on 2025-12-16.

### Orientation, scan level

Records: [README.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/README.md) (product, download and documentation routes, roadmap); [HACKING.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/HACKING.md) (build and development setup)

Practice: The README is the front door and routes readers to the website, CONTRIBUTING, and HACKING. HACKING covers cloning, dependencies, build commands, and linting. Both are linked from the repository front page.

### Contribution, scan level

Records: [CONTRIBUTING.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/CONTRIBUTING.md) (the vouch system, discussion categories, issue triage, pull request expectations, denouncement); [AI_POLICY.md](https://github.com/ghostty-org/ghostty/blob/60ed54bedd121fa2b40b4845a2226c564d00e56e/AI_POLICY.md) (AI contribution rules)

Practice: Outside contributors must be vouched before pull requests are accepted. Issues are for actionable work; feature discussion happens in GitHub discussions. AI use must be disclosed and understood by a human.

### Security reporting, scan level

Records: No SECURITY.md exists at the repository root or in .github at the pinned commit (gate-verified), and the GitHub security policy page states that no security policy was detected.

Practice: No repository-held security reporting route was found in this pass.

- Followability: not run in this pass.
- Observed vs claimed: The files show a BDFL-led, subsystem-maintainer project with a vouch gate, strict AI disclosure rules, and no standalone decision or security policy file. The project claims it is stable and used by millions, and AI_POLICY claims that AI is welcome as a tool while strict rules apply to outside contributors.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. The full contributor count beyond the first API page was not enumerated. The release and change layer was not studied in this pass. The absence of ADR, RFC, or decision-register files is based on the opened root and .github trees, not on a full history search.
