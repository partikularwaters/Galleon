# Verification and limits

## Earlier edition (superseded)

The guarded-engine edition recorded passing automated tests and bounded
pilot observations. No test count from that earlier edition is quoted here,
because the earlier edition's test record is not carried in this repository
tree and an earlier count must not be read as a count for this edition.
The lean nine-skill edition carried the four helper scripts forward; they
moved unchanged into structure, scaffold, and audit here, so the four older
helper results in this document carry over as helper evidence only. The
write-set guard is new in this edition, so no earlier result qualifies the
write-set guard. Three CLI
continuation trials on a manually adapted project recovered current work
without a visible skills catalog and repeatedly left stale
preparation-manifest references. None of this qualifies the four-skill kit
as shipped-skill bootstrap evidence. Full trial reports remain in this
repository's history, not carried in this document as current product evidence.

## This edition

The four skills (`galleon-structure`, `galleon-scaffold`, `galleon-audit`,
`galleon-catalog`) replace the earlier nine-skill edition. Earlier results do
not automatically qualify these revisions or a new installation route. This
edition completed an end-to-end chain proof on a disposable project in
December 2026. The structure session proposed a shape but did not invoke
the catalog. The operator caught that omission at the first gate, and a
separate catalog lookup session supplied amendments before the proposal
was accepted. Scaffold then built exactly the approved write set, and an
independent audit returned a verdict of PASS on every clause at the
stronger separation tier (different session and model from the builder).
The chain proof therefore does not establish that structure invokes the
catalog autonomously. One synthetic project and one run: a strong
usability signal, not proof for every project. No universal
agent or operating-system support is claimed. Named tools in the README
illustrate the use case.

The skills instruct the agent to follow the project's agreements and perform
appropriate checks. Five optional helpers estimate reading cost, check named local
link targets, compare selected file bytes, preview sibling-name collisions, and
check changed paths against a write set recorded before the work. The first four
helpers ship with Node.js fallbacks. The fifth helper, the write-set guard, is
Python-only today and has no Node.js fallback. The helpers do not approve work or
control edits. A passing write-set guard check proves consistency with the
self-attested guard record only, so audit cross-checks the record against the
accepted plan before a verdict relies on the guard result. Projects can require checks in their own
agreements, but following those rules still depends on agent behavior and human
review. The earlier guarded workflow engine is not bundled.

## Local checks of this edition

The optional reading-cost helper passed seven focused process tests on macOS with
Python 3.9.6. They cover approximate outputs, input preservation, duplicate files,
Unicode paths under restrictive output encoding, invalid inputs, and read bounds.
The [public regression tests](../tests/test_token_count.py) let contributors reproduce
these mechanics. The same seven checks also passed with Python 3.11.17 and 3.14.7
on 18 October 2026. The restrictive-encoding exercise is not native Windows evidence.

Local resource checks covered links and independently copied plain-name skill
directories for the four current skills. These checks support resource
availability and the helper's bounded behavior; they do not demonstrate automatic
skill discovery or progressive loading by a fresh agent in this edition. The
December 2026 chain proof in this document exercised discovery from an installed copy
on a disposable project.

The reading-cost routine remains optional, and its estimates are approximate.
No net token savings, automatic prevention of file bloat, or content-integrity
validation is claimed. Existing project procedures determine when it is useful.

## Optional local link helper

The [link helper](../skills/galleon-audit/link-checking.md) passed 13 focused checks on macOS
with Python 3.9.6. They cover real and missing targets, Unicode and space paths,
directory targets, path escape and symlinks, code examples, unsupported syntax,
coverage counts, resource bounds, detected input changes, no-write behavior, and
standalone execution. The [public tests](../tests/test_link_checking.py) reproduce
these checks. The same 13 checks also passed with Python 3.11.17 and 3.14.7 on
18 October 2026. The backtick-destination regression ensures literal path text is not
hidden by treating it as a code example.

This is a limited local-path checker, not a Markdown renderer or navigation audit.
Fragments, query behavior, external URLs, descriptions, and authority remain
unchecked. Unsupported constructs produce an incomplete result. Native Windows
process results are recorded under Native Windows repair checks; independent fresh-agent use is not established.

## Optional named-file inventory helper

The [inventory helper](../skills/galleon-audit/file-inventories.md) passed 12 focused checks
on macOS with Python 3.9.6. They cover capture/compare round trips, equal-length and
size changes, deletion, unlisted additions, duplicate and malformed baselines,
canonical path rules, symlinks, work bounds, controlled external changes, Unicode
output, separate hard-link identities, preservation, and standalone execution.
The [public tests](../tests/test_file_inventory.py) reproduce these mechanics.
The same 12 checks also passed with Python 3.11.17 and 3.14.7 on 18 October 2026.

Matching hashes establish only the listed bytes at observation time. Extra files,
file modes, Git state, meaning, and baseline provenance are not compared. The
helper does not save or refresh the baseline, restore files, or accept a result.
Unsafe or unreadable entries make comparison incomplete. Native Windows process
results are recorded under Native Windows repair checks; independent fresh-agent use is not established.

