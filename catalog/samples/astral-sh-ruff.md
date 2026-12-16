# astral-sh/ruff

Batch 1 sample (candidate 16), drafted by DeepSeek (chat, web search
on) in two passes on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Pass 1 returned the blank template; a step-by-step correction in the
same conversation produced the study. Gate note on file.

- Commit: 1c3067871d09b97268840b99f1e051011dfe3035, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/
- Kind: Software Tools; a command-line Python linter and code formatter written in Rust
- Metadata: Rust; repository created 2022-08-09; 51,885 stars and 2,859 forks as of 2026-12-07 (F)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API listing holds 500 entries across five full pages, the sixth empty; the count includes at least one bot account (renovate[bot])
  - Decision authority: a small group; evidence: CONTRIBUTING.md requires prior discussion and strong consensus from the ruff team for features (gate-verified wording), rule proposals need a maintainer to apply the needs-design label, and pull requests are reviewed by a maintainer
  - Release surface: published; evidence: the README documents pip and pre-commit installation, and CHANGELOG.md records the 0.17.6 release
  - Exposure: low; evidence: the README and AGENTS.md describe a local command-line linter and formatter, with no network service or hosted data store
  - Agent role: routine; evidence: AGENTS.md supplies repository-wide workflow, test commands, review rules, and code conventions, and CLAUDE.md redirects to it
  - Work shape: several workflows; evidence: rule proposals, preview stabilization, release versioning, pull request review, and agent-led code changes each have separate records

## Signals

C: ossrules.md lists the project (https://ossrules.md/astral-sh/ruff; patterns behavioral-conditioning, scope-layering, generated-file-guard, skill-routing; four tracked skills). Its analysis was evaluated on 2026-09-17 against an earlier AGENTS.md revision; its summary (a Rust workspace guide covering environment traps, Markdown tests, a ty-specific section, security review routing) still matches the pinned file, whose review rules the gate verified directly. The mark covers the agent-instructions layer.

OpenSSF Best Practices badge: not verified in this pass. No foundation status.

The remaining layers stand as Illustration.

## Layers

### Decisions

Records: [docs/rule-proposals.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/docs/rule-proposals.md) (the rule proposal process, including maintainer labeling with needs-design and the required design components; last changed 2026-11-24); [CONTRIBUTING.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/CONTRIBUTING.md) (contribution gates: prior discussion, needs-decision and needs-design labels, maintainer review, new rules added in preview; last changed 2026-12-04); [docs/preview.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/docs/preview.md) (preview mode and how preview rules are selected); [docs/versioning.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/docs/versioning.md) (the versioning policy: new rules start in preview and promotion to stable happens at a minor release; last changed 2026-06-23)

Practice: A rule starts as an issue. A maintainer decides whether it merits design work and applies needs-design. The proposal then needs a name, category, documentation sections, and examples. Accepted rules are implemented in preview first, and promotion to stable follows the versioning policy and may be batched. Feature pull requests without prior discussion can be closed immediately. No separate decision register appeared in the root or docs listings; the decision work is carried by policy documents and issue labels.

Why it seems to work: The project separates the decision to accept a rule from the implementation work, and it uses preview mode as a bounded feedback period before stable adoption. Maintainer gatekeeping and prior discussion prevent surprise features in a tool with a large external rule surface.

Scale fit and cost: The model fits a project with many contributors and many rules. It costs maintainer triage time, issue labeling, repeated design review, and release coordination for batched promotions.

Currency: Current. CONTRIBUTING.md changed on 2026-12-04 and rule-proposals.md on 2026-11-24, against a head dated 2026-12-06; versioning.md is a standing policy, last changed 2026-06-23.

### Agent instructions

Records: [AGENTS.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/AGENTS.md) (a long repository guide with contribution checks, pull request conventions, code review rules, test commands, mdtest authoring rules, ty-specific guidance, and development prohibitions; last changed 2026-12-04); [CLAUDE.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/CLAUDE.md) (its whole content is the include line for AGENTS.md, gate-verified verbatim)

Practice: The agent guide tells agents to check for duplicate work before starting and before opening a pull request (gate-verified: it links CONTRIBUTING.md's avoiding-duplicate-work section). It gives exact test commands for the workspace, specific crates, mdtests, and Clippy. It requires reviewing generated snapshots rather than editing them by hand. It defines review behavior, gate-verified in substance: be deliberately nitpicky, order findings by severity, cite files and lines, distinguish blockers from non-blocking improvements, and do not apply agent-only workflow rules to human authors. It also contains code conventions: avoid panic and unwrap patterns where possible, prefer let chains and let guards, use #[expect()] over #[allow()], keep Rust imports at the top of files, run prek on changed files, and regenerate generated files after changing configuration, CLI arguments, or lint rules. The guide routes agents to repository threat models for security reviews and to local skills under .agents/skills for ty workflows.

Why it seems to work: A single AGENTS.md is the source of truth, and CLAUDE.md avoids duplication by redirecting to it. The guide mixes commands, review expectations, prohibitions, and routing to specialized records, so an agent can act without guessing at project conventions.

Scale fit and cost: This pays off in a repository with many contributors and multiple code areas, especially where agents need exact test and generation commands. The cost is upkeep: command changes, crate changes, and policy changes all require editing the guide, and a stale guide can send agents down the wrong path.

Currency: Current. AGENTS.md last changed on 2026-12-04, after the 0.17.6 release dated 2026-11-19, and the head is dated 2026-12-06. The guide contains the project's working procedures, so later activity is the activity it describes, and it has kept pace.

### Contribution, scan level

Records: [CONTRIBUTING.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/CONTRIBUTING.md); [AGENTS.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/AGENTS.md)

Practice: CONTRIBUTING.md explains labels, first-time-contributor routes, duplicate-work checks, the AI policy requirement, local agent skills, testing, and pull request conventions. AGENTS.md repeats the duplicate-work route and adds agent-facing review and code rules.

### Orientation, scan level

Records: [README.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/README.md)

Practice: The README gives the project description, install routes, rule count, editor integration links, and a statement that Ruff is backed by Astral. It last changed on 2026-11-19.

### Release and change, scan level

Records: [CHANGELOG.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/CHANGELOG.md); [BREAKING_CHANGES.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/BREAKING_CHANGES.md); [docs/versioning.md](https://github.com/astral-sh/ruff/blob/1c3067871d09b97268840b99f1e051011dfe3035/docs/versioning.md)

Practice: The project keeps a changelog (last changed 2026-11-19), a breaking-changes record, and a versioning policy that ties minor releases to stable-rule promotions and breaking changes.

- Followability: not run in this pass.
- Observed vs claimed: Observed, Ruff is a Rust command-line linter and formatter; decisions run through rule proposals, maintainer labels, preview mode, and the versioning policy; agents receive a detailed AGENTS.md and a CLAUDE.md redirect. Claimed, the README says Ruff is "backed by Astral" and advertises over 900 built-in rules, and docs/preview.md says preview mode exists to collect community feedback and increase confidence before wider adoption; those are the project's descriptions, kept out of the layer evidence.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. Governance and roles, security reporting, and continuation were not studied in this pass. The OpenSSF Best Practices badge was not checked.
