# Intake of sourced candidates

2026-11-23. This is the scan-depth intake of `../sourcing/candidates.md`, the
Gemini run's 36 candidates committed at `b75b970`. It follows "Intake of sourced
candidates" in `method.md`. Gemini's notes are treated as leads, and every
result below was re-observed by this run.

## What was checked

The raw outputs are in `../scratch/intake/`. The scripts are `verify.py` and
`recheck.py`, and they wrote their results to `results.json` and
`recheck.json`.

| Check | How | Source and date |
| --- | --- | --- |
| Repository and commit exist | Authenticated GitHub API | 2026-11-23 |
| Each listed path exists at the commit | Recursive tree at the commit, or the contents API where the tree was truncated (zephyr); missing paths searched by filename elsewhere in the tree | 2026-11-23 |
| OpenSSF badge | The claimed ID's record, then a lookup by repository URL | bestpractices.dev JSON, 2026-11-23 |
| ossrules.md membership | Full project list (100 projects) | ossrules.md API, 2026-11-23 |
| CNCF maturity | `project:` field in the CNCF landscape | `cncf/landscape` at `dad8b96a85dc` |
| Apache status | ASF projects list | projects.apache.org, 2026-11-23 |
| Activity | Distinct non-bot commit authors in the 12 months before 2026-11-23, and how many of them made 5 or more commits | GitHub API; up to 1,000 commits per repository |

Activity is a proxy for the collaboration dimension, not a value for it.
Commit authors are not the same as decision holders. Squash merges credit the
author of the pull request, and repositories that merge through bots or
mailing lists are undercounted. Collaboration values are assigned at standard
depth from the governance records.

## How accurate the candidate list was

| Claim type | Claimed | Confirmed | Notes |
| --- | --- | --- | --- |
| Repository and commit | 36 | 36 | All exist at the stated commits |
| Listed file paths | 150 | 114 | 36 (24%) are not at the stated path; some match only files under `vendor/` or other packages |
| OpenSSF badge IDs | 21 | 2 | Only curl (63, gold) and Zephyr (74, gold) are right. The other 19 IDs point to unrelated projects or do not exist. Lookup by URL finds real passing badges for 7 of those 19 projects under different IDs |
| Badge levels | 2 silver claims | 0 | CRI-O and Pillow hold passing badges, not silver |
| ossrules.md listing | 11 | 8 | Mastodon, FastAPI, and Hono are not in ossrules.md |
| Foundation status | 16 | 11 | CNCF graduated and Apache top-level confirmed. Linux Foundation hosting (Cloud Hypervisor, Zephyr, and AsyncAPI) is not a maturity level. The OpenJS status of Express and the CNCF entry for `cncf/foundation` are not verified |
| FOSS Governance Collection listing | 3 | 0 | Not checkable: the collection lives in Zotero, which this run did not query |
| Scale ("regular contributors") | 36 | Not comparable | No definition was given. Several "small" claims sit far above the proxy: Ghostty 21, Cal.diy 31, Tetragon 20, and Cloud Hypervisor 18 authors with 5 or more commits |

The summary in `candidates.md` says every candidate has a qualifying signal.
After verification, 14 do not.

## Verified signals per candidate

Marks follow `method.md`:
- G (graduation). "Parent" means the status belongs to the umbrella project.
- B (OpenSSF badge), with the ID found by repository URL.
- C (curated by others).

The "Active 5+" column counts authors with five or more commits in the 12
months.

