---
name: galleon-scaffold
description: After shape approval, propose the work plan and stop. On approval, do the work, run project checks, record state, and hand off to audit.
---

# Scaffold

This skill runs after galleon-structure approves the shape. It proposes the work plan and stops for the user's plan approval. Approval from the user releases the work. It then follows the plan and accepted mapping. It runs project checks, records the state, and hands off to galleon-audit. Nothing proceeds past a decision without the user. Work sent back by the user or by galleon-audit re-enters under these same gates.

Companion files beside this skill, in `reference/`:

- [agency.md](reference/agency.md): loaded only when the accepted plan selects the full agency arrangement.
- [handoff.md](reference/handoff.md): the conditional worker procedure.
- [import.md](reference/import.md): the accepted mapping application.
- [collision-checking.md](collision-checking.md): previews sibling-name collisions before creation.

## Read order

1. Resolve the declared authority and router, the accepted shape, and the accepted plan. Read only the records the plan names.
2. Check the named baseline and required inputs: the accepted shape, the accepted plan and its acceptance identity, and the existing-path inventory. Check the exact creation mapping. Record a missing input instead of filling it in.

## The work plan

Present the plan for the user's approval. It names:

- **Purpose and scope.** The job the accepted shape starts, and what it leaves out.
- **Exact write set.** Every creation target and its parent, at explicitly declared project-owned homes.
- **Plan home.** Persist the work plan to the declared record home when the project has one. Otherwise present it as a chat draft and record the reviewed text's digest at acceptance.
- **Accepted mapping and inputs.** The existing-context mapping this work applies, with its acceptance. The settled inputs, with their provenance. The named baseline.
- **Checks and expected results.** The project test and build commands, each with its expected result.
- **Stop rules.** A collision, missing acceptance, or a failed or ambiguous check stops the work.
- **Evidence and record homes.** Where check output and captured state go.
- **Next human decision.** Approve or reject the plan.

## Doing the work

1. Resolve the declared authority and router first. Recheck the baseline and the accepted plan bytes. If the bytes changed since approval, stop and resubmit for approval. Stop on missing acceptance or a missing input. Before the first write, prove the write tool works: create and remove one scratch file at a declared home. If the write is denied, stop and record the exact error.
2. Inventory every creation target and its parent. An existing file, directory, symlink, or ambiguous owner is a collision. Stop before writing.
3. Follow the accepted plan and mapping without redesign. Create only at explicitly declared project-owned homes, and only the targets the plan lists. For a mapping, use the supported apply command. A shell write does not count as guarded application evidence.
4. Run the project's tests and build first, and capture the exact commands and output.
5. Verify created paths, contents, references, and evidence against the plan. Stop on a failed or ambiguous check. Use supported recovery, not improvised cleanup.

Applying an accepted existing-context mapping, with verified preservation, is part of doing the work. Follow [reference/import.md](reference/import.md) for the application procedure. A missing or unaccepted mapping stops the work and returns to the user. When the accepted plan names a gap with no project contract, galleon-catalog may supply the path the user accepted at plan approval. Scaffold applies accepted options only. It invents no path at build time.

## Worker

Only when the work warrants a worker, load [reference/handoff.md](reference/handoff.md) for the handoff procedure. No worker runs by default. The user decides at each gate. Probe the chosen worker model with a one-line prompt before the handoff. No answer or no recorded tokens means the model is unavailable; pick another and record the swap.

## Recording the state

Finishing the work includes capturing verified current state at the project's existing record owners. Record progress, settled decisions with human provenance, evidence, unresolved issues, and the next action. Record completed checks as checks, never as accepted work. Restoration, structure design, and contract splits stay outside this step.

## Custom working checks

Project tests and build checks run first while the work is done. Only when project checks are missing or cannot run, read sections 1 to 6, 8, 10 to 12, and the scaffold example of `../audit/reference/custom-scripts-guide.md`.

Fallback behavior:

- Record the missing command, missing dependency, environment failure, or exact error.
- Check for a narrower project check that covers part of the clause.
- Propose a custom working check to the user with its purpose, clause, evidence format, save location, and limits.
- If the user rejects the custom check, record a visible GAP.
- If the environment is broken, the user chooses to fix it, defer the clause, or accept manual evidence.
- If the harness cannot run scripts at all, record UNKNOWN with the exact command and reason. Never write a pass.

An approved custom check follows the guide's three rules and the short or full evidence form. Save scripts under `.galleon/scripts/galleon-scaffold/` and output under `.galleon/evidence/galleon-scaffold/`.

## Separation

Separation is an execution choice the user makes at each gate. It recommends a level rather than picking a product. A fresh session for this skill is the recommended baseline. A stronger independent session is optional. Independent authorship applies to this skill's custom working checks.

## Exclusions

This skill does not:

- work before the plan is approved;
- redesign the accepted shape or the accepted mapping;
- accept its own results; galleon-audit and the user accept;
- run a sync or reconcile stage;
- add modes across write authorities;
- overwrite anything outside the accepted write set.

Outputs: the created paths and contents, check results, the recorded state, and the handoff to galleon-audit. Stop with the completed work, the unresolved issues, and the next human decision.
