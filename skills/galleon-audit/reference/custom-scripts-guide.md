# Custom scripts guide

Owner: galleon-audit. This is a reference document, not a skill. It holds no fixed script library.

## 1. Purpose and boundary

A custom script is a small, project-specific check written for one contract clause or one read question that the project's own checks do not cover. The guide teaches a model to choose, write, save, verify, and re-run such a script. The script runs in the project's own language and runtime, prints evidence, and is saved with its output so the work can be re-run and reviewed.

A custom script is not:

- a fifth skill;
- a fixed script library;
- a replacement for the project's tests, build, lint, CI, or documented verification commands;
- an automatic output of a skill without a user gate;
- a tool that writes to project source by default;
- a cross-project asset that can be reused without revalidation.

The guide is not a fifth skill because the kit has four skills: galleon-structure, galleon-scaffold, galleon-audit, and galleon-catalog. The user decides at every gate. galleon-audit owns this document. The document teaches a practice. It does not add a write authority, a mode, or a stage.

Any integration with a wider recommended workflow is future work. This guide does not assume that such a document exists.

## 2. Reader map

| Skill | Reads | When |
| --- | --- | --- |
| galleon-structure | Sections 1 to 7, 10 to 12, and the structure example | When mapping and measuring a project with read-only checks. |
| galleon-scaffold | Sections 1 to 6, 8, 10 to 12, and the scaffold example | When running the project's tests and build and covering an uncovered working clause. |
| galleon-audit | All sections, with close attention to 5, 6, 9, 10, and 11 | When judging a contract clause, verifying a script, and recording a verdict. The guide is owned by galleon-audit. |
| galleon-catalog | Section 11 | When checking whether a catalog reference applies. There is no script-practice entry. |

## 3. The three rules

1. **Project checks first.** Prefer the project's own tests, build, lint, CI step, or documented verification command. Write a custom script only for what those checks do not cover.
2. **Every custom script prints evidence.** It prints what it checked and what it found. A bare pass or fail is not enough.
3. **Save the script and its output with the work.** Audit and the user must be able to find, re-run, and compare them.

## 4. Choosing a check

Use this decision ladder for each clause or read question. Do not skip a step.

1. Name the exact contract clause or read question.
2. Find the project's own check: a test, build, lint, CI step, or documented verification command.
3. If the check exists, covers the same clause, and can run, use it first. Capture its exact command and output.
4. If it covers only part of the clause, use it for that part. Propose a custom script only for the uncovered part.
5. If it exists but cannot run, record the exact failure. Do not mark the clause as passed.
6. If no project check covers the clause, propose a custom script. The proposal names the purpose, evidence format, save location, and limits.
7. If the user does not approve the custom script, record GAP.
8. If the harness cannot run scripts at all, record UNKNOWN.
9. Never fake a result.

## 5. Evidence contract

Use the short form when the script performs one check and the exact command plus working directory define its inputs. Use the full form when the script performs more than one check or needs declared inputs beyond the command and working directory.

### Short form

**Header**

- skill
- purpose
- clause or read question
- script path
- script SHA256
- exact command
- working directory
- project commit
- working tree state
- timestamp

**Check**

- check ID
- assertion
- observed evidence with a path, line, or exact command output
- result

**Summary**

- PASS, FAIL, UNKNOWN, or GAP
- reason

**Limits**

- what was not checked
- side effects
- whether network was used

**Saved output path**

The short form drops these full-form fields, with the justification for each:

- Separate author name and date: the header already identifies provenance through the skill, command, commit, and timestamp.
- A separate declared inputs section: for a single check, the exact command and working directory define the inputs. Any fixture path must still appear in the check evidence.
- Per-check list overhead: there is only one check.
- Previous evidence path: it is dropped except for one line when this is a re-run.
- Separate network and side effect fields: both are folded into Limits.

The short form does not drop what was checked, what was found, the script hash, the command, the commit, the result, or the limits.

### Full form

- skill and purpose
- clause or read question
- script path and SHA256
- author skill and date
- exact command and working directory
- project commit, working tree state, and timestamp
- declared inputs: files, directories, commands, and environment
- each check: ID, assertion, observed evidence, and result
- summary: PASS, FAIL, UNKNOWN, or GAP, with reason
- limits: what was not checked, assumptions, side effects, and whether network was used
- saved output path and previous evidence path if this is a re-run

## 6. Script lifecycle

### Naming and location

Scripts live in `.galleon/scripts/<skill>/`. Outputs live in `.galleon/evidence/<skill>/`.

Name a script `<skill>-<purpose-slug>-<short-hash>.<ext>`. Name its output `<same-stem>.out.txt`.

The short hash is a short prefix of the script's SHA256. Record the full SHA256 in the evidence. A purpose slug is short, lowercase, and specific to the one clause or read question.

