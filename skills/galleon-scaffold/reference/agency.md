# Conditional full arrangement

galleon-scaffold proposes a full arrangement only when the observed job warrants it. This file names no tree. It asks which capabilities the job needs. The project picks a name and home for each one it keeps. A proposal stays liquid until the user approves it.

## Capability questions

Ask each question about the actual job:

- Does the work need a canonical authority and a router?
- Does it need a planning record?
- Does it need a work record per independent job?
- Does it need an acceptance record?
- Does it need an evidence record?
- Does it need a memory entry?
- Does it need an operation journal?

Keep an element only when the job answers yes. The project names it and picks its home. Omit the rest.

## Evidence first

Find conventions in this order. Stop at the first source that answers. Where substantial evidence exists, the proposal follows it.

1. The project's code-conventions file or equivalent: a style guide, naming guide, or the conventions in contributor docs. Read only that file.
2. The canonical authority and router: the project's `AGENTS.md` and `CONTEXT.md` equivalents. Extract stated naming and ownership conventions from those files only.
3. A names-only listing: file and folder names, no contents. Skip `.git`, dependency, generated, and vendored trees. Take patterns from the names.

If none settles a convention, label it an assumption in the proposal. With no substantial evidence, propose the smallest shape that does not collide with the project's terms, conventions, and patterns. Use the project's own vocabulary. This step never reads the whole repository.

## Levels, not a skeleton

Propose one level. The accepted shape from galleon-structure and the project's rules decide the rest.

1. **Level 1, one focused change record.** One owner does the work and evidences it, and a checker checks it. Selection test: a single change with a checker that can read the record.
2. **Level 2, a separate evidence record.** Selection test: repeated jobs, or the checker differs from the doer.
3. **Level 3, independent decision, execution, and evidence owners.** Selection test: repeated independent jobs with distinct read and write contracts.

Omit unused roles.

## Before creation

Nothing is created until the proposal states all of the following:

- purpose and first job;
- why each retained owner needs an independent read or write contract;
- the smaller alternative considered;
- exact files and contents;
- routing, a collision inventory, acceptance, and checks.

Creation of approved missing paths is scaffold work. Changes to existing structure run through the accepted mapping procedure in [import.md](import.md).

## Content principles

- **Authority.** Purpose, router, owners, protected paths, human decisions, and stopping rules. An alias points at the canonical authority and never becomes a content twin.
- **Planning.** Identity, purpose, inputs with provenance, scope and non-goals, existing owners, chosen shape and smaller alternative, exact writes, checks, recovery, required acceptance, and unresolved inputs.
- **Work.** Purpose, bounded inputs, exact writes and protected paths, process, checks, outputs at declared homes, stopping and recovery rules, and the human boundary.
- **Acceptance.** Append-preserved human decisions on the exact reviewed bytes. Never prefilled. Evidence cannot accept itself.
- **Memory.** Capture and restoration rules, one authoritative home per fact, stale-state checks, continuation, and next action. The project picks compact, separated, or linked form from its evidence and scale.
- **Operation.** Only for mappings that need a journal: writes and preimages, units, owners, references, baseline, recovery, and later-edit protection. Never empty folders or stages.

## No format dependencies

The project's own acceptance representation and record formats are used as they stand. Nothing here requires a bundle, a release schema, or a companion repository command. Invented headers and second formats stay out.

## Honesty

Acceptance comes from human decisions on exact reviewed bytes. Readiness evidence comes from real capture, fresh restoration, and drift observation later. Code and outputs stay at their native project paths.
