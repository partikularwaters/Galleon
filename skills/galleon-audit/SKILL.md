---
name: galleon-audit
description: After scaffold hands off, check the work against the accepted plan and its contracts. Record the verdict and stop for the user's accept-or-send-back decision.
---

# Audit

This skill runs after galleon-scaffold hands off the completed work. It checks the work against the accepted plan and its contracts. It records the verdict and stops at the verdict gate. The user accepts the work, which ends the run, or sends it back. Send-back authorizes invoking galleon-scaffold in a fresh session with the verdict findings as input; scaffold proposes a revised plan and stops, unless every fix stays inside the accepted plan, write set, and checks, in which case scaffold states that fact and asks the user to release the fix. Nothing proceeds past the verdict without the user. This skill never repairs, fixes, or accepts the work it checks.

Companion files beside this skill: [reference/custom-scripts-guide.md](reference/custom-scripts-guide.md), [file-inventories.md](file-inventories.md), and [link-checking.md](link-checking.md). Their scripts live in `scripts/`.

One gate governs custom verdict scripts, and the gate applies before any verdict relies on a custom verdict script: read the whole custom-scripts guide, verify the custom verdict script as the Custom verdict scripts section below requires, and mark the script verdict UNKNOWN when that verification cannot run. Saved script output alone never carries trust, because saved output does not show that the script was verified.

## Read order

1. Resolve the accepted plan, its acceptance identity, and the contracts the plan names. Read only the records the plan names.
2. Check the required inputs: the accepted plan, the named baseline, the changed paths, and the evidence homes. Record a missing input instead of filling it in. Prove the evidence home is writable before relying on it: name one exact scratch probe path under that evidence home, confirm that path does not exist, create it, and remove it only if this run created it. If that path already exists, stop and record the finding; do not pick a different probe name outside the declared evidence home.

## Checking the work

Map the work and its evidence to the accepted plan clause by clause. Evidence governs every clause:

- Compare the actual diff against the clause's assigned scope.
- Read test output instead of summaries.
- Check the builder's report against the diff.
- Where scaffold saved a write-set guard record and output under `.galleon/evidence/galleon-scaffold/`, re-run the guard check in `../galleon-scaffold/write-set-guard.md` against that record before writing the verdict, and compare the new output with the saved output. The guard record is self-attested: the builder wrote the record, so a passing guard check proves consistency with the record and nothing more. The guard check never proves consistency with the accepted plan on its own. Audit therefore cross-checks the record against the accepted plan exact write set, entry by entry, before the verdict relies on the guard result. The cross-check compares three things. First, the cross-check compares the record approved set against the accepted plan exact write set: every record entry matches one plan entry in the plan-to-allow mapping, exact entries stay exact, subtree entries stay exactly as wide as the plan approved, and no record entry is extra, missing, or widened. Second, the cross-check compares the record baseline exclusions against the exclusions the guard format allows: the `.git` directory and the guard record file itself, and nothing else. Third, the cross-check compares every changed path the guard reports inside the set against the accepted plan exact write set, not merely against the record approved set, because a changed path inside a widened record set can still sit outside the plan. A changed path outside the plan exact write set is a fail by name. A record approved set that differs from the plan exact write set is a fail by name, even when the guard check passes, because the guard check then measured the wrong promise. A baseline exclusion beyond `.git` and the record file is a fail by name. A symlink the guard flags as resolving outside the root is an outside-set fail by name. A missing record, a malformed record, a guard that cannot run, or a plan exact write set or mapping that audit cannot resolve is UNKNOWN for that clause, never a pass, and the verdict names the exact mismatch or the exact missing input.

Record each clause as pass, fail, or UNKNOWN with its evidence. Completed checks are never recorded as accepted work.

When a check fails or finds something, explain why inside this skill. The explanation does not repair the work. Findings return to galleon-scaffold through the verdict, or to the user when the verdict needs a trade-off decision.

## Custom verdict scripts

The guide at [reference/custom-scripts-guide.md](reference/custom-scripts-guide.md) belongs to this skill. Read the whole guide before writing or accepting a custom verdict script. Read it before trusting a scaffold custom check.

Verify every custom script the verdict relies on:

- Map the script to one contract clause.
- Read the script for hidden passes, hardcoded expected outputs, undeclared writes, undeclared network use, and missing evidence fields.
- Check that the saved script hash matches the hash in the evidence block.
- Re-run the script at the same commit and inputs, then compare the new output with the saved output.
- Run a negative check in a temp subfolder under the evidence home, and remove the subfolder after the check.

If the negative check cannot run, or the harness cannot run scripts, mark the script verdict UNKNOWN and do not trust saved output. Record the verification in the audit verdict: script path, hash, clause, static review, re-run result, negative check result, trust status, and limits. The user decides contested verdicts.

## Verdict

Persist the verdict record to the declared record home when the project has one. Otherwise present the verdict record as a chat draft. Acceptance of a chat draft covers the exact reviewed text of that draft, so a later change to the reviewed text needs fresh acceptance before the changed text carries the acceptance.

The verdict record holds:

- **Clause results.** Each plan clause with its pass, fail, or UNKNOWN result and its evidence.
- **Script verifications.** Path, hash, clause, static review, re-run result, negative check result, trust status, and limits for each custom script.
- **Unresolved findings.** What failed, what stayed UNKNOWN, and what each explanation covered.
- **Next human decision.** Accept the work, which ends the run, or send it back to galleon-scaffold.

Example clause line, with placeholders instead of project facts: Clause: <accepted plan clause>. Result: UNKNOWN. Evidence: <named missing input>. Next human decision: accept the work, or send the work back to galleon-scaffold. The example shows the form of a clause line only, and the example is not evidence for any project.

Stop at the verdict gate with the findings named. Stop on a missing input, a missing evidence home, or a harness that cannot produce checkable evidence. Record UNKNOWN instead of guessing.

## Separation

Separation levels are defined once, under Separation in [galleon-structure](../galleon-structure/SKILL.md), and the user chooses the separation level at each gate. For this audit skill, the audit must not run in the session that did the work. A different model or runtime is preferred. Independent authorship applies to its verdict scripts.

## Exclusions

This skill does not:

- repair or auto-fix the work it checks;
- redesign the accepted plan or shape; the work goes back to scaffold instead;
- accept work on the user's behalf;
- run a sync or reconcile stage;
- write anywhere outside its verdict and evidence at declared homes;
- add modes across write authorities;
- trust saved script output without the verification above.

Outputs: the verdict record with clause results, script verifications, unresolved findings, and the next human decision. Stop with the verdict, the named findings, and the user's accept-or-send-back decision.
