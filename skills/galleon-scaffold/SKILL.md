---
name: galleon-scaffold
description: After shape approval, propose the work plan and stop. On approval, do the work, run project checks, record state, and hand off to audit.
---

# Scaffold

This skill runs after the user approves the shape proposal from galleon-structure. It proposes the work plan and stops for the user's plan approval. Approval from the user releases the work. It then follows the plan and accepted mapping. It runs project checks, records the state, and stops. The user then invokes galleon-audit in a fresh session; audit never runs in the session that did the work. Nothing proceeds past a decision without the user. Work sent back by the user or by galleon-audit re-enters under these same gates.

Companion files beside this skill. The first three companion files live in `reference/`; the last two companion files live beside this skill:

- [agency.md](reference/agency.md): loaded only when the accepted plan selects the full agency arrangement.
- [handoff.md](reference/handoff.md): the conditional worker procedure.
- [import.md](reference/import.md): the accepted mapping application.
- [collision-checking.md](collision-checking.md): previews sibling-name collisions before creation.
- [write-set-guard.md](write-set-guard.md): records the approved write set with a baseline inventory before writing, then checks the changed set after.

## Read order

1. Resolve the declared authority and router, the accepted shape, and the accepted plan. Read only the records the plan names.
2. Check the named baseline and required inputs: the accepted shape, the accepted plan and its acceptance identity, and the existing-path inventory. Check the exact creation mapping. Record a missing input instead of filling it in.

## The work plan

Present the plan for the user's approval. It names:

- **Purpose and scope.** The job the accepted shape starts, and what it leaves out.
- **Exact write set.** Every creation target and its parent, every file to be modified, moved, or retired, the state record paths, the script and evidence homes, the exact scratch probe path, and the write-set guard record and output paths under `.galleon/evidence/galleon-scaffold/`, each at an explicitly declared project-owned home. The probe path is one named file, not a home to pick a name in later. Anything not listed is not written. The plan also carries a plan-to-allow mapping table for the write-set guard: each row names one plan write, the guard allow entry for that write, and whether the allow entry is exact or a subtree. The mapping table covers every creation parent, the scratch probe, every state record, the script home, the evidence home, the guard record, and the guard output. An exact plan write maps to an exact allow entry. A subtree allow entry appears only where the plan approved the whole home, such as the evidence home. Recording the guard never widens an exact plan write into a subtree allow entry, because audit cross-checks the record approved set against this mapping table entry by entry. On a fresh project the evidence parents do not exist yet, so the plan lists each missing evidence parent as its own exact creation target inside the approved write set: for the default evidence home the plan lists `.galleon` exact, `.galleon/evidence` exact, and `.galleon/evidence/galleon-scaffold/` as the approved evidence subtree. The same rule covers every other missing parent: a missing parent is an exact creation target in the plan, or the missing parent sits inside a subtree the plan already approved, and no parent is created outside the approved write set to make a later step run.
- **Plan home.** Persist the work plan to the declared record home when the project has one. Otherwise present the work plan as a chat draft. Acceptance of a chat draft covers the exact reviewed text of that draft, so a later change to the reviewed text needs fresh acceptance before the changed text carries the acceptance.
- **Accepted mapping and inputs.** The existing-context mapping this work applies, with its acceptance. The settled inputs, with their provenance. The named baseline.
- **Checks and expected results.** The project test and build commands, each with its expected result.
- **Stop rules.** A collision, missing acceptance, or a failed or ambiguous check stops the work.
- **Evidence and record homes.** Where check output and captured state go.
- **Next human decision.** Approve or reject the plan.

When the work plan relies on a catalog option for a named gap, the work plan names the dimension values collected when the catalog was invoked and marks the remaining dimensions uncollected. The work plan keeps that distinction visible, so the work plan does not present fit that depends on an uncollected dimension as settled fit.

## Doing the work