### Hashing and preservation

Compute the SHA256 after the script content is final. Use the short hash in the file name and the full hash in the evidence header.

If the script changes, it gets a new hash, a new file name, and a new evidence file. Never silently overwrite the old script or its output. Keep the old evidence with the work.

If you re-run an unchanged script, preserve the prior output under a distinct name before writing the new output, and record the previous evidence path. Do not silently replace prior evidence.

### Re-run

Scripts must be re-runnable from the recorded command and working directory. Record both exactly. Do not rely on an interactive shell state, an unrecorded environment variable, or a path outside the recorded inputs.

### Runtime

Scripts use the project's own language and runtime. There is no new runtime, no network, and no installs by default. If a check truly needs network, the network use must be declared and approved by the user. If it needs an install, the same rule applies. Otherwise record the limit.

### The harness with no shell

If the harness cannot run scripts at all:

- galleon-structure uses only the reading tools that exist and marks any count or check that needs a command as UNKNOWN, with the exact command that would have been run. No estimates.
- galleon-scaffold records UNKNOWN with the exact command and reason, stops at the user decision, and never writes a pass.
- galleon-audit cannot verify a script it cannot re-run, so the verdict is UNKNOWN, and audit does not trust saved output it cannot re-run.

## 7. Structure read scripts

A structure read script maps a project's documentation and candidate entry points, then measures what the reading tools and recorded commands can observe. It does not claim architecture, design intent, quality, or behavior that the read did not observe.

The script is read-only. It prints:

- the commit;
- the working tree state;
- file counts by type;
- candidate entry files with paths;
- the search terms used;
- the limits of the read.

Counts come from commands. Claims cite a path or an exact command. Do not estimate a count. Do not describe a directory layout as an architecture. A candidate entry file means a file that may be an entry point, not a declared entry point.

The user approves the script and its save location before it is written. Save the script under `.galleon/scripts/galleon-structure/` and the output under `.galleon/evidence/galleon-structure/`.

### No-shell behavior

Use only the reading tools that exist. Any count or check that needs a command is marked UNKNOWN with the exact command that would have been run. Do not estimate.

### Synthetic example: structure read script

Synthetic example. No path, count, or result below is from a real project.

The user approves a read-only script for a project root. The script maps the project's documentation and candidate entry points and prints the commit, the working tree state, file counts by type from the recorded count command, candidate entry files with paths, the search terms used, and its limits. It does not declare architecture. The evidence uses the short form and is saved to `.galleon/evidence/galleon-structure/`.

Shape of the output:

```text
commit: <commit>
working tree: <clean, or the changed paths>
file counts by type:
  <extension>: <count> (command: <count command>)
candidate entry files:
  <path> (search term: <term>)
search terms used: <term>, <term>
limits: <what was not read, what was not checked>
```

The script prints only what the read and recorded commands observed. It does not say that a candidate file is the entry point, that a directory is a layer, or that the project is well structured.

## 8. Scaffold working checks

Use the project's own tests and build first. Run them before any custom working check, and capture the exact commands and output. A custom check covers only the clause that those commands do not cover.

When the project has tests and a build but no check for one contract clause, a custom working check is appropriate. It prints the clause, its inputs, the checks, the observed evidence, and PASS or FAIL. The project's tests and build still run first.

If the tests or build are missing, say so. If a custom check can cover the uncovered clause, propose it with its purpose, evidence format, save location, and limits. If no custom check can cover it, or the user does not approve one, record GAP and stop at the user decision. Do not claim a build or test result that did not run.

If the tests or build are broken, record the exact failing command and output. Do not mark the clause as passed. Do not hide the failure behind a custom check. Stop at the user decision. A diagnose step may explain the failure, but it does not repair it.

The custom check must not write to project source by default. If it needs a temporary fixture or a write to a declared temp location, say so in the proposal and get user approval. Save the script under `.galleon/scripts/galleon-scaffold/` and the output under `.galleon/evidence/galleon-scaffold/`.

### No-shell behavior

Record UNKNOWN with the exact command and the reason. Stop at the user decision. Never write a pass.

### Synthetic example: scaffold working check

Synthetic example. No command, path, or result below is from a real project.

A project has tests and a build but no check for one contract clause. The user approves a custom working check before it is written. The project's test and build commands run first and their output is captured. The custom check covers only the uncovered clause and prints the clause, the inputs, what it checked, what it found, and PASS or FAIL.

Shape of the output:

```text
clause: <contract clause>
inputs: <files, directories, commands, environment>
check: <assertion>
observed: <path, line, or exact command output>
result: PASS or FAIL
```

The evidence uses the short form if the custom check has one check, or the full form if it has more than one. The script does not replace the project's tests or build, and it does not write to project source by default.

## 9. Audit verdict scripts

