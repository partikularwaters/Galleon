# A written policy for AI-assisted contributions

Layer: contribution (with a pointer from agent instructions). Entry (reviewed).

## The gap it answers

People and agents send AI-assisted issues, reports, and pull requests, and the
project has said nothing about them. Maintainers argue each case, review text
nobody understood, or close work with no rule to point to. An agent guide does
not fill this gap. It tells an agent how to work in the code. It says nothing
about what the project accepts from people who use AI.

## Fits when

- **Contribution breadth:** a few or many. Outsiders send work.
- **Agent role:** any value except none. "Restricted by policy" is this
  entry's own output.
- **Something smaller is enough** when only the owner and their own agents
  commit. An attribution line in the agent guide does the job.

## The practice

A short section in the contribution guide, or a file of its own, settles four
things.

1. **Who is responsible.** The human who submits stays the author and can
   explain and defend the change. Only a person signs off.
2. **What must be disclosed, and how.** Most samples ask for one fixed trailer
   with the tool and the model. It goes in the commit or the pull request
   description. The policy also says what to write when the model is unknown.
   A minority choose the opposite on purpose and ban AI lines. History then
   names only the human who answers for the change. Pick one and say which.
3. **What is not accepted.** Name the limits. Refuse autonomous agents that
   open pull requests, generated issue text, tracker crawling, mass
   submissions, AI work on newcomer issues, or any AI-assisted material. Pick
   the ones that match the project's load.
4. **How it is enforced.** State what happens to work that breaks the rule.
   Where it pays, add a check that reminds or blocks.

Keep the agent guide's rule identical to the policy's, or link one from the
other. Where the policy bans AI work, put the ban in the agent guide too. That
is the file an agent reads.

## Why it works

- A named responsibility rule moves the cost of checking generated work back to
  the person who chose to use it.
- A fixed trailer makes AI involvement searchable in history. libkrun has 383
  such commits, and a check can parse them.
- Named limits let maintainers close work by citing a line, as curl and roaring
  do for generated reports.

## Evidence

Every practice step has a row below. Marks come from each sample's Audit,
Standing, or Followability section, with the sample path recorded. Rows tagged
"link" support the linking paragraph; the row tagged "gap" supports the gap.

