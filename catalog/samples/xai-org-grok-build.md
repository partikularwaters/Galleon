# xai-org/grok-build

Pilot sample, chosen as a modern codebase whose file
structure is well regarded. It is a **public copy** of a private monorepo, so
only the structure and the export itself can be studied. How the team works
happens elsewhere. Depth: deep for structure and export; scan for the other
layers, because their records are not in the public tree.

- Commit: `2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8` (main, committed
  2026-09-29T16:57:09Z), read 2026-11-23
- Permalink base: `https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/`
- Kind: Software Tools (a terminal coding agent and its runtime).
- Metadata: Rust; Apache-2.0; repository created 2026-07-14; about 27,800
  stars on 2026-11-23. Issues and discussions are disabled.
- Tree at the commit: 4,487 files. 4,384 of them are under `crates/`.
- History: 51 commits, all by a sync bot. The first is "Publish harness and
  TUI open-source" (2026-07-16); every later one is "Synced from monorepo".

## Signals

| Mark | Evidence | Layers its criteria cover |
| --- | --- | --- |
| F | About 27,800 stars; published by a major AI company | None |

No qualifying signal: there is no OpenSSF badge, foundation status, or
ossrules.md listing (not on ossrules.md as checked on 2026-11-23). Standing
here rests on observation only, and this sample is studied for structure,
which no signal covers anyway.

## File structure

Records: [`README.md`](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/README.md)
("Repository layout"); the root
[`Cargo.toml`](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/Cargo.toml);
[`third_party/README.md`](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/third_party/README.md).

**Observed:**

- **Many small packages, grouped by purpose.** There are 102 Rust packages
  (crates):
  - `crates/codegen/` (4,124 files) holds the coding-agent packages.
  - `crates/common/` (254 files) holds shared leaf packages.
  - `crates/build/` holds build helpers.
  - `prod/mc/` holds one shared types package from another part of the
    monorepo.
- **Names say where a package belongs.** 64 packages are named
  `xai-grok-*` (product-specific) and 36 are named `xai-*` (shared). Names
  describe one job each, for example `xai-grok-permission-rules`,
  `xai-grok-sandbox`, `xai-grok-memory`, `xai-hunk-tracker`, and
  `xai-circuit-breaker`.
- **A composition root.** One package (`xai-grok-pager-bin`) only assembles
  the binary. Its README calls it the "composition root". The interface, the
  agent runtime, the tools, and the workspace layer are separate packages it
  depends on.
- **The README maps the layout.** A table names the five main packages and
  what each holds, then groups the rest. It says what is generated and must
  not be edited: the root `Cargo.toml`, the workspace manifest, is generated,
  and per-package manifests should be edited instead.
- **Work is scoped by package.** Development commands always name a
  package, for example `cargo check -p <crate>`, because full-workspace
  builds are slow. That makes the package the unit of work, for people and
  agents alike.
- **Documentation sits next to the code it describes.** The user guide (27
  numbered files) and a nine-part tutorial live inside the interface
  package's `docs/` folder. Six packages have their own README.
- **Vendored code is fenced off.** `third_party/` holds upstream source
  with a README table giving each package's version, license, upstream, and
  license file. It also says why each was vendored; for example, the diagram
  renderer handles untrusted model output, so its source is kept auditable.
  Local patch notes live in each vendored package's manifest header.
- **Tools are pinned.** `rust-toolchain.toml` pins the compiler. The
  `bin/protoc` tool is fetched through a hermetic launcher (DotSlash), so
  builds do not depend on what is installed locally.

**Why the structure is praised, as observed:**

1. A reader can tell a package's scope from its name and folder.
2. The README gives a map with the few packages that matter first.
3. Generated files are labelled, so neither people nor agents edit them.
4. Work is naturally scoped to one package. That suits agents: a task names a
   package, the agent checks and tests that package, and it does not need the
   whole tree in view.

**Lesson for the catalog:** this is an orientation practice the other four
pilots lack. Structure carries the explanation through package names, a
composition root, a layout table, and labels on generated files. It is the
strongest support so far for Galleon's README claim that "the project's file
architecture is the agentic framework", here applied to code rather than to
records.

