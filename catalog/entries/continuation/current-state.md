# Keep current state where the next session will find it

Layer: continuation. Entry (reviewed).

**Status: part evidence, part proposal.** The samples show records that stay
current when the work lands. No sample keeps one record with the active line,
what is open, the next action, and the last-true date. This entry gives the
observed practices, then this catalog's proposal, labelled as a proposal.

## The gap it answers

A new session must rebuild the answer from chat history, open pull requests,
or the maintainer's memory. The files rarely hold it in one place. A stale
forward record misleads more than a missing one. Readers took LFortran's 2019
roadmap and smooth-app's undated "Next" list as current plans.

## Fits when

- **Agent role:** routine. Every agent session starts without memory.
- **Work shape:** a continuing line.
- **Something smaller is enough** for a single job with no continuation.

## The practice

1. **Split the question.** Ask what a newcomer needs to know. Give each
   question its own record:

   | Question | Record | Updated when |
   | --- | --- | --- |
   | What changed since the last release? | Running release notes | Each change lands, in the same commit |
   | What is scheduled to go? | Removal register (see the decisions entry) | Something is deprecated |
   | What could be done? | An ideas list, labelled as possibilities, not plans | Ideas arrive |
   | What is known broken? | A known-bugs list | Triage |

2. **Update each record as part of normal work.** Tie each update to the
   change that makes it true.

3. **Do not keep a hand-kept roadmap.** A roadmap that nothing updates goes
   stale. curl's badge-required roadmap held one item finished in 2024. The
   file has not changed since.

4. **Add one current-state record.** No pilot keeps one. It answers "what is
   in progress, and what is the next action". It holds:
   - the active line of work and its goal;
   - what is done and checked;
   - what is open;
   - the next action;
   - the date it was last true.

   libkrun's README already states the active line and what is upcoming.

5. **Update it at the end of each session.** For one person directing agents,
   make the update a step of the agent's definition of done. It then happens
   as a side effect, like the release notes. The form matches Galleon's
   `memory/state.md`, which no pilot uses yet.

## Why it works

Records that change in the same commit as the work stay current. Django's
running release notes were current at the commit studied. A fresh reader
answered "what is being worked on now" from them. curl's roadmap was stale,
and two readers repeated its finished work. SCons, WooCommerce iOS, and andon
answered "what now" from running notes. Tying the current-state update to an
agent's done definition applies the same mechanism to the missing question.

## Limits

- The current-state record has no sample behind it. Its followability is
  pending the with-and-without success test.
- Whether a fresh reader finds the split records unaided is untested.
- Marks were checked at pinned commits read 2026-11-19 to 2026-11-27.
  Currency since then is unchecked.
- Only libkrun answered "what now, what next" from its files. Small libraries
  leave current state to the issue tracker.
- Committed agent plans (ArcadeDB) are the closest precedent. Their currency
  rests on the date in each file name.
- Stale roadmaps misled readers at claude-command-center and Chaos Mesh.
  andon and codecast answered "what now" cleanly.
- Forward records need a date a reader can see.

## Evidence

