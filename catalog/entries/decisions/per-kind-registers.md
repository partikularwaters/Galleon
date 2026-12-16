# Record decisions by kind, and let checks remember deadlines

Layer: decisions. Entry (reviewed).

## The gap it answers

Consequential decisions happen but do not surface later. A project may
promise a decision log that nobody keeps. In the nuqs pilot, the agent docs
tell agents to log architectural decisions in a section that was never
created.

## Fits when

- **Work shape:** a continuing line where the same kind of decision recurs.
  The commonest is "remove or retire something".
- **Decision authority:** any. The register needs no voting body.
- **Agent role:** routine. This is where the check form pays off most,
  because agents do not remember deadlines between sessions.
- **Something smaller is enough** when decisions are rare and one-off. A
  dated line in the commit message or changelog will do.

## The practice

Skip the open-ended log. Find the one or two kinds of decision the project
makes again and again, and give each kind a standing register:

1. **One register per recurring kind.** Examples: "scheduled removals", and
   "experimental features and what they need to graduate". Each entry gives
   what was decided, why, when it takes effect, and how to object.
2. **Timing fixed by a written policy,** not decided case by case. For
   example: deprecated features keep working with a warning for at least two
   releases, then go.
3. **Deadlines carried in the code.** Mark each deprecated spot with the
   version that removes it, so the deadline cannot be forgotten. The strongest
   form makes a check or the build fail when that version arrives, so any
   person or agent working in the code meets the deadline.
4. **Criteria written in advance** for decisions that depend on a condition,
   such as graduating an experiment. The later decision becomes a check
   against the list.
5. **One short general rule** for everything else, such as: discuss openly;
   without agreement, the decider makes the call. See the governance entry
   "Who decides, and what happens if they cannot".

## Why it works

Decisions of one kind look alike, so a register gives them one shape and one
place. Maintenance happens as a side effect: deprecating something means
adding a line. Deadlines in code turn "remember to remove this later" into a
failing check, which matters most when the work is spread across many agent
sessions.

## Evidence

