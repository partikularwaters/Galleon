# Getting started

The core is four self-contained Markdown skills. They teach a project how to
discover, structure, and explain itself to coding agents.

Galleon guides three phases of project maturity:
discovery and scaffolding, project-owned self-explanation, and durable operation
with the skills stepping back. Before the project owns adequate procedures, the
relevant skills supply guidance it still needs. Particular templates remain
optional because existing agreements may already cover the job.

Start from a real need, such as a workflow you repeatedly explain in sessions.
Ask: “Should there be a contract here?” Galleon-structure helps plan the missing boundary
and routes the agreed work to scaffold and audit. As rules, routes, contracts,
and continuation procedures become project-owned records, ordinary requests can
follow them. The aim is for those records to support routine work even in a fresh
environment without Galleon skills installed. Check that behavior for the work and
environment you rely on; adopting files alone does not demonstrate it.

## Install in one project first

1. Obtain this repository and read its README.
2. Identify your coding agent's supported skill directory for that project. Common
   locations include `.agents/skills/` and `.claude/skills/`, but verify your runtime's
   current support. A directory name alone does not establish compatibility.
3. Preview copying each complete directory from `skills/` into that destination,
   renamed to the installed name: `skills/structure` to `galleon-structure`,
   `skills/scaffold` to `galleon-scaffold`, `skills/audit` to `galleon-audit`,
   and `skills/catalog` to `galleon-catalog`. The destination folder name must
   match the frontmatter `name` in its SKILL.md. Check all four destination
   names first, in both plain and prefixed forms, including case-insensitive
   collisions. If any target exists, stop before copying anything. Do not
   overwrite unrelated skills.
4. After the preview is approved, copy the directories with their local resources,
   under the installed names above.
   Preserve source files and stop on an error; report any partial copy before retrying.
5. Open a fresh session rooted at the project. Ask it to list the discovered Galleon
   skills and load galleon-structure's linked guide. Missing entries or resources need diagnosis,
   not a claim of successful installation.

You can ask an agent to perform these steps with local file access. This is currently
an agent-assisted or manual installation, not a tested one-command installer.
Generic unattended skill installers may overwrite collisions, so this guide does
not recommend using one without checking its behavior.

## Names and collisions

Default names: `galleon-structure`, `galleon-scaffold`, `galleon-audit`, and
`galleon-catalog`.

If a destination name already exists, stop before copying anything. Do not
overwrite unrelated skills. Rename a copy only by explicit user choice, and
change its copied SKILL.md frontmatter `name` to match the installed
directory. Keep the remainder of the skill and its relative resource paths
unchanged. Preview every renamed destination too. Do not switch names
silently. There is no automated installer; installation is a manual or
agent-assisted procedure with your review.

## First useful job

Ask: "Use galleon-structure to propose one small job's structure. Find this project's existing rules first.
If something important is missing, show me a short contract example and its benefit."

Review the proposed scope and checks. For low-impact work, an explicit instruction
may suffice. For structural changes, agree on targets, preservation, and recovery
before writing. Existing project approval rules govern every choice.

The accepted shape and work plan should name exact write sets, checks, and
recovery. For example, galleon-scaffold creates only the approved files,
records verified state, and hands off to galleon-audit. Galleon-audit then
checks the result against the accepted plan.

When you approve the plan, galleon-scaffold builds exactly the approved write
set, runs the project checks, and records verified state. Acceptance remains
your decision at the audit verdict. A build reads structural guidance only
when it needs that work; the job does not require every Galleon skill.

## Continue later

Scaffold records verified state at the project's existing owners as work
finishes. Then begin a fresh session with a plain resume request. Check what that session actually recovered.
Capture alone does not prove successful restoration.

To assess independence from Galleon, use an agreed disposable copy and a fresh
session without Galleon skills or prior conversation context. Ask it to continue
from the project entry. Observe whether it finds the relevant rules, contract,
current state, and authorized next action without coaching. When appropriate,
authorize one bounded task under those records and observe the result. Record
available skills, interventions, and limits in the
[verification record](independent-verification.md). This is a scoped observation,
not a required ceremony after every save or proof of universal agent support.

