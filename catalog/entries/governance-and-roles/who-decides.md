# Who decides, and what happens if they cannot

Layer: governance and roles. Entry (reviewed).

## The gap it answers

No record says who makes the final call or how disagreements end. It says
what agents may do on their own and what happens when the decider is
unavailable. Among pilots run by one person directing agents, nuqs has no
governance record at all. mise has one, but it sits on a documentation page,
where a study first missed it.

## Fits when

- **Decision authority:** one person. This is the primary situation.
- **Contribution breadth:** any. It matters most when agents or outsiders
  contribute.
- **Something smaller is enough** when the project is private, short-lived,
  and nobody else depends on it.

## The practice

Write one short section, a single screen, that states four things:

1. **Who decides.** Name the person and the model plainly, as "one maintainer
   decides." Say why it works now and what would make you revisit it.
2. **How a decision is made.** Discuss in the open where possible. If there
   is no agreement, the decider (or whoever knows that area best) makes the
   call.
3. **What each role may do.** Define roles by what they can actually do:
   merge, release, or receive security reports. Include agents as a role.
   State what they may change alone and what needs the decider. Add one rule:
   nobody, person or agent, approves their own change.
4. **What happens if the decider is unavailable.** Name who holds access and
   who takes over, or how a successor would be chosen.

Add the rest only when a real question arrives. In the authority sample,
each section arrived with a question.

## Why it works

It describes the project as it actually runs, so a reader can check it
against reality. Stating the model's limit tells readers when to expect
change. Defining roles by capability (who can push, who receives reports)
keeps the record testable.

## Evidence

