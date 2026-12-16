# Taxonomy

Status: in use. Drafted 2026-11-23, then applied to studied samples.
Applied means each studied sample was classified by layer, dimension,
and kind in its sample record, and the eight entries state the dimension
values they fit. It does not mean the pilot tests at the end of this file
ran; those tests remain open, so no dimension, kind, or layer split is
validated yet. The catalog holds 57 samples read at pinned commits,
and the eight entries
under `entries/` retrieve practice through the layers, dimensions, and kinds
below. The collaboration split into contribution breadth and decision
authority was adopted 2026-11-27. Open tests are named at the end of this
file; everything above that section is the working taxonomy, not a proposal.

## How the taxonomy works

The taxonomy has three parts, each with one job:

| Part | Job | Branches |
| --- | --- | --- |
| Layers | Name the kind of practice an entry teaches | Which entry answers a named gap |
| Contract-need dimensions | Describe the project's situation | Which layers matter, and which form of a practice fits |
| Project kinds | Describe what the project is | Which exemplars to show |

A guide uses them in this order. First it names the gap, for example "no record
of how decisions get made", which selects a layer. Then it reads the project's
dimensions to choose the right form, such as a decision log for a solo project
or a proposal process for a multi-organization one. Then it uses kind and scale
to pick exemplars that resemble the project.

A part that does not branch one of these choices does not belong here. That
follows the catalog rule that "a classification no decision branches on is dead
weight".

## Layers

These are the eight layers the entries use. Each one
names a gap Galleon's skills already handle, or one the cited authorities
require.

| Layer | Definition | Distinguishing trait in a repository | Basis |
| --- | --- | --- | --- |
| Governance and roles | Who holds which responsibility, and how roles change | A record naming roles and how people enter, leave, or step back from them | CNCF graduation template (maintainer lifecycle); Apache CS10 and CO50 |
| Decisions | How consequential choices get proposed, made, and recorded | Dated decision records, or a proposal process with outcomes | Apache CS20 and CS50; Galleon Charter's decision step |
| Contribution | How someone other than the owner gets a change accepted | A contribution guide naming the process and acceptance requirements | OpenSSF `contribution` and `contribution_requirements`; CNCF contributing docs |
| Release and change | How changes reach users and how breaking changes are signalled | A release procedure, versioning policy, or human-written release notes | OpenSSF `release_notes` and `version_unique`; Apache RE50 and QU40 |
| Security reporting | How a vulnerability gets reported and handled | A security policy with a private reporting route | OpenSSF `vulnerability_report_*`; CNCF security items |
| Orientation | How a newcomer finds purpose, structure, and the right record | A routing entry file, an architecture overview, or an onboarding guide | Galleon's root router and CONTEXT.md contracts; CHAOSS Documentation Discoverability |
| Continuation | How current state and the next action survive between sessions | A status, roadmap, or handoff record that tracks real activity | Galleon's memory guide; CNCF "kept current with real activity" |
| Agent instructions | What a coding agent must know and must not do | An AGENTS.md, CLAUDE.md, or rule file | ossrules.md patterns; *Agent READMEs* study |

Per Wave 0 decision 1, entries in the agent-instructions layer link to
ossrules.md analyses and add only what ossrules.md lacks: kind, scale, and
dimension fit.

Expected tension for the pilots: orientation and continuation may turn out to
be one layer in small projects. In that case the pilots should show a single
record doing both jobs.

## Contract-need dimensions

Six dimensions: contribution breadth, decision authority, release surface,
exposure, agent role, and work shape. Collaboration split into the first
two, adopted 2026-11-27 from Calibration. Project kind, below, is a
separate retrieval key, not a seventh dimension. Each dimension names the
decision it branches. A dimension whose values never change which layer or
which form of practice a guide offers gets cut.

### 1a. Contribution breadth

Who works on the project.

| Value | Definition | Observable trait |
| --- | --- | --- |
| One | One person does most or all of the work | One dominant committer; no outside merged changes, or almost none |
| A few | A handful of known people share the work | A few regular committers; occasional outside fixes |
| Many | Outside contributors arrive and leave over time | Regular merged changes from people outside the core |

### 1b. Decision authority

Who decides and merges.

| Value | Definition | Observable trait |
| --- | --- | --- |
| One person | One maintainer holds merge and design authority | One person merges almost everything, even if many contribute |
| A small group | A few maintainers share authority | Multiple regular mergers, lazy consensus, or a small council |
| Several organizations | Several organizations share control | Maintainers from more than one organization; formal voting or a steering body |

Branches:
- Whether the governance, contribution, and decisions layers apply at all.
- How heavy each form should be.
- The scale of exemplars to show.

A project with one decider needs a named maintainer or decision log, not a steering committee; a project with many contributors and one decider still needs clear contribution intake.

Basis: the CNCF graduation template's organization-balance and
maintainer-lifecycle items; Galleon's "smallest arrangement that works";
Calibration (2026-11-23).

### 2. Release surface

What leaves the repository and who depends on it.

| Value | Definition | Observable trait |
| --- | --- | --- |
| None | Nothing is released; the code serves its owner | No tags, packages, or deployment configuration |
| Deployed | The project runs as a service or app that others use | Deployment configuration or a hosted product, without a published API contract |
| Published | Others build on released artifacts or a public interface | Package registry releases, version tags, an interface reference |

Branches:
- Whether the release-and-change layer applies.
- Whether a versioning and compatibility policy is needed. It is needed when the
  value is published.

