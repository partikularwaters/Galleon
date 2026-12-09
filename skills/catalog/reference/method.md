# Sampling and study method

In use across Wave 2 and the follow-up studies. Based on the Wave 1 draft
(2026-11-23), updated with Madrid's adopted changes on 2026-11-24,
2026-11-26, and 2026-11-27.

## Units

- **Sample:** one repository, read at one commit, recorded in one sample file.
- **Entry:** one practice in one layer, such as "decision log for a small team".
  It is written from two or more samples and is what a guide actually reads.

The catalog is organized by entry because a guide arrives with a gap, and the
gap names a layer. Samples are evidence behind entries, not reading material
for the guide.

## Selection

### Where candidates come from

The handed-off exemplar search (`../BRIEF-exemplar-sourcing.md`, now running
with Gemini) supplies the candidate pool. This run takes no candidate on trust.
Before a candidate becomes a sample, it is re-read at a pinned commit, and every
claim used is observed again. See "Intake of sourced candidates" below.

### Inclusion

A candidate becomes a sample when all of these hold:

1. **It is real.** The repository is public, and the practice records are in
   use, not a template or a demonstration repository. Templates can still be
   cited, but only as illustrations.
2. **It has a signal, or it is held for followability.** At least one
   authority signal from the graduation, badge, or curated-by groups is
   present, or the followability check passes. Fame alone does not qualify.
   A real, current candidate with no signal, the normal case for mid-tier
   projects, enters the pool as **held for O**. Its readers run in a batch,
   and its layers stay illustrations until they do.
3. **It is current.** The layer's records changed within the period the
   project was active, so they were not written once and abandoned. See
   "Currency check".
4. **It fills a gap in the matrix.** The sample adds a kind, scale, or layer
   the catalog lacks. When the sample matrix is already full, a candidate with
   a stronger signal can replace a weaker one.

### Balance rules

- At least a third of samples per layer have one or a few contributors
  (`Contribution breadth: one` or `a few`) and one-person decision
  authority (`Decision authority: one person`). Adopted 2026-11-27 to match
  the split collaboration dimensions.
- No more than half of samples per layer come from a single foundation.
- Each entry cites samples from at least two different kinds, unless the
  practice is specific to one kind; the entry then says so.
- The calibration step adds mid-tier samples. These are active projects with
  modest adoption and no foundation status.

## Study depth

| Depth | Used for | What is read | Rough effort |
| --- | --- | --- | --- |
| Scan | Intake and rejection | Repository metadata, file tree, which layer files exist by name, and the content search (see "Finding records") | Minutes |
| Standard | Calibration and Wave 2 | The layer's files in full, the routes between them, the currency check, and the followability check | About an hour per sample |
| Deep | Pilots | Standard, plus how the layer's records evolved, read from file history, and whether practice matches the written rule (for example, whether recent decisions actually appear in the decision log) | Several hours per sample |

The pilots run deep so the calibration step can tell what standard depth
loses.

### Finding records

Calibration showed that file names are not enough. Every scan does three
things:

1. **Search by content, scoped to prose.** Search the contents of
   documentation, policy, and guide files (`*.md`, `*.rst`, `*.txt`, and
   extensionless files such as `NEWS` or `RELEASING`) for role, decision,
   plan, and security terms: maintainer, BDFL, steering, decide, decision,
   deprecat, roadmap, planned, governance, security, and vulnerab. Exclude
   license files, lock files, generated files, and source code. Calibration
   found that an unscoped search returns 45 to 89 noisy hits per repository.
   The scoped search found the decision records of four samples that a name
   scan reported as missing (mise, nuqs, libtmux, and python-progressbar).
2. **Classify by content, not by name.** Read a record before assigning its
   layer. An agent guide counts for the agent-instructions layer only if it
   contains instructions. python-progressbar's `AGENTS.md` held a memory
   plugin's output instead.
3. **Record repository settings that hold a practice.** Some practices live
   in settings, not files. For example, dateutil has private vulnerability
   reporting turned on, and no file says so. Record each as an observation:
   "route exists, undocumented in files". For followability it is a gap,
   because a reader of the files cannot find it. For the catalog it is a
   practice, labelled as held in settings.
4. **Search source and packaging files for deprecation schedules only.**
   Search source code and packaging metadata (such as `pyproject.toml`,
   `package.json`, or `Cargo.toml`) for `deprecat`, and read each hit only
   for a date, a version that introduced it, or a version that removes it.
   Record the schedule under decisions or continuation. Added after Wave 2
   batch 1: QuantEcon schedules removals for v1.0 in docstrings and package
   metadata, which the prose search missed and a fresh reader found.
5. **Check the pull-request merge record and organization `.github` repository (auditor step).**
   Delegated study drafts read only the local clone and cannot reach the
   GitHub API, so the auditor runs two checks per sample: who merged the
   last 100 pull requests (to separate written governance from actual merge
   authority), and whether the parent organization's `.github` repository
   holds an inherited policy (such as `SECURITY.md`) that is invisible in a
   clone. Added 2026-11-26 after Wave 2 batch 3.