## Optional Node.js fallbacks

Each of the four older helpers also ships as a Node.js script. The write-set
guard has no Node.js script and no Node.js fallback, so no parity result in
this section covers the write-set guard. The Node.js script is a fallback,
not a complete equivalent. Parity is defined against Python 3.14 on tested
inputs, with the named exceptions recorded in this section. The
[parity tests](../tests/test_fallback_parity.py) run the Python helper and
the Node.js
script on identical disposable inputs and require the same exit status and
byte-identical standard output; error text is compared by its leading label only. They
cover capture and compare round trips, malformed and oversized baselines, path rules,
symlinks, work bounds, Unicode and whitespace handling, occupied and duplicate names
across case-folding families, the 4,096-sibling limit, fenced and inline code, line
separators, percent-encoding, scheme-like and unusual URL targets, unsupported syntax,
input preservation, and command-line parsing: abbreviated options, dash-prefixed names,
`--`, help, and usage errors. Seeded randomized cases also generate command lines,
Markdown documents, text, file names, and sibling names. `GALLEON_PARITY_SEED` and
`GALLEON_PARITY_ROUNDS` explore more of them.

Observed on 18 October 2026, on macOS 26.7 with Node.js 22.23.3:

- The reading-cost fallback passed 7 parity checks with Python 3.14.7, 3.11.17, and
  3.9.6.
- The link fallback passed 14 parity checks with Python 3.14.7 and 3.11.17. With
  Python 3.9.6, 11 passed and 3 failed. Five of the failing cases were spellings that
  3.9.6's URL splitting handles differently: a leading space inside an angle
  destination, and bracketed hosts after a single-letter scheme, such as `a://[bad]/x`.
  The two failing randomized-document cases were not traced.
- The inventory fallback passed 11 parity checks with all three versions.
- The collision fallback passed 11 parity checks with all three versions. Two more
  skip on macOS, because the filesystem is case-insensitive and rejects names that are
  not valid UTF-8.
- Command-line parsing passed 2 parity checks with Python 3.14.7. They skip on 3.11.17
  and 3.9.6, because argparse changed after 3.11. For example, `-1x` is an unknown
  option in 3.11 and a name in 3.14.
- Node.js refused invalid UTF-8 arguments with all three versions.
- A deeper run with 25 rounds and another seed passed with Python 3.14.7.

The shipped parity tests skip entirely below Python 3.11. The Python 3.9.6 results come
from a one-off run with that gate removed.

Deep checks, shipped as opt-in [tests](../tests/deep/), are configured to run weekly in
continuous integration and on demand. Normal test discovery skips them. Run them locally
with `GALLEON_DEEP=1 python3 -B -m unittest discover -s tests/deep`:

- Random command lines parse identically under Python 3.14 argparse and the Node.js
  parsers: 20,000 for each of the four helpers by default, set by `GALLEON_DEEP_CASES`. Under Python 3.11, a
  one-off run found about 1% of 20,000 such command lines differed.
- Name folding matches Python `casefold` for every code point both runtimes assign:
  292,531 with Python 3.14 and Node.js 22.23.3.
- Folder-name byte decoding matches Python's for 359,159 byte strings.

Each deep check failed when the fix it covers was deliberately broken.

One-off check that is not shipped:

- Deliberately breaking each of five fixes made the parity tests fail.

Known limits:

- Each runtime uses its own Unicode data. Python 3.14 uses Unicode 16, and Node.js
  22.23.3 uses Unicode 17. Name folding differed for 56 code points, each involving a
  character new in Unicode 17.
- Node.js cannot see the original bytes of an argument that is not valid UTF-8. It stops
  with status 2 and prints nothing to standard output for any argument containing
  U+FFFD, including a valid one that Python would accept.
- Help output matches apart from the program name only when standard output is not a
  terminal and `COLUMNS` is unset. In a terminal, Python 3.14 colors its help, and it
  wraps help to `COLUMNS`; Node.js does neither. Operating-system error details are not
  reproduced.
- Not established: Node.js 26, fresh-agent use, and Python/Node.js parity for Windows
  reparse-point types other than symbolic links. Node.js 18 and 20 are past end of
  life and not supported. The Linux, Windows, and Node.js 24 suite results are
  recorded under Native Windows repair checks.
- PowerShell versions are planned but not yet available.

## Optional sibling-name collision helper

The [collision helper](../skills/galleon-scaffold/collision-checking.md) passed 11 focused
checks on macOS with Python 3.9.6. They cover clean and absent parents, occupied
files/directories/dangling links, case and Unicode equivalents, duplicate proposals,
portable invalid names, unsafe ancestry, simulated inaccessible listings, work
bounds, detected listing changes, preservation, ASCII-safe output, and standalone
execution. The [public tests](../tests/test_collision_checking.py) reproduce these
checks. The same 11 checks also passed with Python 3.11.17 and 3.14.7 on 18 October
2026.

The NFC-and-case-folding policy is conservative, not a filesystem emulator. A clear
preview neither reserves names nor establishes ownership or write safety. Recheck
before authorized creation. Native Windows process results are recorded
under Native Windows repair checks;
independent fresh-agent use remains unverified.