| Step | Sample | What it shows | Mark | Standing |
| --- | --- | --- | --- | --- |
| 5 | [curl `GOVERNANCE.md`, "Decisions"](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/GOVERNANCE.md) | A one-paragraph general rule: discuss, seek consensus, the area expert decides | O (decisions); `catalog/samples/curl-curl.md` | **Authority** |
| 1, 4 | [curl `DEPRECATE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/DEPRECATE.md) and [`EXPERIMENTAL.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/EXPERIMENTAL.md) | Two registers: removals with dates and reasons (97 commits since 2018), and graduation criteria written in advance | no mark; illustration; `catalog/samples/curl-curl.md` (the sample says the register earns no mark) | Illustration |
| 1, 2, 3 | [Django `deprecation.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/deprecation.txt) and [`django/utils/deprecation.py`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/django/utils/deprecation.py) | A removal register kept for 17 years (510 commits); a written timing policy; warning classes named after their removal version | O (decisions) for the register; no mark; illustration for the code; `catalog/samples/django-django.md` | Illustration |
| 3 | mise `AGENTS.md`, ["Deprecation Policy"](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/AGENTS.md) | Deprecations recorded in code with a removal version; a check fires when it arrives; temporary code fails the build at its deadline | no mark; illustration; `catalog/samples/jdx-mise.md` (no decisions mark in that sample) | Illustration |
| 1 | [nuqs `.agents/docs/git-workflow.md`](https://github.com/47ng/nuqs/blob/3fb340529b6da70402e8bb93610f1a6d399506d9/.agents/docs/git-workflow.md) | Prescribes an open-ended decision log that does not exist | counter-example; `catalog/samples/47ng-nuqs.md` | **Counter-example** |
| 1 | [libkrun `CONTRIBUTING.md`](https://github.com/libkrun/libkrun/blob/715c1c9857576c7a1e2057abcaf4a782ba527f97/CONTRIBUTING.md) | Commit bodies declared the permanent decision record, because rebase merging drops pull request text | O (decisions); `catalog/samples/libkrun-libkrun.md` | Illustration of a register-free form |
| 3 | [QuantEcon.py `notebooks.py`](https://github.com/QuantEcon/QuantEcon.py/blob/be331ddc96894854565cf657a70c959a5e75a8c2/quantecon/util/notebooks.py) | Deprecations dated in docstrings and packaging metadata with a removal version; the reader found them, the prose-only study did not | O (partial); `catalog/samples/quantecon-quantecon-py.md` | Illustration |
| 4 | [awkward `CONTRIBUTING.md`](https://github.com/scikit-hep/awkward/blob/5420777f7c51da25ff84d74355064084d696f17b/CONTRIBUTING.md) | An undecided question (when the `@experimental` mark comes off) stated as undecided | O (decisions); `catalog/samples/scikit-hep-awkward.md` | Illustration |
| 1 | [retry-go `retry.go`](https://github.com/avast/retry-go/blob/360fd4569c6de50e6da6cfd8832057de428cec15/retry.go) | Breaking-change history kept in the package doc comment, so it renders in the API docs | O (decisions); `catalog/samples/avast-retry-go.md` | Illustration |
| 1 | [azure-dev `docs/architecture/`](https://github.com/Azure/azure-dev/tree/5538bb9a91dbbacbc47a23b80f58c42790e23868/docs/architecture) | An ADR template with a single ADR beside architecture overviews: the register exists but is barely used | no mark; illustration; `catalog/samples/azure-azure-dev.md` | Illustration |
| 1 | [rpm `philosophy.md`](https://github.com/rpm-software-management/rpm/blob/4c609d887e076bf6b34d0a361e9996a7ee1c5f64/docs/manual/philosophy.md) and [`rpm-design.7.scd`](https://github.com/rpm-software-management/rpm/blob/4c609d887e076bf6b34d0a361e9996a7ee1c5f64/docs/man/rpm-design.7.scd) | Standing design principles instead of a log; a reader found them, the study did not | O (decisions); `catalog/samples/rpm-software-management-rpm.md` | Illustration |
| 3 | [rpm `rpmlua.cc`](https://github.com/rpm-software-management/rpm/blob/4c609d887e076bf6b34d0a361e9996a7ee1c5f64/rpmio/rpmlua.cc) | Deprecations in code with introducing and removal versions, enforced at runtime | no mark; illustration; `catalog/samples/rpm-software-management-rpm.md` | Illustration |
| 1 | [training-material `gtn-adr.md`](https://github.com/galaxyproject/training-material/blob/2372a1c2ac0595c08365fab5fd9c08f932fde0a1/topics/contributing/faqs/gtn-adr.md) | Four ADRs kept as contributor FAQ pages, written for contributors rather than developers | no mark; illustration; `catalog/samples/galaxyproject-training-material.md` | Illustration |
| 1 | [FOSSBilling `GOVERNANCE.md`](https://github.com/FOSSBilling/FOSSBilling/blob/b4b6bdb2cabfcede3b177b8ddfb532e3892adcd2/GOVERNANCE.md) | Only proposals filed as issues count as decisions; chat is for ideas. The register is the tracker, named in a file | no mark; illustration; `catalog/samples/fossbilling-fossbilling.md` (no decisions mark in that sample) | Illustration |
| 1 | [andon `docs/decisions/`](https://github.com/mitaku/andon/tree/c1603c49fe166240c6e728e9f68ba11839f22ef3/docs/decisions) and [`docs/adr/`](https://github.com/mitaku/andon/tree/c1603c49fe166240c6e728e9f68ba11839f22ef3/docs/adr) | One-file-per-decision append-only logs (`YYYY-MM-DD-*.md`) and numbered ADRs so concurrent agent branches do not conflict on a shared table; superseded choices are counter-referenced | O (decisions); `catalog/samples/mitaku-andon.md` | **Authority** |
| 1, 3 | [codecast `docs/architecture/decisions-as-documents.md`](https://github.com/codecast-sh/codecast/blob/e9736827c13ee75b742b9a7e3a1dab6c42784922/docs/architecture/decisions-as-documents.md) and [`docs/principles.md`](https://github.com/codecast-sh/codecast/blob/e9736827c13ee75b742b9a7e3a1dab6c42784922/docs/principles.md) | Architecture decision models and empirical principles mined from agent session corrections, alongside dated source-level deprecation timelines | O (decisions); `catalog/samples/codecast-sh-codecast.md` | Illustration |
| 1 | [praxis `docs/project-proposals/praxis-chat-app-proposal.md`](https://github.com/praxis-app/praxis/blob/6539684146d95ce5fc49eacabbcb068110e7c02e/docs/project-proposals/praxis-chat-app-proposal.md) | Original V1 proposal preserved as written while the codebase moved from Express/Node to Rust/Axum; no active decision log | counter-example; `catalog/samples/praxis-app-praxis.md` | **Counter-example** |
| 1 | [Longhorn `enhancements/`](https://github.com/longhorn/longhorn/tree/0321ced5c16eeace7babad218efaca7a98ef5d0d/enhancements) | 106 enhancement proposals (LEPs) governing multi-organization architectural changes with goals, API changes, and upgrade plans | O (decisions); `catalog/samples/longhorn-longhorn.md` | Illustration |
| 1 | [Chaos Mesh `GOVERNANCE.md`](https://github.com/chaos-mesh/chaos-mesh/blob/394c75611132fdcf1c68a88bd35963d2dfe92b89/GOVERNANCE.md) | Major design proposals live in an external RFC repository (`chaos-mesh/rfcs`), while subsystem design notes stay in-tree | O (decisions); `catalog/samples/chaos-mesh-chaos-mesh.md` | Illustration |
| 1, 2, 3, 4 | [frappe/frappe `deprecation_dumpster.py`](https://github.com/frappe/frappe/blob/7240878b4dde39413601bf966bbc644b3873d822/frappe/deprecation_dumpster.py), [`RETIRING.md`](https://github.com/frappe/frappe/blob/7240878b4dde39413601bf966bbc644b3873d822/frappe/desk/RETIRING.md), and [`ui/island/decisions/`](https://github.com/frappe/frappe/tree/7240878b4dde39413601bf966bbc644b3873d822/ui/island/decisions) | Centralized deprecation catalog with current-plus-two removal targets, a condition-triggered retirement register, and subsystem-scoped ADR directories | O (decisions); `catalog/samples/frappe-frappe.md` | **Authority** |
| 1 | [frappe/crm `.pi/ARCHIVE.md`](https://github.com/frappe/crm/blob/ec8135806c466015064e0fae28028ca819826a8c/.pi/ARCHIVE.md) | Immutable log of architectural decisions and rejected options, kept separate from `.pi/PLAN.md` and `.pi/SPEC.md` | O (decisions); `catalog/samples/frappe-crm.md` | **Authority** |

## Limits

- No signal covers the registers, so their standing depends on the
  followability checks. Those checks ask where decisions are recorded only
  sometimes: mise's run asked who decides, so followability for its register
  is pending.
- Currency is unchecked. Nothing re-dates a future date in a register.
  awkward's wiki pointer carries no currency check, and curl's roadmap and
  release date went stale.
- Why nuqs never kept its log is unknown. A fresh reader found that nuqs
  records decisions elsewhere: a release-pipeline glossary, design posts in
  its docs, and deprecation notices on docs pages. The open-ended log may
  simply not have been needed, which fits this entry's advice.

## Cost

- A register costs a line per decision.
- Deadlines in code need a version the code can compare against, and one
  helper such as a macro or a named warning class.
- The written timing policy needs revisiting only when the release scheme
  changes. Django is changing its scheme now, and the policy and code changed
  together.

## Alternative form

**A proposal process, for large decisions in a group:** Django's enhancement
proposals, voted on by a steering council, cover the few changes too large for
a register. Choose it only when a group decides and a change is big enough to
need a written design before work starts.

Reviewed: 2026-12-09. Evidence checked against the cited samples.