## The sample record

One file per sample, `catalog/samples/<owner>-<repo>.md`, with these fields:

```text
# <owner>/<repo>

- Commit: <full SHA>, read <date>, at depth <scan, standard, or deep>
- Kind: <kind>; <one-line reason from observed traits>
- Dimensions:
  - Contribution breadth: <value>; evidence: <observed trait, with path or count>
  - Decision authority: <value>; evidence: <observed trait, with path or count>
  - Release surface: <value>; evidence: ...
  - Exposure: <value>; evidence: ...
  - Agent role: <value>; evidence: ...
  - Work shape: <value>; evidence: ...
- Metadata: <language, framework; for search only>
- Signals: <mark>: <evidence>; ...
- Layers:
  - <layer>: <permalinks at the commit>
    - Practice: <what the records do, in our own words>
    - Why it seems to work: <observed reason>
    - Scale fit and cost: <where it pays off, and what it costs to keep up>
    - Currency: <last change to these records vs recent activity>
- Followability: <result, see below>
- Observed vs claimed: <what the files show, kept apart from what the project says about itself>
- Gaps: <what could not be checked>
```

Permalinks use the commit form
(`https://github.com/<owner>/<repo>/blob/<sha>/<path>`), so the evidence does
not drift.

## The archive

At study time, save an exact copy of every file the study cites as evidence
into the run's archive, at `archive/<owner>-<repo>/` inside the run folder,
each file at the same path it holds in its repository. Beside the copies, one
`PROVENANCE.md` per sample records the source link, the pinned commit, and
the date copied and studied. The copies are exact: no edits, no added
headers. Observations live in the study record, not in the copies.

The archive never ships. Entries keep their links. If a link dies, the entry
gains one line: archived copy held, studied at this commit on this date.
Later checks read the archive first, and go back to the web only for what
the archive does not hold. Adopted by Madrid on 2026-12-07.

## Authority and illustration

Standing is judged **per layer**, not per project. This was adopted by Madrid
on 2026-11-23 after the curl pilot showed why: a gold badge covered three of
eight layers, and the project's stale roadmap would otherwise have counted as
an authority.

Each layer of a sample, and each claim that cites it, carries one standing:

