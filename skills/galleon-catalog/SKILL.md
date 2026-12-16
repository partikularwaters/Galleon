---
name: galleon-catalog
description: Answer a caller's named gap with fitting studied options, observed practice beside one Galleon recommendation. Other skills invoke it on demand; it is not a stage.
---

# Catalog

This skill answers one question: which studied options fit a named gap in this project. Other skills invoke it on demand. It runs read-only, returns its options, and leaves the choice to the user. It is not a stage in the structure, scaffold, audit chain. It never blocks the caller. If the catalog is unavailable, the caller says so and continues with project rules and any Galleon recommendation alone.

Companion files beside this skill: [reference/method.md](reference/method.md), [reference/snapshot.md](reference/snapshot.md), and [entries/](entries/).

## Invocation

The caller names two things:

- **The gap.** One practice the project lacks, such as no record of how decisions get made.
- **The project situation, as far as the caller collected it.** The six dimensions are contribution breadth, decision authority, release surface, exposure, agent role, and work shape. Project kind is a separate retrieval key, not a dimension. The caller names the values it collected and marks the rest uncollected; it does not invent a value to complete the set.

Entries state only the dimension values they fit, so fit is judged on those dimensions. The catalog returns options that fit the collected values, and names any uncollected dimension an entry's fit depends on as UNKNOWN instead of assuming it. The user chooses among the options. The catalog proposes nothing the caller did not name.

Example invocation, with a placeholder instead of a project fact: gap: no record of how decisions get made; collected dimension: decision authority is <collected value>; uncollected dimensions: contribution breadth, release surface, exposure, agent role, and work shape. The catalog returns options that fit the collected decision authority value, and the catalog names fit that depends on an uncollected dimension as UNKNOWN. The example shows the form of an invocation only, and the example is not a studied option and not evidence.

## Option kinds

Two option kinds stand side by side where an entry answers the named gap:

- **Observed practice.** A practice from real projects, labeled authority, illustration, or counter-example, carrying its marks (G, B, C, F, O) as the entry records them.
- **Galleon recommendation.** One refined path per gap, labeled "Galleon recommendation", read from the entry that names the gap. Where the entry labels no recommendation, say so plainly and return observed practice alone; never invent the recommendation to fill the pair. A standalone path document, where one exists, is linked from its entry at the catalog home.

A Galleon recommendation is proposed only when the gap is part of the user's named gap and the project has no existing contract covering that gap. Where an existing contract covers the gap, the catalog names that contract in place of a recommendation.

## Lookup order

1. Read the bundled snapshot in `entries/` by default.
2. Freshness probe, only when declared and user-approved: fetch the upstream `snapshot.md` from the live home at the resolved ref (latest release tag by default; branch head only when declared). Compare the catalog revision identifier and per-entry hashes. Report current, newer studies available (changed and new entries listed), or unreachable with freshness UNKNOWN.
3. Fetch changed or new entries only on approval, at the pinned catalog revision from the probe. Verify each against its upstream hash before use, and cite the source path, catalog revision identifier, and hash in the answer. Fetched entries are held for this answer only. They are not written into the bundle; rebuilds refresh the bundle.
4. When the live home is unavailable, the user does not approve the check, or there is no network, read the bundle and mark freshness UNKNOWN when it cannot be checked.
5. Never fetch silently.
6. Treat the bundle as a pinned snapshot. Rebuilds refresh it. Hand edits never do.

## Snapshot discipline

`reference/snapshot.md` records the source path, the catalog revision identifier, the copy date, and a hash per entry. Hashes are SHA-256, and the per-entry hashes are the authority: a reader can verify the bundle from the public repository alone, without access to any private source. When a bundled entry's hash does not match the snapshot, flag the entry stale and say so in the answer. New samples, entries within the eight layers, and entry revisions are data updates. They need no skill change. A new layer, dimension, or mark, a snapshot-format change, or a new entry path convention does require a skill revision.

## Reading entries

Entries live at `entries/<layer>/<slug>.md` for the eight layers: governance and roles, decisions, contribution, release and change, security reporting, orientation, continuation, and agent instructions.

Samples are evidence held at the catalog home. They are never bundled. Entries name sample paths under `catalog/samples/`; those paths resolve at the catalog home, not inside this bundle.

`reference/method.md` defines marks, standing, and followability for whoever needs the meanings.

## Output form

For a named gap, the catalog returns one of three answers:

- **Fitted options.** Each option carries its kind, its marks or its "Galleon recommendation" label, its fit conditions, and its cost.
- **Existing contract.** The name of the project contract that already covers the gap.
- **No entry.** An honest statement that the catalog holds no entry for the gap.

The catalog invents no entry, sample, mark, or path. A missing entry is stated as a gap.

## Scripts boundary

This skill reads section 11 of `../galleon-audit/reference/custom-scripts-guide.md` and no other section of it. It writes no scripts and prescribes none. Verdict scripts and working scripts stay with their owning skills under that guide.

## Separation

Separation levels are defined once, under Separation in [galleon-structure](../galleon-structure/SKILL.md), and the user chooses the separation level at each gate. For this catalog skill, the catalog is a read-only reference lookup, so no fresh session and no independent authorship tier apply to the catalog.

## Exclusions

This skill does not:

- run as a stage in the structure, scaffold, audit chain;
- propose anything the caller did not name;
- override an existing project contract;
- fetch from the network silently;
- bundle samples;
- edit the bundled entries by hand.

Outputs: the fitted options, the existing-contract answer, or the no-entry answer, each with its freshness record. Stop with the answer, any stale-entry flags, and the next human decision: which option the user picks.