Basis: OpenSSF `version_unique`, `release_notes`, and `documentation_interface`;
Apache QU40.

### 3. Exposure

Whether a flaw can harm people other than the owner.

| Value | Definition | Observable trait |
| --- | --- | --- |
| Low | No untrusted input, no other users' data | Personal tooling, offline analysis |
| Exposed | Handles untrusted input, other people's data, or runs with privilege | Network services, parsers of outside data, authentication, installers |

Branches whether the security-reporting layer applies, and how prominent the
reporting route must be.

Basis: OpenSSF vulnerability criteria; CNCF security items. The *Agent READMEs*
study found security in fewer than 15% of agent files, so this layer is a known
gap in current practice.

### 4. Agent role

How much work coding agents do in the project.

| Value | Definition | Observable trait |
| --- | --- | --- |
| None | No agent involvement is planned | No agent instruction files |
| Bounded | Agents do named tasks under close review | Instruction files with narrow scope, or none yet |
| Routine | Agents do ordinary work from the project's records | Instruction files, routing records, and agent-authored commits |

Branches:
- Whether the agent-instructions layer applies.
- How explicit orientation and continuation records must be. With routine agent
  work, a fresh session must find rules, state, and next action unaided.

Basis: Galleon's three phases (discovery, self-explanation, and durability).
The *Evaluating AGENTS.md* result also argues for minimal instruction content.

### 5. Work shape

How the project's work moves. The value set below is this taxonomy's own
working set. No current skill guide defines these values, so a value is a
classification claim to check against the project, not a shape a skill has
already approved.

| Value | Definition | Observable trait |
| --- | --- | --- |
| Single job | One bounded task, with little need to continue it | Short history; one purpose |
| Continuing line | One line of work across many sessions | Long history; one main workstream |
| Several workflows | Distinct recurring procedures share references | Separate procedures or folders for different recurring jobs |
| Ordered pipeline | Recurring stages with useful intermediate outputs | Stage folders or documented stage order |
| Accumulating records | Similar instances pile up and need retrieval | Collections of like records with an index, such as decision logs, proposals, or case files |

Branches:
- The continuation layer and its form (compact, linked, or separated memory).
- Which Galleon structure example to pair with an exemplar.

Basis: the sample records classified under these values. The earlier
charter guide that first named project shapes is retired in this edition;
`skills/galleon-structure/guide.md` chooses structure from the work and does not
define this value set.

## Project kinds (retrieval key)

These are the six application domains from Borges et al. (2016), as restated in
Zanartu et al. (arXiv 2208.00269). The definitions follow that paper; the
distinguishing traits are the catalog's working tests.

| Kind | Definition | Distinguishing trait |
| --- | --- | --- |
| Application Software | Systems that end users use directly | A user-facing interface, and docs addressed to users |
| System Software | Services and infrastructure that other systems run on | Runs as a daemon, platform, or runtime, and is configured by operators |
| Web Libraries and Frameworks | Code that web applications build on | A published package with a web-facing interface |
| Non-Web Libraries and Frameworks | Code that other non-web software builds on | A published package used outside web contexts |
| Software Tools | Support for development work, such as compilers and IDEs | Invoked by developers in their own workflow |
| Documentation | Repositories whose main product is text | Content files dominate, and the build produces a site or book |

Kind branches no guidance by itself. Its job is to pick exemplars that resemble
the project. This follows the same-medium rule in huashu-design. Its test in
the pilots: does an exemplar of the same kind transfer better than one of a
different kind at the same scale? If the pilots show no difference, kind should
shrink to an optional filter.

**Candidate seventh kind: Research and Data.** Projects whose main product is
an analysis, model, or dataset. Add it only if pilots show an operating model
the six kinds do not cover, for example reproducibility and data-provenance
records.

## Left out on purpose

- **Language, framework, and stack.** These are recorded as metadata on samples
  for search. They branch no Galleon decision, so they are not dimensions.
- **Popularity.** It is recorded as an authority signal (fame), not as a
  category.
- **Product category** in the sense of opensourcealternative.to. It describes
  what a product replaces, and Wave 0 found it says nothing about how a project
  runs itself.

## Primary situation

Decided by Madrid on 2026-11-23: the main situation the catalog serves is
**one person directing several AI agents**. In the dimensions above, that is a
single decision-maker with broad contribution, where the agents count as
contributors. Sample selection favors projects whose records serve that
situation.

## Changes from the curl pilot

The collaboration split below was adopted 2026-11-27. The other two changes
are working practice in sample records; neither has been separately ratified,
so treat both as observed conventions, not settled rules.

1. **Split collaboration in two.**
   - **Contribution breadth:** how many people, or agents, make changes.
     Values: one, a few, many.
   - **Decision authority:** who makes the final call. Values: one person, a
     small group, several organizations.

   curl has many contributors and one decision-maker, and its records follow
   that split: a long contribution guide and a short governance document. The
   primary situation above is the same shape.
2. **Work shape takes several values.** curl is a continuing line and also
   keeps accumulating registers.
3. **A sample may have more than one kind.** curl is both a command-line tool
   and a library.

## What the pilots must test

1. Does each dimension change which layer or which form a guide would offer, in
   at least one real case? Cut any that does not.
2. Do any two dimensions always move together? Agent role and work shape are
   the likeliest pair. Merge them if so.
3. Does kind predict anything the dimensions do not?
4. Do orientation and continuation separate in practice, or do they merge in
   small projects?
5. Can each observable trait actually be read from a repository at a commit,
   without asking the maintainers?
