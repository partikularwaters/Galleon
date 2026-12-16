# Write-set guard

After the user approves the scaffold plan, the approved write set is a
promise. This helper checks the promise mechanically: it records the
approved set with a baseline inventory before the first write, then
compares the changed set after the work. A path added, modified, or
deleted outside the approved set fails loudly, named by path.

Use an adequate project command first. Otherwise this optional
Python 3.9+ standard-library script is available beside Scaffold at
`scripts/check_write_set.py`. It is Python-only today; there is no
Node.js twin, so a project without Python records UNKNOWN with the
exact command and reason, and never writes a pass. Core Galleon
skills do not require it, and it grants no write permission: the plan
approval is still the authority.

## Mechanism

Before/after inventory, not version control. The guard walks the
project root, records every directory, regular file (by SHA-256 and
size), symlink (by target, never followed), and other entry, then
diffs the two inventories. Because no version-control assumption is
made:

- Untracked and ignored files are seen the same as tracked files.
  Generated or ignored churn during the work fails unless the plan
  approved that path.
- Pre-existing dirt is baselined. Dirt that does not change during
  the work does not count. Dirt that changes outside the approved
  set fails, named by path.
- The `.git` directory and the record file itself are excluded, so
  version-control churn and the record write do not count. Nothing
  else is excluded.
- A symlink inside the approved set whose target resolves outside the
  project root fails as an outside-set change, named by path, whether
  the symlink changed during the work or predates the record. A new or
  changed symlink anywhere whose target resolves outside the root
  fails the same way. Writes through such a symlink would land outside
  the inventory, so the symlink itself is the escape and the guard
  flags the symlink. An unchanged symlink outside the approved set
  stays baselined dirt.
- The record is self-attested. The builder records the approved set,
  so a passing check proves consistency with the record and nothing
  more. Audit cross-checks the record approved set, the baseline
  exclusions, and the changed paths inside the set against the
  accepted plan exact write set before the verdict relies on the
  guard result. A record that widens the plan fails that cross-check
  even when the guard check passes.
- Directory modification times and file modes are not compared.
  A mode-only change is invisible to this guard.
- Bounds: at most 20,000 entries, at most 64 MiB hashed per file,
  at most 1,024 approved paths. A tree past a bound, an unreadable
  file, or a malformed record is incomplete (exit 2). Incomplete
  never reads as pass.

## Record format

`record` writes one JSON object, `write-set-guard-v1`, and refuses to
overwrite an existing record:

```json
{
  "method": "write-set-guard-v1",
  "approved_write_set": [".galleon", ".galleon/evidence",
    ".galleon/evidence/galleon-scaffold/", "docs/state.md"],
  "baseline": {
    "docs": {"kind": "directory"},
    "docs/state.md": {"kind": "file", "sha256": "<64 hex>", "size": 123}
  },
  "excluded": [".git", ".galleon/evidence/galleon-scaffold/write-set.json"]
}
```

An approved entry without a trailing slash approves that exact path.
An entry with a trailing slash approves that directory and everything
under it; approve a subtree only where the plan approved the whole
home, such as the evidence home. Approved paths are relative, use
forward slashes, and never name `.git`, an absolute path, or a
dot-dot component. The record holds no machine path.

Save the record under `.galleon/evidence/galleon-scaffold/`, inside
the approved evidence home, and save the check output beside it. The
record file itself is excluded from the comparison; its parent
directories are not, so the evidence home and each missing evidence
parent belong in the approved set.

## Fresh project wiring

On a fresh project no evidence parent exists yet. The plan therefore
lists each missing evidence parent inside the approved write set, and
the plan-to-allow mapping table gives every plan write one allow
entry. The mapping table covers the parents, the probe, the state
records, the script home, the evidence home, the guard record, and
the guard output:

| Plan write | Allow entry | Kind |
| --- | --- | --- |
| Evidence parent `.galleon` | `.galleon` | exact |
| Evidence parent `.galleon/evidence` | `.galleon/evidence` | exact |
| Evidence home, holding the guard record and the guard output | `.galleon/evidence/galleon-scaffold/` | subtree, because the plan approved the whole evidence home |
| Guard record `.galleon/evidence/galleon-scaffold/write-set.json` | covered by the evidence subtree; the record file itself is excluded from the comparison | inside the subtree |
| Guard output `.galleon/evidence/galleon-scaffold/write-set-check.json` | covered by the evidence subtree | inside the subtree |
| Scratch probe, one exact path the plan names | the same exact path | exact |
| Each state record the plan names | the same exact path | exact |
| Script home | each exact script path, or the script home subtree only where the plan approved the whole script home | exact, or subtree where the plan approved the whole home |
| Each other creation target and each other missing parent | the same exact path; a missing parent inside an approved subtree needs no separate entry | exact |

The command sequence that works on a fresh root creates the approved
parents first as approved writes, then records, so the baseline
inventory includes the approved parents empty:

```sh
mkdir .galleon
mkdir .galleon/evidence
mkdir .galleon/evidence/galleon-scaffold
python3 skills/galleon-scaffold/scripts/check_write_set.py --json record \
  --root . --out .galleon/evidence/galleon-scaffold/write-set.json \
  --allow .galleon --allow .galleon/evidence \
  --allow .galleon/evidence/galleon-scaffold/ \
  --allow .galleon/probe.tmp --allow docs/state.md
```

Create a parent only where the parent does not exist, recheck each
parent immediately before creating the parent, and stop on a symlink
parent. The manual parent creation above is the exact step; no
parent outside the approved set is created to make the record run.
The script also creates the record parent chain itself, but only
when every missing ancestor is approved exact or sits inside an
approved subtree. When a missing ancestor sits outside the approved
set, the script refuses and creates nothing. Either way the baseline
inventory includes the approved parents empty, because the parents
exist before the inventory runs.

## Run it

From the source repository, for example:

```sh
python3 skills/galleon-scaffold/scripts/check_write_set.py --json record \
  --root . --out .galleon/evidence/galleon-scaffold/write-set.json \
  --allow docs/state.md --allow .galleon/evidence/galleon-scaffold/
python3 skills/galleon-scaffold/scripts/check_write_set.py --json check \
  --root . --record .galleon/evidence/galleon-scaffold/write-set.json
```

Use the script's actual installed location after installation. Run
`record` after plan approval, after the approved parents exist, and
before every other write, including the scratch probe. Run `check`
after the work and the project checks, before recording state as
complete. Audit re-runs `check` against the same record before
writing its verdict, and audit cross-checks the record against the
accepted plan exact write set, because the record is self-attested
and the check alone proves consistency with the record only.

| Exit | Meaning | Agent response |
| --- | --- | --- |
| 0 | Complete; every changed path is inside the approved set | Save the output as evidence. The guard approves nothing; audit and the user still decide. |
| 1 | Complete; changed paths outside the approved set, each named | Stop. Report the named paths. Do not clean up outside the plan to make the guard pass. |
| 2 | Incomplete: malformed record, unreadable tree, or a bound exceeded | Record UNKNOWN with the exact command and reason. Never write a pass. |

The report names changed paths inside and outside the set, the
approved set, errors, and the limitation. Changed paths may be
sensitive, so review the report before sharing it.
