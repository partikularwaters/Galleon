---
name: galleon-audit
description: After scaffold hands off, check the work against the accepted plan and its contracts. Record the verdict and stop for the user's accept-or-send-back decision.
---

# Audit

This skill runs after galleon-scaffold hands off the completed work. It checks the work against the accepted plan and its contracts. It records the verdict and stops at the verdict gate. The user accepts the work, which ends the run, or sends it back to galleon-scaffold. Nothing proceeds past the verdict without the user. This skill never repairs, fixes, or accepts the work it checks.

Companion files beside this skill: [reference/custom-scripts-guide.md](reference/custom-scripts-guide.md), [file-inventories.md](file-inventories.md), and [link-checking.md](link-checking.md). Their scripts live in `scripts/`.

## Read order

1. Resolve the accepted plan, its acceptance identity, and the contracts the plan names. Read only the records the plan names.
2. Check the required inputs: the accepted plan, the named baseline, the changed paths, and the evidence homes. Record a missing input instead of filling it in. Prove the evidence home is writable with one scratch file before relying on it. Remove the scratch file after the probe.

## Checking the work

Map the work and its evidence to the accepted plan clause by clause. Evidence governs every clause:

- Compare the actual diff against the clause's assigned scope.
- Read test output instead of summaries.
- Check the builder's report against the diff.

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

Persist the verdict record to the declared record home when the project has one. Otherwise present it as a chat draft and record the reviewed text's digest at acceptance.

The verdict record holds:

- **Clause results.** Each plan clause with its pass, fail, or UNKNOWN result and its evidence.
- **Script verifications.** Path, hash, clause, static review, re-run result, negative check result, trust status, and limits for each custom script.
- **Unresolved findings.** What failed, what stayed UNKNOWN, and what each explanation covered.
- **Next human decision.** Accept the work, which ends the run, or send it back to galleon-scaffold.

Stop at the verdict gate with the findings named. Stop on a missing input, a missing evidence home, or a harness that cannot produce checkable evidence. Record UNKNOWN instead of guessing.

## Separation

Separation is an execution choice the user makes at each gate. It recommends a level rather than picking a product. This skill must not run in the session that did the work. A different model or runtime is preferred. Independent authorship applies to its verdict scripts.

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