An audit verdict script checks one contractual claim and prints the evidence for the verdict. The script does not own the verdict. Audit records the verdict after it verifies the script and applies the user gate.

Map the script to one contract clause. Print what was checked and what was found. For a clause such as every public command in the README appears in the CLI help, print the matched commands and the unmatched commands, each with a path or the exact command output that supports the match or the miss. Do not print a bare pass.

When a check finds something, diagnose. Record the exact clause, the evidence, and the finding. A diagnose step may explain the cause in a bounded way. It does not repair the project, and audit does not auto-fix. If no diagnose path is available, stop at the user decision with the finding.

The user accepts or rejects the verdict at the audit gate. The user also approves the script and its save location before it is written.

Save the script under `.galleon/scripts/galleon-audit/` and the output under `.galleon/evidence/galleon-audit/`.

### Synthetic example: audit verdict script

Synthetic example. No command, path, or result below is from a real project.

A user asks for a verdict on the clause that every public command in the README appears in the CLI help. A script prints each public command from the README, the matching help entry when one exists, and the missing help entry when one does not. Each line cites the README path and the help output line or exact command. The script prints what it checked and what it found.

Shape of the output:

```text
clause: every public command in <readme> appears in <help command>
checked: <n> public commands from <readme>
matched:
  <command> (source: <readme path and line>; help: <help output line>)
unmatched:
  <command> (source: <readme path and line>; help: no match in <help command>)
result: PASS or FAIL
limits: <what was not checked>
```

Audit verifies the script before it trusts the verdict. The user accepts or rejects the verdict at the audit gate. A synthetic example is not evidence about a real project.

## 10. Audit verification of a custom script

Audit verifies the script itself, not just its output.

1. Map the script to one contract clause. Reject a vague or over-broad scope.
2. Read the script for hidden passes, hardcoded expected outputs, undeclared writes, undeclared network use, and missing evidence fields.
3. Check that the saved script hash matches the hash in the evidence block.
4. Re-run the script at the same commit and inputs. Compare the new output with the saved output and account for every difference.
5. Run a negative check where it is safe and authorized. The script must fail when the condition is false. If a temporary mutated fixture is needed, use a sandbox copy with user approval.
6. If the negative check cannot run, mark the verdict UNKNOWN.
7. Record the verification in the audit verdict: script path, hash, clause, static review, re-run result, negative check result, trust status, and limits.
8. If audit wrote the script itself, the user still decides at the gate.

Fixture rule: fixtures live in a temp subfolder under the evidence home and are removed after the check. Do not leave a mutated copy in the project.

Trust status records whether the script is trusted for that clause and why. If any required check cannot run, the trust status is UNKNOWN. Audit does not trust saved output it cannot re-run.

### No-shell behavior

Audit cannot verify a script it cannot re-run, so the verdict is UNKNOWN. Audit does not trust saved output it cannot re-run.

## 11. Relationship to the catalog

The catalog is a reference, not a stage. A catalog entry can help a reader understand a practice or a project. It does not authorize a script, replace a project check, or prove that a project's work is correct.

No catalog entry for script practice exists, and a new one is out of scope for this guide. Where a clause concerns how a project instructs its agents, cite the agent-instructions entry as a reference, not as proof that the project's work is correct. The guide does not create, extend, or reclassify a catalog entry.

Synthetic examples in this guide are labeled synthetic. They never count as catalog evidence, project evidence, or audit evidence.

## 12. Failure modes and out of scope

### Failure modes

- **Wrong-target scripts.** A script checks a different clause, root, branch, commit, or path from the one named. Prevent it by naming one clause, the exact root, and the exact commit, and by recording the command and working directory.
- **Hidden writes.** The script writes without declaring it. Prevent it by reading for writes, declaring every write, and keeping project source read-only by default.
- **Network use.** The script reaches the network without declaring it. Prevent it by defaulting to no network, declaring any necessary use, and recording it in limits.
- **Synthetic examples as evidence.** A made-up or template result is treated as a real finding. Label synthetic examples and never count them as evidence.
- **Silent passes.** The script prints only pass or swallows an error. Require it to print what it checked and what it found, and to fail visibly.
- **No-shell harnesses.** The harness cannot run a script, but the output is treated as verified. Record UNKNOWN, name the exact command, and do not trust saved output that cannot be re-run.

### Out of scope

This guide does not:

- create a fifth skill;
- add new modes across write authorities;
- define a fixed script library or language runtime;
- introduce a new runtime, use network, or install dependencies by default;
- generate a custom script automatically without a user gate;
- replace the project's own tests and build;
- write to project source by default;
- reuse a script across projects without revalidation;
- use a catalog entry as proof that a project's work is correct;
- auto-fix an audit finding;
- add a sync or reconcile stage;
- use a synthetic example as evidence;
- create a workflow document in this ticket;
- create a new kit-level guides directory.