| Step | Evidence | Mark | Sample | Standing |
| --- | --- | --- | --- | --- |
| 1, 2 | [Django `docs/releases/6.2.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/releases/6.2.txt) | O (continuation) | catalog/samples/django-django.md | Authority |
| 1, 2 | [SCons `RELEASE.txt`](https://github.com/SCons/scons/blob/3c2504e00927cc31d5dcafe98103a6c688a4197a/RELEASE.txt) and `NEWS.d/` | O (continuation) | catalog/samples/scons-scons.md | Authority |
| 1, 2 | [WooCommerce iOS `RELEASE-NOTES.txt`](https://github.com/woocommerce/woocommerce-ios/blob/1a0b1e5d3b0d4dc41531e8b30dc8375eca1f5d6e/RELEASE-NOTES.txt) | O (continuation) | catalog/samples/woocommerce-woocommerce-ios.md | Authority |
| 1, 2 | [andon `CHANGELOG.md`](https://github.com/mitaku/andon/blob/c1603c49fe166240c6e728e9f68ba11839f22ef3/CHANGELOG.md) | O (continuation) | catalog/samples/mitaku-andon.md | Authority |
| 1, 2 | [FOSSBilling `UPGRADING.md`](https://github.com/FOSSBilling/FOSSBilling/blob/b4b6bdb2cabfcede3b177b8ddfb532e3892adcd2/src/core/Update/UPGRADING.md) | O (continuation) | catalog/samples/fossbilling-fossbilling.md | Authority |
| 1, 2 | [frappe `.pi/PLAN.md`](https://github.com/frappe/crm/blob/ec8135806c466015064e0fae28028ca819826a8c/.pi/PLAN.md) and [`.pi/SPEC.md`](https://github.com/frappe/crm/blob/ec8135806c466015064e0fae28028ca819826a8c/.pi/SPEC.md) | O (continuation) | catalog/samples/frappe-crm.md | Authority |
| 1, 2 | [codecast `QUARANTINE.md`](https://github.com/codecast-sh/codecast/blob/e9736827c13ee75b742b9a7e3a1dab6c42784922/QUARANTINE.md) and [`plans/README.md`](https://github.com/codecast-sh/codecast/blob/e9736827c13ee75b742b9a7e3a1dab6c42784922/plans/README.md) | O (continuation) | catalog/samples/codecast-sh-codecast.md | Authority |
| 1, 2 | [QuantEcon.py `AGENTS.md`](https://github.com/QuantEcon/QuantEcon.py/blob/be331ddc96894854565cf657a70c959a5e75a8c2/AGENTS.md) | Current work lives in umbrella issues with milestone sub-issues; the file points there | O (partial); `catalog/samples/quantecon-quantecon-py.md` | Illustration of an external record |
| 1, 2 | [ArcadeDB `docs/superpowers/`](https://github.com/ArcadeData/arcadedb/tree/3439a63fe6c6897799e1e7c9faf75f59bbcd715a/docs/superpowers) | O (continuation) | catalog/samples/arcadedata-arcadedb.md | Authority |
| 1, 2 | [curl `RELEASE-NOTES`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/RELEASE-NOTES), [`TODO.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/TODO.md), and [`KNOWN_BUGS.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/KNOWN_BUGS.md) | no mark; illustration | catalog/samples/curl-curl.md | Illustration |
| 2 | [claude-command-center `changelog.d/README.md`](https://github.com/amirfish1/claude-command-center/blob/d1aa20198376d81d1e11ea81e40ce2edc906bbe3/changelog.d/README.md) | no mark; illustration | catalog/samples/amirfish1-claude-command-center.md | Illustration |
| alt | mise session hooks and [`entire-search` skill](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/.agents/skills/entire-search/SKILL.md) | no mark; illustration | catalog/samples/jdx-mise.md | Illustration, with the tool limit |
| 3 | [curl `ROADMAP.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/ROADMAP.md) | counter-example | catalog/samples/curl-curl.md | Counter-example |
| 3 | [LFortran `doc/src/index.md`](https://github.com/lfortran/lfortran/blob/e9c8810bb1e6b38f829e333ca14200d86a37fbeb/doc/src/index.md) | counter-example | catalog/samples/lfortran-lfortran.md | Counter-example |
| 3 | [smooth-app `CONTRIBUTING.md`](https://github.com/openfoodfacts/smooth-app/blob/f1ea62f460b8337f91dba0798b3b5d9b94a95d67/CONTRIBUTING.md) | counter-example | catalog/samples/openfoodfacts-smooth-app.md | Counter-example |
| 3 | [claude-command-center `docs/roadmap.md`](https://github.com/amirfish1/claude-command-center/blob/d1aa20198376d81d1e11ea81e40ce2edc906bbe3/docs/roadmap.md) | counter-example | catalog/samples/amirfish1-claude-command-center.md | Counter-example |
| 3 | [Chaos Mesh `ROADMAP.md`](https://github.com/chaos-mesh/chaos-mesh/blob/394c75611132fdcf1c68a88bd35963d2dfe92b89/ROADMAP.md) | counter-example | catalog/samples/chaos-mesh-chaos-mesh.md | Counter-example |
| 3 | [Chaos Mesh `CHANGELOG.md`](https://github.com/chaos-mesh/chaos-mesh/blob/394c75611132fdcf1c68a88bd35963d2dfe92b89/CHANGELOG.md) | no mark; illustration | catalog/samples/chaos-mesh-chaos-mesh.md | Illustration |
| 3 | [nuqs `blog/2025.mdx`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/packages/docs/content/blog/2025.mdx) | counter-example | catalog/samples/47ng-nuqs.md | Counter-example |
| 4 | [libkrun `README.md`](https://github.com/libkrun/libkrun/blob/715c1c9857576c7a1e2057abcaf4a782ba527f97/README.md) | O (continuation) | catalog/samples/libkrun-libkrun.md | Authority |
| 4 | Galleon's `memory/state.md`, no sample yet | pending | no sample yet | pending |
| 5 | [nuqs `AGENTS.md`, "Exit Conditions"](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/AGENTS.md) | O (agent instructions) | catalog/samples/47ng-nuqs.md | Authority |

## Cost

Running release notes cost a line per change. The proposed record costs a few
lines per session, plus the discipline to keep it short.

## Alternative form

**Tool-captured session history** (mise) needs no writing discipline. It
depends on the tool and stays invisible to plain readers. Choose it only
alongside a file-based record, never instead of one.

Reviewed: 2026-12-09. Evidence checked against the cited samples.
