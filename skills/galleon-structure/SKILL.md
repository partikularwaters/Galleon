---
name: galleon-structure
description: Read a project's router and records, then propose where each fact lives and who owns it, and stop for approval.
---

# Structure

This skill runs once. It reads the project and presents the shape proposal below. It stops for the user's approval. Approval authorizes invoking galleon-scaffold in a fresh session; approval does not authorize scaffold work, and scaffold must still propose its plan and stop for plan approval. Nothing proceeds past a decision without the user. Before approval this skill writes only the proposal record, an approved custom read script, and its evidence, each at a declared home. It creates no shape artifacts before approval.

Companion files beside this skill: [guide.md](guide.md) and [examples/](examples/). The [token estimator](token-count.md) estimates reading cost.

Principles bind the proposal. The project's own conventions fill its names, homes, and forms.

## Read order

1. Find conventions before proposing anything. Stop at the first source that answers:
   - the code-conventions file or equivalent (style guide, naming guide, conventions in contributor docs): read only that file;
   - else the canonical authority and router equivalents: read those files only, and extract stated naming and ownership conventions;
   - else a names-only listing (no contents; skip `.git`, dependency, generated, and vendored trees): take patterns from the names.
   Label any unsettled convention an assumption. This step never reads the whole repository.
2. Resolve the root authority and router, the selected job, and the structure owner. Read only relevant records, and search only within a named owner. Operational paths are relative to the exact assigned root; Markdown links are document-relative.
3. Check the current source/dirty baseline and the required inputs. Distinguish settled owner choices from proposals. Missing consequential inputs stay visible; do not invent them.

## The proposal

When structure is part of scope, consult [shape guidance](guide.md). Recommend the smallest justified shape and name meaningful alternatives. Name unsettled gaps against the catalog's eight layers. When the user names such a gap, ask galleon-catalog for fitting options. The structure skill names the gap for the catalog, names each value it already collected for the six dimensions the catalog skill defines, and marks each remaining dimension uncollected. The structure skill does not invent a dimension value to complete the set, because the catalog names fit that depends on an uncollected dimension as UNKNOWN instead of assuming that dimension. Where an existing contract covers the gap, name that contract instead. Working records and templates belong to the project; the guide does not authorize creating them.

The proposal identifies every one of these elements:

- **Purpose.** What the shape is for.
- **Scope and non-goals.** What is included, and what is deliberately left out.
- **Dependencies and their accepted identities.** Each input the shape relies on, as the authority records it. State whether each input is present or absent.
- **Exact write set.** The shape proposal itself, presented for human acceptance. Persist the proposal to the declared record home when the project has one. Otherwise present the proposal as a chat draft. Acceptance of a chat draft covers the exact reviewed text of that draft, so a later change to the reviewed text needs fresh acceptance before the changed text carries the acceptance.
- **Named baseline.** The project commit and working tree state recorded at read time.
- **Checks and expected results.** Read-only observations: the commit, the working tree state, file counts by type, candidate entry files with paths, search terms used, and read limits. Each check cites a path or an exact command. A check that cannot run is marked UNKNOWN, with the exact command and the reason. No estimates.
- **Stop rules.** Stop when an input, authority, a named owner, or a home is missing. Stop when the user does not approve a proposed custom script; record GAP. Stop when a required count cannot run; record UNKNOWN. Drafting is not execution eligibility.
- **Recovery.** Save the evidence, exact commands, and working directory. A later session can then re-run the read and compare. Preserve prior output under a distinct name.
- **Evidence and report homes.** Script output under `.galleon/evidence/galleon-structure/`, scripts under `.galleon/scripts/galleon-structure/`, as declared by the guide. Present the shape proposal for review.
- **Next human decision.** Accept or reject the proposed shape. On approval, hand off to galleon-scaffold.

Keep settled owner choices apart from proposals. For a missing boundary, recommend a bounded setup plan with existing owners, proposed paths, alternatives, checks, preservation requirements, and acceptance. Missing setup authority remains a stop. Missing consequential inputs stay visible.

## Custom read scripts

Script practice is owned by galleon-audit. Cross-skill reference: `../galleon-audit/reference/custom-scripts-guide.md`.

Before writing or running a custom read script, read guide sections 1 to 7, 10 to 12, and the structure example.

- Existing read-only commands may run as part of reading.
- Writing a custom script needs user approval first. The approval proposal names purpose, evidence format, save location, and limits.
- If the user does not approve the script, record GAP.

## No-shell behavior

Mark any count or check that needs a command UNKNOWN, with the exact command and the reason. Use only the reading tools that exist. No estimates.

## Separation

Separation is an execution choice the user makes at each gate. It recommends a level rather than picking a product.

Tiers:

1. **Baseline:** a fresh session per skill.
2. **Stronger:** audit runs in a session that did not do the work, preferably on a different model or runtime.
3. **Stronger still:** verdict-script authorship is independent of the work the script checks.
4. **Permitted:** one model runs subagents as it sees fit, with human approval. Subagents share the parent context, so they are not a cold session.

Assignment for this skill: baseline recommended, stronger optional, stronger still not needed. This is a low-risk read, and a fresh session is the main gain.

## Exclusions

This skill does not:

- implement anything;
- create project artifacts before the shape is accepted;
- run a sync or reconcile stage;
- add modes across write authorities.

Outputs: the shape proposal and its reviewable manifest. Stop with the completed proposal, unresolved issues, and the next concrete decision.