## Optional write-set guard helper

The [write-set guard helper](../skills/galleon-scaffold/write-set-guard.md) passed 12 focused
checks in the repository test suite. The checks cover an inside-set addition and
modification, an outside-set addition, modification, and deletion, pre-existing dirt
baselined rather than counted, ignored and untracked paths seen, a malformed record
failing closed, overwrite and invalid approved paths refused, `.git` churn excluded, a
symlink target change caught without following the symlink, a symlink inside the
approved subtree pointing outside the root failing as an outside-set change, a
fresh-root record creating only approved parents, and text output naming outside
paths. The [public tests](../tests/test_write_set_guard.py) reproduce these checks.

The write-set guard is Python-only today. The write-set guard has no Node.js
fallback and no parity checks, so a project without Python records UNKNOWN with the
exact command and reason and never writes a pass. The guard record is self-attested:
the builder records the approved set, so a passing check proves consistency with the
record only. Audit cross-checks the record approved set, the baseline exclusions, and
the changed paths inside the set against the accepted plan exact write set before a
verdict relies on the guard result. The baseline inventory itself is taken from the
record, so the guard does not independently prove the baseline.

The helper suite contains 55 Python helper checks and 48 Node.js parity checks
across the five helpers, with parity checks covering only the four older helpers
that ship Node.js fallbacks. The full repository suite contains 112 tests. Those
counts cover the helper, parity, and repository tests; the repository consistency
tests recount the counts and fail when a quoted count drifts from the tests.

## Native Windows repair checks

The first CI run on commit `d92be57` passed all nine non-Windows jobs but failed
all four native Windows jobs. Branch diagnostics then identified two metadata
differences in Python: change time can disagree between a path lookup and an open
file on Python 3.14, and `.exe` paths can have different mode bits from their open
handles. The repair compares device/file identity, size, and modification time on
Windows in both runtimes. It retains regular-file, directory, symlink, and read-bound
checks, but the Windows stability comparison is weaker. Equal-size edits preserving
modification time may escape detection; Linux and macOS keep their existing checks.

The four Node.js fallback helpers now use Windows line endings for stdout
and stderr on Windows. The write-set guard has no Node.js fallback, so no
Windows Node.js result covers the write-set guard.
Both link checkers reject trailing spaces or dots and reserved punctuation in local
path components on every platform, as the [link guide](../skills/galleon-audit/link-checking.md)
explains. The Node.js link checker also matches Python's Windows rejection of control
characters. These are bounded helper policies, not a complete filesystem emulator.

On 18 October 2026, all thirteen test jobs passed on branch commit `93e0ae8` in
[the full verification run](https://github.com/partikularwaters/Galleon/actions/runs/39069159259).
Windows failures were required to fail the workflow. The twelve matrix jobs cover
Linux, macOS, and native Windows, each with Python 3.11 and 3.14 and Node.js 22 and
24. The additional Ubuntu 24.04 job passed the Python helper suite on Python 3.9.25.
The opt-in deep job also passed on Linux with Python 3.14.8 and Node.js 22.23.3;
the same three checks passed when run by hand on macOS with Python 3.14.7.

The native Windows jobs used Windows Server 2025, Python 3.11.9 and 3.14.8, and
Node.js 22.23.3 and 24.21.0. Windows skips the two POSIX byte cases and the
case-sensitive sibling case; Python 3.11 also skips the two argument-edge tests
that follow Python 3.14 argparse. Linux with Python 3.14 passed without skips,
including case-sensitive and undecodable sibling names.

These results qualify the exercised helper process behavior and Python/Node.js
parity on those runtimes. They do not establish every Windows reparse-point type,
equivalent Node.js handling of all Python reparse checks, skill discovery, or
fresh-agent use. Python 3.9 helper support was exercised on Linux, not Windows.

## Independent trial before v1

Before a v1 decision, identify an exact commit and observe installation, discovery,
resource loading, a bounded real job, and continuation. Use the [verification record](independent-verification.md)
and disclose failures and interventions. Any executable installer introduced later
needs its own appropriate checks. Do not infer human acceptance from passing tests.

## Durability without installed skills

The three-phase lifecycle describes the intended transfer of procedural guidance
into project-owned records. Existing link checks and fresh-session continuation
claims do not by themselves establish operation without Galleon installed.

The continuation trials summarized under Earlier edition recorded
plain-language recovery, a bounded readiness review, and separate
fresh-session recovery in copies of one manually adapted project without a visible
skills catalog. All three recovered the latest review, but all left stale
preparation-manifest references, and some reports overstated evidence.
That trial supports the exercised project-owned continuation route, not the full bootstrap
lifecycle, universal compatibility, or the independent unfamiliar-reader trial.

The [verification record](independent-verification.md#optional-observation-of-operation-without-galleon)
provides a scoped observation for a fresh session without Galleon skills or prior
conversation context. Report navigation separately from any authorized bounded
task execution, disclose interventions, and limit claims to the exercised job and
environment. This observation is useful when independence matters, not a mandatory
ceremony for every project or save.