When a single state file mixes unrelated readers, consider splitting records:
- **Active implementation versus review**: An engineer or agent doing daily work
  needs immediate continuation context (`memory/session.md`), while a reviewer or
  release manager only needs settled architectural choices (`memory/decisions.md`)
  and verification proof (`evidence.md`).
- **Accumulating history**: In projects running sequential jobs, moving completed
  records into an append-only collection keeps active session notes compact and fast
  for fresh agents to read.

## Optional verification helpers

When Python 3 is available, projects can run Galleon's five deterministic
helpers directly without installing external packages. Four helpers are
read-only. The fifth helper, the write-set guard, has two modes. In record
mode, the guard writes the guard record at the approved record path and, on
a fresh root, creates only the approved missing record parents. In check
mode, the guard is read-only:

- **Check Markdown local links**:
  `python3 skills/audit/scripts/check_links.py --root . <files>`
- **Preview sibling name collisions**:
  `python3 skills/scaffold/scripts/check_collisions.py --parent <target-dir> <proposed-names>`
- **Capture a file SHA-256 inventory**:
  `python3 skills/audit/scripts/file_inventory.py capture --root . --json <files>`
- **Compare a saved inventory**:
  `python3 skills/audit/scripts/file_inventory.py compare --root . --baseline <baseline.json>`
- **Estimate file reading cost**:
  `python3 skills/structure/scripts/count_tokens.py <files>`
- **Record an approved write set before work, then check the changed paths**:
  `python3 skills/scaffold/scripts/check_write_set.py --json record --root . --out .galleon/evidence/galleon-scaffold/write-set.json --allow <approved-path>`
  and, after the work,
  `python3 skills/scaffold/scripts/check_write_set.py --json check --root . --record .galleon/evidence/galleon-scaffold/write-set.json`.
  The write-set guard is Python-only today and has no Node.js fallback. The
  guard record is self-attested, so a passing check proves consistency with
  the record only; audit cross-checks the record against the accepted plan.
  The [write-set guard guide](../skills/scaffold/write-set-guard.md) gives the
  fresh-project parent wiring and the plan-to-allow mapping table.

These examples use paths from the Galleon repository root; after installation,
use the helper's actual installed location. Inventory capture prints JSON to
standard output. Save a successful result at a new agreed location inside the
selected root before comparing it. Do not redirect output onto a selected input
or an existing baseline. See the [inventory guide](../skills/audit/file-inventories.md)
for selection rules and evidence limits.

If Python 3 is unavailable, each of the four older helpers has a Node.js
(`.mjs`) fallback beside the Python script, and the fallback needs Node.js 22
or later. The write-set guard has no Node.js fallback: without Python, the
guard result is UNKNOWN with the exact command and reason, and no pass is
written. The fallback is not a complete equivalent. Parity tests compare the
fallback with Python 3.14 on tested inputs: the same arguments, exit status,
and standard output, with error text compared by its leading label and with
named exceptions. The named exceptions are recorded in
[Verification and limits](verification.md#optional-nodejs-fallbacks).
Use Python first, then Node.js for the four older helpers. When neither is
installed, agents perform equivalent checks for the four older helpers using
their own file tools or standard shell commands (`ls`, `grep`, `shasum`) and
report that the check was manual. PowerShell versions are planned but not yet
available.

## Removal

Remove only the copied Galleon directories whose identity you have checked. If they
contain subsequent edits, preserve them before removal. Do not delete a shared skill
directory or unrelated registrations.

## Forms when you need them

The [resource catalog](resources.md) shows available guides, blanks, and filled
examples. Skills use existing project contracts and forms first. When those cover
the task, they skip alternative templates. For a missing boundary, the relevant
skill shows a concrete proposal and tradeoff before structural application.
Adapted records belong to your project and should remain intelligible without
Galleon. You do not need to research ICM or install ICM Architect to use these forms.