1. Resolve the declared authority and router first. Recheck the baseline and the accepted plan bytes. If the bytes changed since approval, stop and resubmit for approval. Stop on missing acceptance or a missing input. The fresh-project sequence then runs in this order, and the sequence works when no evidence parent exists yet. First, create the approved missing parents, and only the approved missing parents: each missing parent is an exact creation target in the plan or sits inside a subtree the plan approved, each missing parent is rechecked immediately before creation, no existing path is overwritten, and a symlink parent stops the work. Creating the approved parents is an approved write, so the parents belong in the plan-to-allow mapping table before creation. Second, record the approved write set with the write-set guard in [write-set-guard.md](write-set-guard.md), passing one allow entry per mapping-table row: the record saves the approved set and a baseline inventory under `.galleon/evidence/galleon-scaffold/`, the baseline inventory includes the approved parents empty, and pre-existing dirt is baselined rather than counted. Where the approved parents were not created first, the guard script creates the record parent chain itself only when every missing ancestor is approved exact or sits inside an approved subtree; the guard script refuses, and creates nothing, when a missing ancestor sits outside the approved set, and scaffold then stops instead of creating the unapproved parent by hand. If the guard cannot run, record UNKNOWN with the exact command and reason; never write a pass. Third, prove the write tool works at the exact scratch probe path the approved plan names: confirm that path does not exist, create it, and remove it. If that path already exists, or the write is denied, stop and record the exact finding or error. Do not pick a different probe name; a different name is outside the approved write set.
2. Inventory every creation target and its parent, and run the sibling-name preview in collision-checking.md for every creation target, or the project equivalent. An existing file, directory, symlink, equivalent spelling, duplicate proposed name, ambiguous owner, absent parent not listed as a creation target, or incomplete preview is a collision. Stop before writing. Recheck each target immediately before creating it, and create without overwriting. The scratch probe is removed only if this run created it at the approved probe path.
3. Follow the accepted plan and mapping without redesign. Create only at explicitly declared project-owned homes, and only the targets the plan lists. For a mapping, use the supported apply command. A shell write does not count as guarded application evidence.
4. Run the project's tests and build first, and capture the exact commands and output.
5. Verify created paths, contents, references, and evidence against the plan. Run the write-set guard check against the record from step 1 and save its output under `.galleon/evidence/galleon-scaffold/`. A changed path outside the approved set fails by name; an incomplete guard result is UNKNOWN, never a pass. Stop on a failed or ambiguous check. Use supported recovery, not improvised cleanup, and do not clean up outside the plan to make the guard pass.

Applying an accepted existing-context mapping, with verified preservation, is part of doing the work. Follow [reference/import.md](reference/import.md) for the application procedure. A missing or unaccepted mapping stops the work and returns to the user. When the accepted plan names a gap with no project contract, galleon-catalog may supply the path the user accepted at plan approval. Scaffold applies accepted options only. It invents no path at build time.

## Worker

Only when the work warrants a worker, load [reference/handoff.md](reference/handoff.md) for the handoff procedure. No worker runs by default. The user decides at each gate. Probe the chosen worker model with a one-line prompt before the handoff. No answer or no recorded tokens means the model is unavailable; pick another and record the swap.

## Recording the state

Finishing the work includes capturing verified current state at the project's existing record owners. Record progress, settled decisions with human provenance, evidence, unresolved issues, and the next action. Record completed checks as checks, never as accepted work. Restoration, structure design, and contract splits stay outside this step.

## Custom working checks

Project tests and build checks run first while the work is done. Only when project checks are missing or cannot run, read sections 1 to 6, 8, 10 to 12, and the scaffold example of `../galleon-audit/reference/custom-scripts-guide.md`.

Fallback behavior:

- Record the missing command, missing dependency, environment failure, or exact error.
- Check for a narrower project check that covers part of the clause.
- Propose a custom working check to the user with its purpose, clause, evidence format, save location, and limits.
- If the user rejects the custom check, record a visible GAP.
- If the environment is broken, the user chooses to fix it, defer the clause, or accept manual evidence.
- If the harness cannot run scripts at all, record UNKNOWN with the exact command and reason. Never write a pass.

An approved custom check follows the guide's three rules and the short or full evidence form. Save scripts under `.galleon/scripts/galleon-scaffold/` and output under `.galleon/evidence/galleon-scaffold/`.

## Separation

Separation levels are defined once, under Separation in [galleon-structure](../galleon-structure/SKILL.md), and the user chooses the separation level at each gate. For this scaffold skill, a fresh session is the recommended baseline. A stronger independent session is optional. Independent authorship applies to this skill's custom working checks.

## Exclusions

This skill does not:

- work before the plan is approved;
- redesign the accepted shape or the accepted mapping;
- accept its own results; galleon-audit and the user accept;
- run a sync or reconcile stage;
- add modes across write authorities;
- overwrite anything outside the accepted write set.

Outputs: the created paths and contents, check results, the recorded state, and the handoff to galleon-audit. Stop with the completed work, the unresolved issues, and the next human decision.