| Sample | Sample file | Step | What it shows | Mark | Standing |
| --- | --- | --- | --- | --- | --- |
| [curl `docs/GOVERNANCE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/GOVERNANCE.md) | `catalog/samples/curl-curl.md` | 1, 4 | A single-leader model stated with its own limit; a ladder of roles defined by capability; entry and exit for maintainers; a succession section added in 2026 | B (gold badge); O (governance, Q1) | **Authority** |
| [mise `SECURITY.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/SECURITY.md) | `catalog/samples/jdx-mise.md` | 4 | The one-person bus-factor risk and the succession route, written as a security risk | no mark; illustration | Illustration |
| [Django `organization.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/organization.txt) | `catalog/samples/django-django.md` | 3 | Every role in the same four parts (role, prerogatives, membership, removal); no self-merge without approval; a minimum of three per role | O (governance, Q1) | Illustration |
| [mise `docs/about.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/docs/about.md) | `catalog/samples/jdx-mise.md` | 1 | One decider (BDFL) plus a three-person advisory board with a stated scope: roadmap, graduation, and deprecation | O (governance, Q1) | **Authority** |
| nuqs | `catalog/samples/47ng-nuqs.md` | 1 | No governance record, though run by one person directing agents | pending for this layer | Gap |
| [awkward `CONTRIBUTING.md`](https://github.com/scikit-hep/awkward/blob/5420777f7c51da25ff84d74355064084d696f17b/CONTRIBUTING.md) | `catalog/samples/scikit-hep-awkward.md` | 3 | Small-group form in one file: three named reviewers (one review merges), two named release deployers, emergency direct commits limited to that team | O (governance) | Illustration |
| [libkrun `CODEOWNERS`](https://github.com/libkrun/libkrun/blob/715c1c9857576c7a1e2057abcaf4a782ba527f97/CODEOWNERS) | `catalog/samples/libkrun-libkrun.md` | 3 | Eight owners on every path; a reader named them as the deciding group | O (governance) | Illustration |
| roaring, zigbee-herdsman | `catalog/samples/roaringbitmap-roaring.md`, `catalog/samples/koenkk-zigbee-herdsman.md` | 1 | One person merges 97 and 87 of the last 100 pull requests, yet no file names them; readers could not say who decides | pending for this layer | Gap |
| [LFortran `GOVERNANCE.md`](https://github.com/lfortran/lfortran/blob/e9c8810bb1e6b38f829e333ca14200d86a37fbeb/GOVERNANCE.md) | `catalog/samples/lfortran-lfortran.md` | 1, 2 | Consensus on pull requests, the leader decides when it fails, two people decide money; the leader merges 98 of 100 pull requests, so the record matches practice | O (governance) | Illustration |
| [EVE `CONTRIBUTING.md`](https://github.com/lf-edge/eve/blob/92671766c4ad5ef16999c064044564e422ab71aa/CONTRIBUTING.md) and [`MAINTAINERS.md`](https://github.com/lf-edge/eve/blob/92671766c4ad5ef16999c064044564e422ab71aa/MAINTAINERS.md) | `catalog/samples/lf-edge-eve.md` | 1, 3 | A TSC, a maintainer list, and code owners that disagree with each other; the person merging 70 of 100 pull requests is not on the TSC that the guide says merges. The reader repeated the written rule | no mark; counter-example | Counter-example |
| [Haiku `release/index.rst`](https://github.com/haiku/haiku/blob/a479fc073a8db11f08df0ad5dbffe429f2e68092/docs/develop/release/index.rst) | `catalog/samples/haiku-haiku.md` | 2 | Consensus of a contributors group, with an elected release coordinator; the roster lives on Gerrit | O (governance) | Illustration |
| [FOSSBilling `GOVERNANCE.md`](https://github.com/FOSSBilling/FOSSBilling/blob/b4b6bdb2cabfcede3b177b8ddfb532e3892adcd2/GOVERNANCE.md) | `catalog/samples/fossbilling-fossbilling.md` | 1, 2 | A dated, versioned charter: a named five-person steering committee, lazy consensus, and formal proposals only as issues. One committee member merged all of the last 100 pull requests, which the charter allows but does not say | O (governance, as written) | Illustration, authority pending (merge caveat) |
| Mudlet | `catalog/samples/mudlet-mudlet.md` | 1 | Named leaders and a core team; one person merged 99 of the last 100 pull requests, and the files do not say so | pending for this layer | Counter-example |
| [andon `README.md`](https://github.com/mitaku/andon/blob/c1603c49fe166240c6e728e9f68ba11839f22ef3/README.md) and [`docs/design.md`](https://github.com/mitaku/andon/blob/c1603c49fe166240c6e728e9f68ba11839f22ef3/docs/design.md) | `catalog/samples/mitaku-andon.md` | 1, 3 | Solo owner keeps five non-delegable decision classes and scopes bounded delegation to autonomous agent roles | O (governance) | Illustration, authority pending |
| [Longhorn `GOVERNANCE.md`](https://github.com/longhorn/longhorn/blob/0321ced5c16eeace7babad218efaca7a98ef5d0d/GOVERNANCE.md) and [`MAINTAINERS`](https://github.com/longhorn/longhorn/blob/0321ced5c16eeace7babad218efaca7a98ef5d0d/MAINTAINERS) | `catalog/samples/longhorn-longhorn.md` | 1 | Multi-organization charter with vendor neutrality across 10 maintainers from 4 organizations; charter points to a missing `OWNERS.md`, and one SUSE maintainer merged 89 of the last 100 PRs | O (governance) | Illustration |
| [Copacetic `GOVERNANCE.md`](https://github.com/project-copacetic/copacetic/blob/40dc9b839e0c3fe057f4dd24ee78b0342d7bac7d/GOVERNANCE.md) and [`CONTRIBUTOR_LADDER.md`](https://github.com/project-copacetic/copacetic/blob/40dc9b839e0c3fe057f4dd24ee78b0342d7bac7d/CONTRIBUTOR_LADDER.md) | `catalog/samples/project-copacetic-copacetic.md` | 2 | Maintainer Council with lazy consensus, voting thresholds, and exit/demotion rules; 4 active mergers (53/33/9/5), though `CODEOWNERS` and `MAINTAINERS.md` drifted | O (governance) | Illustration |
| [Chaos Mesh `GOVERNANCE.md`](https://github.com/chaos-mesh/chaos-mesh/blob/394c75611132fdcf1c68a88bd35963d2dfe92b89/GOVERNANCE.md) and [`MAINTAINERS.md`](https://github.com/chaos-mesh/chaos-mesh/blob/394c75611132fdcf1c68a88bd35963d2dfe92b89/MAINTAINERS.md) | `catalog/samples/chaos-mesh-chaos-mesh.md` | 1 | 6-month inactivity rule and 2/3 supermajority on paper, yet 3 inactive maintainers remain listed and one maintainer merged 97 of the last 100 PRs | O (governance, as written) | Counter-example |

## Cost

One screen, edited rarely: curl's record had 22 commits in eight years. The
real cost is keeping the succession part true. Access holders change.

## Alternative form

**Role template, for three or more people:** Django's form, with each role
stated as role, prerogatives, membership, and removal, plus a minimum
headcount per role. Choose it when decisions are shared by a small group. It
is too heavy for one person.

## Limits and open questions

- Followability ran against all thirteen cited samples between 2026-11-23
  and 2026-11-26. nuqs, roaring, zigbee-herdsman, and Mudlet have sample files, but
  their governance marks have not been read from those samples yet, so the
  marks stay pending.
- Currency checks found stale records: curl's roadmap and lfortran's 2019
  plan misled readers. Haiku's roster lives on Gerrit and awkward's roadmap
  on the Wiki, so both stay unchecked.
- Neither one-person pilot (mise, nuqs) defines what agents may do on their
  own. The agent clause in step 3 is this catalog's proposal. andon shows
  bounded delegation to agent roles; no sample states the full clause.
- Batch 1 of Wave 2 (non-web libraries): two of seven samples name their
  deciders in a file. In two more, one person decides in practice and the
  files are silent. The cheapest fix is one line naming the maintainer, as
  retry-go and pygit2 do in `AGENTS.md`.
- Wave 2 batch 2: EVE shows several governance files drifting apart. A
  reader trusts whichever file it opens first. A single list of who decides,
  linked from the others, would avoid it.
- Wave 2 batch 3: in four of seven applications and documentation projects,
  one or two people merge nearly everything (FOSSBilling, Mudlet,
  smooth-app, foundry-book). Only FOSSBilling's charter would let a reader
  predict that. Batch 2's merge-record check is now worth making standard in
  every study.

Reviewed: 2026-12-09. Evidence checked against the cited samples.