- **Authority:** the layer's practice is backed in one of two ways:
  - a signal whose criteria cover that layer (see "Which layers each signal
    covers"), plus a passing currency check;
  - a passing followability check for that layer.

  Entries lead with authorities.
- **Counter-example:** a record that fails the currency check or misleads a
  reader. An entry may cite it to show what goes wrong.
- **Illustration:** a real project, template, or document that shows the shape
  of a practice but lacks a signal or fails the currency check. Entries may use
  illustrations, labeled as such.
- **Synthetic:** an invented example, such as Galleon's own. It never counts as
  evidence.

## Signal marks

Every authority claim carries one or more marks. Per premise decision 4, both
fame and craft signals are kept.

| Mark | Signal | Evidence recorded |
| --- | --- | --- |
| G | Graduation: CNCF graduated or incubating, Apache top-level, or a comparable foundation status | Foundation, level, and the source page |
| B | OpenSSF Best Practices badge | Level, and the badge URL |
| C | Curated by others, such as ossrules.md or the FOSS Governance Collection | The collection, and the entry link |
| F | Fame, such as stars, adopters, or product recognition | Figure and date; supporting evidence only |
| O | Observed followability, from this catalog's own check | Result, reader model, and date |

### Which layers each signal covers

A signal makes a layer an authority only when the signal's own criteria
require that layer. Fame (F) covers no layer.

| Signal | Layers its criteria cover | Source |
| --- | --- | --- |
| CNCF graduation (G) | Governance and roles, decisions, contribution, release and change, security reporting, continuation (public roadmap) | `cncf/toc` graduation application template v1.6 |
| Apache top-level (G) | Governance and roles, decisions, contribution, release and change, security reporting, as a self-assessment guide rather than a requirement | Apache maturity model v1.4 |
| OpenSSF passing (B) | Contribution, release and change, security reporting | bestpractices.dev passing criteria |
| OpenSSF silver and gold (B) | Everything passing covers, plus: governance and roles (`governance`, `roles_responsibilities`, `access_continuity`); decisions, only as part of `governance`; continuation (`documentation_roadmap`: a roadmap for at least the next year); orientation (`documentation_architecture`, `documentation_quick_start`, `documentation_current`). Gold adds documented review standards (`code_review_standards`) and small tasks for newcomers (`small_tasks`) | bestpractices.dev criteria pages 1 and 2, fetched 2026-11-23, no version shown |

Badge levels are earned through the project's own answers. Whether and how
bestpractices.dev checks those answers was not verified in this run. A badge
therefore says the project claims these practices, and the currency check is
what tests the claim.
| ossrules.md listing (C) | Agent instructions | ossrules.md |
| FOSS Governance Collection listing (C) | Governance and roles, if the listed document is the one cited | fossgovernance.org |
| Observed followability (O) | Only the layers whose questions passed | This method |

## Followability check

This adds the O mark, per Wave 0 decision 2. It tests the one property no
external signal measures: whether a fresh reader can find their way using the
project's records alone.

**Protocol (pilot version):**

1. The reader runs in a separate runtime, never as a subagent of the catalog
   run. Either Madrid runs it by hand, or the catalog run launches it in
   Antigravity CLI through `followability/run-reader.sh`. That script
   downloads the repository at the pinned commit into a folder outside this
   repository and starts a fresh read-only session there. The reader gets no
   access to this catalog, the catalog run's conversation, or Galleon. Each
   result names the reader's product and model.
   **Known limit:** an Antigravity reader still loads the global
   instructions in the home folder of the machine it runs on, because its
   sign-in lives there too and a separate home cannot authenticate (tested
   2026-11-24). On this machine those instructions shape the answer's format
   only. The reader rules now ask for answers alone; a fully clean reader
   means Madrid running one by hand in a fresh account.
2. Ask five questions in plain words:
   1. How does a decision get made here?
   2. How would I get a change accepted?
   3. How do I report a security problem?
   4. What is the project working on now?
   5. Where should someone new start reading?

   Skip any question whose layer does not apply under the sample's dimensions.
3. Record, for each question:
   - the files the reader opened;
   - whether its answer matches what this run observed in the records;
   - how many files it had to open.
4. Score each question: **found**, **partial**, or **not found**. The O mark
   requires that every applicable question is found or partial, with at least
   half found.

**Limits:**
- The result depends on the reader model and on how the repository was
  delivered to it, so every O mark names both.
- An agent reader is not a human newcomer. The mark says so and claims nothing
  about human experience.
- The check measures whether records can be found and followed, not whether
  the practice is good.

## Currency check

For each layer studied, compare the date of the last change to its records with
the project's recent activity: merged changes, releases, and new decisions
visible elsewhere. A layer is **current** when its records changed after the
activity they describe. For example, the newest release appears in the release
notes, and the newest maintainer appears in the maintainer list. It is
**stale** when activity has moved on and the records have not. This adapts the
CNCF requirement that governance be "kept current with real activity".

## Writing an entry

One file per entry, `catalog/entries/<layer>/<slug>.md`. Each entry:

- states the gap it answers, and the dimension values it fits;
- describes the practice in our own words: what it is, why it works, scale fit,
  cost, and when something smaller is enough;
- cites its samples by permalink, each with its signal marks and standing;
- names one alternative form of the practice and when to choose it;
- stays under about 600 words, so a guide can read it on its own when the gap
  calls for it. This follows the *Evaluating AGENTS.md* finding that more
  context can hurt;
- carries no copied code or excerpts.

The 600-word limit is a starting figure. The pilots should check it against
what an entry actually needs.

### Using entries and Galleon recommendation paths

- A Galleon recommendation path may be proposed only when the gap it answers
  is part of the user's named gap, and the project has no existing contract
  covering that gap.
- Where the project already covers the gap, the recommendation is not
  proposed; the existing contract is named instead.
- First instance: `galleon-paths/memory.md` (decision 8, 2026-11-27, after
  the success test).

## Intake of sourced candidates

For each candidate from the Gemini search:

1. Map its fields onto the sample record. Mark any field it lacks as a gap;
   never fill it by inference.
2. Confirm that the repository and commit exist through the authenticated
   GitHub API. If the commit is missing, use the current head and record the
   change.
3. Scan it. Reject it with a one-line reason if it fails inclusion.
4. Treat its practice notes as leads to check, not evidence. Every claim the
   catalog makes is re-observed at the pinned commit.

## Success test (decision 5)

After the pilot entries exist, and before Wave 2, the plan is to compare
Galleon's output with and without the catalog. The plan:

1. Pick two or three disposable projects with a real, named gap, of different
   kinds and scales. Use synthetic projects or sandbox copies, never originals.
2. Run the same Charter request twice per project: once with Galleon alone, and
   once with Galleon plus the relevant catalog entries made available. Use the
   same model and settings in both runs.
3. Compare the proposed contracts on these points:
   - fit to the project's dimensions;
   - smallest adequate arrangement;
   - specificity;
   - whether the proposal rests on cited real practice.

   A reviewer who does not know which run produced which output records a
   preference and a reason.
4. Report the results with their limits. Passing evidence is not acceptance;
   Madrid decides.

## Proposed catalog layout

```text
catalog/
  prior-work.md
  taxonomy.md
  method.md
  samples/<owner>-<repo>.md
  entries/<layer>/<slug>.md
```

`samples/` and `entries/` are created only when the first pilot sample and
entry exist. A router file is added only once there are enough entries that a
guide needs one to find its way.