| Step | Sample | What it shows | Mark | Standing | Sample path |
| --- | --- | --- | --- | --- | --- |
| 1 | [curl `CONTRIBUTE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/CONTRIBUTE.md) | AI-found issues must be verified by a person; AI-assisted code meets every normal rule; `Assisted-by:` is in the trailer vocabulary; the pull request template opens with the rule | O (contribution) | authority | `catalog/samples/curl-curl.md` |
| 1 | [libkrun `CONTRIBUTING.md`](https://github.com/libkrun/libkrun/blob/715c1c9857576c7a1e2057abcaf4a782ba527f97/CONTRIBUTING.md) and [`check-ai-trailers.py`](https://github.com/libkrun/libkrun/blob/715c1c9857576c7a1e2057abcaf4a782ba527f97/.github/scripts/check-ai-trailers.py) | Human-only sign-off; `Assisted-by` or `Generated-by` with harness and model; CI rejects AI `Co-authored-by` and malformed trailers | O (all five questions) | Illustration, authority pending (attribution half) | `catalog/samples/libkrun-libkrun.md` |
| 1 | [awkward `CONTRIBUTING.md`](https://github.com/scikit-hep/awkward/blob/5420777f7c51da25ff84d74355064084d696f17b/CONTRIBUTING.md) | The light form: stay the author, no end-to-end automated submissions, disclose significant help | O (contribution, agent instructions) | illustration | `catalog/samples/scikit-hep-awkward.md` |
| 1 | [SCons `CONTRIBUTING.rst`](https://github.com/SCons/scons/blob/3c2504e00927cc31d5dcafe98103a6c688a4197a/CONTRIBUTING.rst) | AI help allowed; the human takes responsibility; significant use disclosed with `Assisted-by:` | O (contribution, agent instructions) | illustration | `catalog/samples/scons-scons.md` |
| 2 | [QuantEcon.py `AGENTS.md`](https://github.com/QuantEcon/QuantEcon.py/blob/be331ddc96894854565cf657a70c959a5e75a8c2/AGENTS.md) and [`disclosure-ask.yml`](https://github.com/QuantEcon/QuantEcon.py/blob/be331ddc96894854565cf657a70c959a5e75a8c2/.github/workflows/disclosure-ask.yml) | Six rules from an organization-wide code applied per repository; `Assisted-by: <tool> (<model>)` or `none`; no AI on newcomer issues; a non-blocking bot asks once for disclosure | pending | pending | `catalog/samples/quantecon-quantecon-py.md` |
| 2 | [Mudlet `docs/CONTRIBUTING.md`](https://github.com/Mudlet/Mudlet/blob/2837eb8c581940c68c41028bbf811c057f814d4b/docs/CONTRIBUTING.md) | `Assisted-by: AGENT_NAME:MODEL_VERSION`; agents never add `Signed-off-by`. No commit carried the trailer before the rule; 1,921 of 2,431 since do | O (contribution, agent instructions) | illustration | `catalog/samples/mudlet-mudlet.md` |
| 2 | [WooCommerce iOS `AGENTS.md`](https://github.com/woocommerce/woocommerce-ios/blob/1a0b1e5d3b0d4dc41531e8b30dc8375eca1f5d6e/AGENTS.md) | The no-attribution form at a company: no AI co-author lines or mentions. 995 such lines in the six months before the rule; 14 in the 1,906 commits since | O (contribution, agent instructions) | illustration | `catalog/samples/woocommerce-woocommerce-ios.md` |
| 2 | [LFortran `AGENTS.md`](https://github.com/lfortran/lfortran/blob/e9c8810bb1e6b38f829e333ca14200d86a37fbeb/AGENTS.md) and [`check_ai_commit_authorship.py`](https://github.com/lfortran/lfortran/blob/e9c8810bb1e6b38f829e333ca14200d86a37fbeb/check_ai_commit_authorship.py) | The "no attribution" form: agents do the work, but commits carry no AI trailers or identities; CI checks it | O (contribution, agent instructions) | not stated | `catalog/samples/lfortran-lfortran.md` |
| 2 | [pygit2 `AGENTS.md`](https://github.com/libgit2/pygit2/blob/1c788f345ef4e525d6a6a1a7d0d4da7dbbe8ec6f/AGENTS.md) | Agent commits need `Assisted-by:`; no commits unless the user asks | O (contribution, agent instructions) | illustration | `catalog/samples/libgit2-pygit2.md` |
| 2 | [Longhorn `SECURITY.md`](https://github.com/longhorn/longhorn/blob/0321ced5c16eeace7babad218efaca7a98ef5d0d/SECURITY.md) | No `AGENTS.md`, but `SECURITY.md` requires disclosing AI tools/models and a working PoC; `copilot-swe-agent[bot]` has 11 co-authored commits | O (contribution, security) | illustration | `catalog/samples/longhorn-longhorn.md` |
| 2 | [dateutil `AGENTS.md`](https://github.com/dateutil/dateutil/blob/261e2913961865300032cf30df1d59f4f0ff6f1a/AGENTS.md) | `Assisted-by:` allowed, AI `Co-authored-by` not | pending | pending | none; no sample file |
| 3 | [zigbee-herdsman `AI_POLICY.md`](https://github.com/Koenkk/zigbee-herdsman/blob/892a1dd1976bf0a81111986b82208da5cd7af1e3/AI_POLICY.md) | The strict form: no autonomous agents, permission on the issue before AI-assisted code, human-written comments, disclosure | O (contribution, agent instructions) | Illustration, authority pending | `catalog/samples/koenkk-zigbee-herdsman.md` |
| 3 | [Haiku `AGENTS.md`](https://github.com/haiku/haiku/blob/a479fc073a8db11f08df0ad5dbffe429f2e68092/AGENTS.md) | A one-line ban on all AI-generated or AI-modified material | O (contribution, agent instructions) | illustration | `catalog/samples/haiku-haiku.md` |
| 3 | [rpm `AGENTS.md`](https://github.com/rpm-software-management/rpm/blob/4c609d887e076bf6b34d0a361e9996a7ee1c5f64/AGENTS.md) | The ban form: agents must decline to write code or contribution text; the file is symlinked for each agent tool; a canary word marks text written in breach | O (contribution, agent instructions) | illustration | `catalog/samples/rpm-software-management-rpm.md` |
| 3 | [roaring `AGENTS.md`](https://github.com/RoaringBitmap/roaring/blob/340bdf64f4bf3d3367950d9ae37b15cb5003b269/AGENTS.md) | A rule for *reports*: generated deserialization bug claims are closed against the documented contract | O (contribution, agent instructions) | illustration | `catalog/samples/roaringbitmap-roaring.md` |
| 3 | [FOSSBilling `CONTRIBUTING.md`](https://github.com/FOSSBilling/FOSSBilling/blob/b4b6bdb2cabfcede3b177b8ddfb532e3892adcd2/CONTRIBUTING.md) | AI help held to the same standard, fully AI-written security reports rejected, no disclosure rule; 850 tool-added co-author lines | O (contribution, agent instructions) | illustration | `catalog/samples/fossbilling-fossbilling.md` |
| 3 | [training-material `AI-policy.md`](https://github.com/galaxyproject/training-material/blob/2372a1c2ac0595c08365fab5fd9c08f932fde0a1/AI-policy.md) | A split by kind of work: no AI in teaching prose or pull request text, agents allowed on framework code with a trailer. No commit carries the trailer | O (contribution, agent instructions) | illustration | `catalog/samples/galaxyproject-training-material.md` |
| 3 | [nextcloud-docs `AGENTS.md`](https://github.com/nextcloud/documentation/blob/d19843ba58c6eec1acc7135986ccaec204bf8a3f/AGENTS.md) | Points to an organization-wide AI policy; trailer required; no autonomous issues, pull requests, or reports | O (contribution, agent instructions) | illustration | `catalog/samples/nextcloud-documentation.md` |
| 4 | [frappe/frappe `.github/VOUCHED.td`](https://github.com/frappe/frappe/blob/7240878b4dde39413601bf966bbc644b3873d822/.github/VOUCHED.td) and [`frappe-pr-bot.md`](https://github.com/frappe/frappe/blob/7240878b4dde39413601bf966bbc644b3873d822/.github/frappe-pr-bot.md) | Vouched contributor allowlist auto-closes unvouched PRs (including bots); live-bench review bot reproduces PRs without merge power | O (contribution, agent instructions) | Illustration, authority pending | `catalog/samples/frappe-frappe.md` |
| 4 | [andon `AGENTS.md`](https://github.com/mitaku/andon/blob/c1603c49fe166240c6e728e9f68ba11839f22ef3/AGENTS.md) and [`REVIEW.md`](https://github.com/mitaku/andon/blob/c1603c49fe166240c6e728e9f68ba11839f22ef3/REVIEW.md) | Solo software factory requiring two-brand independent model reviews and `Verify-features:` commit tags | O (contribution, agent instructions) | Illustration, authority pending | `catalog/samples/mitaku-andon.md` |
| link | [Chaos Mesh `CLAUDE.md`](https://github.com/chaos-mesh/chaos-mesh/blob/394c75611132fdcf1c68a88bd35963d2dfe92b89/CLAUDE.md) and [`claude.yml`](https://github.com/chaos-mesh/chaos-mesh/blob/394c75611132fdcf1c68a88bd35963d2dfe92b89/.github/workflows/claude.yml) | Symlinked `AGENTS.md` and `CLAUDE.md` paired with an automated `@claude` GitHub Action on issues and pull requests | O (contribution, agent instructions) | illustration | `catalog/samples/chaos-mesh-chaos-mesh.md` |
| gap | ArcadeDB, azure-dev | Heavy agent use (158 tool-added `Co-Authored-By` lines for one model in ArcadeDB; Copilot on 875 azure-dev commits) with no written AI contribution policy | pending | pending | `catalog/samples/arcadedata-arcadedb.md`, `catalog/samples/azure-azure-dev.md` |

Kinds: software tools (curl, SCons, LFortran, rpm), system software (Haiku),
non-web libraries, applications (Mudlet, WooCommerce iOS, FOSSBilling), and
documentation (training-material, nextcloud-docs).

## Limits

Followability is pending for four cited rows. QuantEcon.py, ArcadeDB,
and azure-dev now have files in `catalog/samples/`, but their contribution
marks have not been read from those samples yet. dateutil still has no
sample file, so no mark can be checked for dateutil. Currency is unchecked past each pinned commit, so counts and
rules can drift. Samples disagree on trailer format and on tool-added
`Co-authored-by:` lines, so the policy names one format and one rule. Counts
show use; full compliance stays unmeasured. Mudlet and WooCommerce iOS changed
their histories after their rules. training-material's trailer rule has no
commits behind it. roaring's guide drifted, and its stale file names reached
the reader.

## Cost

An hour to write. The trailer check costs a script and its tests. The
disclosure bot needs care because it runs with repository secrets.

## Alternative form

**A standalone `AI_POLICY.md`** with sections for personal use, communication,
and code, as zigbee-herdsman does. Choose it when maintainers face AI-written
comments and issues as well as code.

Reviewed: 2026-12-09. Evidence checked against the cited samples.
