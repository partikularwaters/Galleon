# Write a reading order for each audience, and keep the map in the repository

Layer: orientation. Entry (reviewed).

## The gap it answers

A newcomer, person or agent, lands at a commit and cannot find the project's purpose, structure, or where to ask questions. The files exist without a path through them: curl's reading list points mostly to website URLs, and ArcadeDB's orientation documents lack a unified map across eighteen Maven modules.

## Fits when

- **Work shape:** a repository newcomers must read before changing, serving users, contributors, and agents, where filenames alone do not explain the structure.
- **Decision authority:** any.
- **Agent role:** routine, where agents are regular readers. Agents have no memory of earlier visits, so the map and invariants belong in the first file read.
- **Smaller scope suffices** when the public API is the whole story: a usage section and generated API docs orient small-library readers (retry-go).

## The practice

1. **Write one entry per audience, naming who it serves.** Users, contributors, and agents each get a door. nuqs puts the user manual in `README.md`, structure in `CONTRIBUTING.md`, and a map in `AGENTS.md`.
2. **Make the first entry a sequential reading order with in-repo paths.** Django's `README.rst` orders install, tutorials, deployment, and guides using paths like `docs/intro/install.txt`; website links alone leave commit readers stranded.
3. **Put invariants first in the agent entry.** Rules an agent must not break precede setup. nuqs opens `AGENTS.md` with four principles; mise keeps "Rules to preserve" in `docs/architecture.md`.
4. **Keep a repository map or layout table.** Name directory contents, the composition root, and generated files. grok-build pairs a layout table with package naming and generated-file labels; mise's architecture file lists generated files.
5. **Keep subsystem maps beside the code.** A subsystem README works: woocommerce-ios documents hardware, networking, storage, and state flow; chaos-mesh keeps `controllers/README.md`.
6. **Verify the doc index in CI.** andon keeps English and Japanese indices and checks them in CI so they cannot drift.
7. **Name the right record for common questions.** Say where to file issues, find decisions, and ask. quantecon points beginners to issue-tracker entry points.
8. **Review the map on structural commits and label generated files.** mise updated `docs/architecture.md` on the commit date; a 2026-11-22 commit reviewed every docs page against code.

## Why it works

Separate doors send users to user docs and agents to the map. Top-level invariants prevent common breakage before edits. In-repo paths work offline at a commit, and CI-verified maps stay true instead of contradicting themselves.

## Evidence

Sample files: nuqs `catalog/samples/47ng-nuqs.md`; Django
`catalog/samples/django-django.md`; training-material
`catalog/samples/galaxyproject-training-material.md`; curl
`catalog/samples/curl-curl.md`; mise `catalog/samples/jdx-mise.md`;
grok-build `catalog/samples/xai-org-grok-build.md`; woocommerce-ios
`catalog/samples/woocommerce-woocommerce-ios.md`; chaos-mesh
`catalog/samples/chaos-mesh-chaos-mesh.md`; andon
`catalog/samples/mitaku-andon.md`; quantecon
`catalog/samples/quantecon-quantecon-py.md`; ArcadeDB
`catalog/samples/arcadedata-arcadedb.md`.

| Step | Sample | What it shows | Marks | Standing |
| --- | --- | --- | --- | --- |
| 1, 3 | [nuqs `README.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/README.md), `CONTRIBUTING.md`, `AGENTS.md` | One entry per audience; agent invariants first; a repository map | pending | Illustration for steps 1 and 3; orientation followability pending |
| 2 | [Django `README.rst`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/README.rst) and [`new-contributors.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/contributing/new-contributors.txt) | A reading order naming in-repo paths; a separate first-steps guide for new contributors | pending | Illustration for step 2; orientation O for agents, newcomer order untested |
| 2 | training-material onboarding | Incremental onboarding curriculum: typo, attribution metadata, then a full tutorial | pending | Illustration for step 2; orientation followability pending |
| 2 | [curl `docs/CONTRIBUTE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/CONTRIBUTE.md) | Reading list points mostly to website URLs, not repo paths; a repo-only reader gets links outward | B | Illustration (gold covers orientation); counter-example only for step-2 reading-order form; followability partial |
| 3, 4, 8 | [mise `docs/architecture.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/docs/architecture.md), `docs/README.md`, `AGENTS.md`, `llms.txt` | Current map with "Rules to preserve" and a generated-file list; product description for language models | pending | Illustration for steps 3, 4, and 8; agent-facing orientation confirmed (O), general orientation pending |
| 4 | grok-build | Layout table, package naming, composition root, and generated-file labels | O | Authority for step 4 |
| 5 | woocommerce-ios `docs/` | Architecture overview plus subsystem docs for hardware, networking, storage, and state flow | counter-example | Illustration for step 5; counter-example for orientation (four stale README claims) |
| 5 | chaos-mesh `controllers/README.md`, `AGENTS.md` | A README beside the controllers; an agent entry naming what to read first | O | Authority for step 5 |
| 6 | andon `README.md`, `README.ja.md`, `docs/design.md` | Doc indices in English and Japanese, verified in CI | O | Authority for step 6 |
| 7 | andon `docs/decisions/`, `SECURITY.md`, `README.md` | Names where decisions live, where to report privately, and how to contribute | O | Authority for step 7 |
| 7 | quantecon | Points beginners to entry points in the issue tracker | pending | Illustration for step 7; orientation followability pending |
| Gap | ArcadeDB `README.md` and companion files | Many orientation documents, but no unified architectural map across eighteen Maven modules | pending | Illustration (gap); orientation followability pending |

## Limits

- The practice assumes the repository is a front door; in fossbilling, frappe-hrms, and mudlet, orientation text points externally (mudlet defers compile instructions to a wiki).
- Small libraries need no map: retry-go records API signatures and usage examples without architecture walkthroughs.
- Currency is often unchecked: nuqs `api-design.md` (2026-02-09) was not checked against code, and mise's two architecture copies were not checked for agreement.
- Signal coverage differs. Orientation followability is O for andon, chaos-mesh, frappe-crm, frappe-hrms, praxis, longhorn, django (agents), and grok-build; partial for curl; and pending for nuqs, mise (agent orientation confirmed), training-material, quantecon, and ArcadeDB.
- No documented case shows a stale reading order causing failure. woocommerce-ios's stale README is an orientation counter-example, and lfortran's stale roadmap misled on continuation, so neglect's cost stays inferred.

## Cost

- A reading order costs one README section listing in-repo paths.
- A repository map costs a directory table beside code, plus a build list for generated-file labels.
- CI verification costs one check (andon); without it, indices rot silently.
- An invariants section costs a short list reviewed when rules change.

## Alternative form

**Generated API documentation, for a small library.** retry-go generates README API signatures from doc comments when the exported surface is the whole story, though it does not orient contributors or agents.

## Open questions

- Why some repositories keep a strong map (grok-build, andon) and others do not (curl) is unexplained by the packet.

Reviewed: 2026-12-09. Evidence checked against the cited samples.