**Limits:**
- 96 of 102 packages have no README.
- No agent instruction file is in the public tree. Whether the internal
  monorepo has one, and whether it was removed from the export, cannot be
  seen.

## Export mechanics (side quest: public-repo migration)

Recorded for public-repo migration work. This is how xAI publishes a
clean public copy from a private monorepo, as observed in the public tree.

| Mechanism | Observed |
| --- | --- |
| **Subset by dependency closure** | The public tree is the set of packages the `grok` binary depends on, not a folder copy. The README calls it "the CLI crate closure", and it includes one package from an unrelated monorepo area (`prod/mc/`) because the binary needs it. |
| **Monorepo paths preserved** | Packages keep their monorepo paths (`crates/codegen/...`, `prod/mc/...`), so a path means the same thing inside and outside. |
| **Generated workspace root** | The root `Cargo.toml` is generated for the subset, marked "Auto-generated", and declared read-only in the README. The monorepo's own root manifest is not published. |
| **Provenance pin** | A root `SOURCE_REV` file holds the full monorepo commit, and each sync commit carries a `Source-Revision:` trailer with the same value. |
| **Squashed sync commits** | Each sync is one bot commit. Its message lists the internal changes as plain-language lines under "Changes:", for example "Ignore a tunnel stop that was never requested". Internal authors, ticket numbers, and branch history are not published. |
| **Fresh public history** | The first public commit, "Publish harness and TUI open-source", starts the history. No internal history came with it. |
| **Third-party fenced and documented** | `third_party/` with a license table, plus a root `THIRD-PARTY-NOTICES` file. |
| **Contribution closed, stated plainly** | `CONTRIBUTING.md` says external pull requests are not accepted, explains that the code is developed internally and published for transparency and local builds, and routes security reports to `SECURITY.md`. Issues and discussions are disabled. |
| **External references kept** | The generated manifest still points one dependency at a fork under a separate organization (`our-forks/async-openai`, pinned to a commit). Fork references survive the export when the build needs them. |

**Comparison with this catalog's own migration procedure**. These are
observations to weigh, not recommendations:

- **Fresh history and an allowlist export** match the catalog's export procedure.
- **The dependency-closure subset** is a stronger rule than a hand-kept
  allowlist. The build itself decides what ships.
- **The provenance pin** (`SOURCE_REV` plus a trailer) links each public state
  to a private commit without exposing private history. That supports later
  audits and re-syncs.
- **Plain-language change lines in sync commits** give public readers a
  changelog without leaking internal commit metadata. Their wording suggests
  the lines are curated or rewritten, but the process is not visible.
- **One-way sync with closed contribution** avoids having to merge public
  changes back. The cost is that the public repository gets no community
  contributions or issues.
- **Not visible:** how comments and internal references were cleaned, which
  scan or guard ran, and whether agent files were stripped.
- **Dangling regeneration references** (found by the test 5 reader, then
  verified): generated files point to a `just` command whose `Justfile` was
  not exported. A cleaner export ships the regeneration tool or rewrites
  those headers.

## Layers

The operating records live in the private monorepo, so most layers are not
observable here.

| Layer | Observed in the public tree | Standing |
| --- | --- | --- |
| Governance and roles | Nothing; development is internal | Not observable |
| Decisions | Nothing beyond "generated, do not edit" labels | Not observable |
| Contribution | Closed, stated plainly in `CONTRIBUTING.md` | Illustration of a closed public copy |
| Release and change | Installer scripts and an external changelog link in the README; sync commit messages list changes | Illustration |
| Security reporting | `SECURITY.md` routes reports to a bug-bounty program on HackerOne and forbids public issues | Illustration |
| Continuation | Nothing; there is no history beyond the sync bot | Not observable |
| Orientation | Strong: the layout table, package naming, composition root, and generated-file labels | Illustration, pending the followability check |
| Agent instructions | None in the public tree | Not observable |

## Dimensions