| Candidate | Kind (claimed) | Active 5+ | Verified marks | Intake |
| --- | --- | --- | --- | --- |
| apache/superset | Application Software | 20 | G (ASF top-level) | Pool |
| apache/arrow | Non-Web Libraries | 31 | G (ASF top-level) | Pool |
| containerd/containerd | System Software | 13 | G (CNCF graduated); B 1271 passing | Pool |
| cri-o/cri-o | System Software | 16 | G (CNCF graduated); B 2298 passing | Pool |
| coredns/coredns | System Software | 12 | G (CNCF graduated); B 1250 passing | Pool |
| helm/helm | Software Tools | 17 | G (CNCF graduated); B 3131 passing | Pool |
| prometheus/prometheus | Software Tools | 24 | G (CNCF graduated); B 486 passing | Pool |
| cilium/tetragon | System Software | 20 | G parent (Cilium graduated) | Pool |
| open-telemetry/opentelemetry-specification | Documentation | 13 | G parent (OpenTelemetry graduated); B 11058 passing | Pool |
| open-telemetry/opentelemetry.io | Documentation | 12 | G parent (OpenTelemetry graduated) | Pool |
| kubernetes/website | Documentation | 7 | G parent (Kubernetes graduated) | Pool |
| zephyrproject-rtos/zephyr | System Software | 53 | B 74 gold | Pool |
| curl/curl | Software Tools | 15 | B 63 gold | Pool |
| python-pillow/Pillow | Non-Web Libraries | 9 | B 6331 passing | Pool |
| withastro/astro | Web Libraries | 12 | B 6178 passing; C ossrules.md | Pool |
| ghostty-org/ghostty | Application Software | 21 | C ossrules.md | Pool |
| calcom/cal.diy | Application Software | 31 | C ossrules.md | Pool |
| 47ng/nuqs | Web Libraries | 2 | C ossrules.md | Pool |
| better-auth/better-auth | Web Libraries | 8 | C ossrules.md | Pool |
| astral-sh/ruff | Software Tools | 13 | C ossrules.md | Pool |
| astral-sh/uv | Software Tools | 8 | C ossrules.md | Pool |
| jdx/mise | Software Tools | 4 | C ossrules.md | Pool |
| laurent22/joplin | Application Software | 6 | None verified | Hold |
| mastodon/mastodon | Application Software | 10 | None verified | Hold |
| zulip/zulip | Application Software | 29 | None verified | Hold |
| cloud-hypervisor/cloud-hypervisor | System Software | 18 | None verified | Hold |
| fastapi/fastapi | Web Libraries | 3 | None verified | Hold |
| honojs/hono | Web Libraries | 7 | None verified | Hold |
| expressjs/express | Web Libraries | 2 | None verified | Hold |
| tokio-rs/tokio | Non-Web Libraries | 15 | None verified | Hold |
| pallets/click | Non-Web Libraries | 6 | None verified | Hold |
| serde-rs/serde | Non-Web Libraries | 2 | None verified | Hold |
| pydantic/pydantic | Non-Web Libraries | 8 | None verified | Hold |
| asyncapi/spec | Documentation | 0 | None verified | Hold |
| cncf/foundation | Documentation | 11 | None verified | Hold |
| scientific-python/specs | Documentation | 1 | None verified | Hold |

**Pool:** 22 candidates with at least one verified qualifying signal. They can
become samples after study at standard or deep depth.

**Hold:** 14 candidates with no verified qualifying signal. Under `method.md`
they can still qualify through the followability check (O mark), or through a
signal found later. Hold is not rejection; several are well-known projects whose
signals were simply misreported.

## Paths that were not where the list said

These matter because a sample cites files by permalink. The full list is in
`../scratch/intake/recheck.json`. Examples:

- **Only vendored copies exist.** containerd `GOVERNANCE.md` and `SECURITY.md`,
  and Tetragon `GOVERNANCE.md`, match only files under `vendor/`. The
  project-level records may live in an organization-wide repository. That is
  not verified.
- **Absent anywhere in the tree:** Express `Governance.md`, `Contributing.md`,
  and `Security.md`; Click `docs/governance.rst`, `CONTRIBUTING.rst`, and
  `CHANGES.rst`; Helm `GOVERNANCE.md`; Prometheus `GOVERNANCE.md`; Cloud
  Hypervisor `docs/design.md` and `docs/architecture.md`; and several Zephyr
  files.
- **In a different location:** FastAPI's contribution guide is at
  `docs/en/docs/contributing.md`. Hono's is at `docs/CONTRIBUTING.md`. Pillow's
  security policy is at `.github/SECURITY.md`.

GitHub applies community health files from an organization's `.github`
repository when a project lacks its own. That would explain some absences, but
the catalog must cite the file that actually holds the practice, and none of
these were checked.

## Thin cells after intake

Counting the pool only, at the proxy's small-project threshold of fewer than 10
authors with 5 or more commits:

- **Decisions.** No small pooled candidate has a decision process in its own
  repository. The pooled decision processes are OpenTelemetry's OTEPs, Ruff's
  rule proposals, and Superset's proposals; Helm's proposals live in another
  repository.
- **Continuation.** No small pooled candidate has a roadmap or status record.
  Pooled examples are containerd, CRI-O, and curl.
- **Kinds.** Application Software has no small pooled candidate.

That matches the sourcing run's own note that small projects keep decisions in
commits, pull requests, and agent files rather than in dedicated records. It is
also the situation Galleon is built for: small projects are where these records
are missing.