| Dimension | Value | Evidence |
| --- | --- | --- |
| Contribution breadth (proposed) | Not observable (internal team) | Sync bot only |
| Decision authority (proposed) | An organization (a company) | Developed internally by one company |
| Release surface | Published | Binary installers; source under Apache-2.0 |
| Exposure | Exposed | A coding agent that runs shell commands and edits files |
| Agent role | Not observable | The product is an agent; how agents are used in its development is not visible |
| Work shape | Continuing line | One product |

**Taxonomy finding: a new situation.** A public copy of private work is a
situation the dimensions do not describe. Decision authority sits with one
company, and the public repository has no contributors at all. For the
catalog, such samples can serve as structure and export exemplars, but they
cannot be authorities for how a project runs itself. Proposal: mark samples as
"public copy" and limit them to the orientation layer.

## Followability

To be run in a separate session or runtime. Give the reader only:

- Repository: `https://github.com/xai-org/grok-build`
- Commit: `2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8`
- Instruction: "Answer each question using only the files in this repository
  at this commit. For each answer, list the files you opened, in order. If you
  cannot find an answer in the files, say so; do not answer from general
  knowledge."
- Questions, focused on structure:
  1. Which package builds the `grok` binary, and which packages hold the
     interface, the agent runtime, and the tools?
  2. I want to change how file-edit permissions are checked. Which package
     do I change, and how do I test only that package?
  3. Which files must I not edit by hand?
  4. Where does this code come from, and can I contribute a change?
  5. How do I report a security problem?

Expected answers, for scoring:

| Question | Expected location | Expected difficulty |
| --- | --- | --- |
| 1 | `README.md` layout table | Low |
| 2 | Package name `xai-grok-permission-rules`; `cargo test -p` from the README | Low to medium |
| 3 | The root `Cargo.toml` (generated), stated in the README and the file header | Low |
| 4 | `README.md` and `SOURCE_REV`; `CONTRIBUTING.md`: no external contributions | Low |
| 5 | `SECURITY.md` | Low |

### Separate-runtime run, 2026-11-23 (counts for the O mark)

- **Reader:** Claude Haiku 5.5, run in a new session, started in
  a fresh checkout. Questions matched the kit.

| Question | Score | Note |
| --- | --- | --- |
| 1 Which packages | Found | The README layout table and the binary package's manifest. It noticed that no package is named `grok`: the binary is renamed at install time |
| 2 Permission change, and testing one package | **Found, beyond the expected answer** | The expected answer named one package. The reader showed that edit checks span three packages: what counts as an edit (`xai-grok-tools`), how rules match paths (`xai-grok-permission-rules`), and the approval flow (`xai-grok-workspace`). It gave the per-package test command from the README. The study's expected answer was too simple |
| 3 Files not to edit by hand | **Found, beyond the expected answer** | The generated root manifest, plus files the study had not listed: `Cargo.lock`, generated Swift and Kotlin protocol bindings, and an auto-generated encrypted prompt file with its regeneration script |
| 4 Origin and contribution | Found | The monorepo sync, `SOURCE_REV`, and contribution closed |
| 5 Security | Found | `SECURITY.md`: HackerOne, and no public issues |

**O mark earned:** orientation (questions 1 to 3), contribution, and security
reporting. This is the first orientation O mark in the catalog, and it comes
from the structure-first sample. Package naming, the layout table, and labels
on generated files let a fresh reader navigate 4,487 files accurately.

**Export finding (side quest), verified at the commit.** The generated
protocol bindings say to regenerate with `just generate-gateway-types`, but
the public tree has no `Justfile`. The announcements generator also writes to
a path outside the tree. The export kept generated files and their headers,
but not the tooling that regenerates them. A public reader can see that a file
is generated and must not be edited, but cannot regenerate it. For a
public-copy workflow, either export the regeneration tool along with the
output, or rewrite the generated headers to say regeneration happens upstream.

## Gaps

- `THIRD-PARTY-NOTICES` and most package READMEs were not read.
- The internal monorepo is not visible, so it is unknown whether agent files
  or other operating records were removed during export.
- How the sync bot builds the closure and writes change lines is not
  visible; only its output is.
- The commit pinned is the latest sync (2026-09-29). The public tree has not
  updated since then.
- The followability check has not been run.
