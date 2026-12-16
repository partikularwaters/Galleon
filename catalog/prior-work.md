# Prior work: what exists, what comes close, and the gap

Wave 0 record, 2026-11-23. It runs PLAN.md's three checks under the revised
premise recorded in `../PREMISE-AUDIT.md`. Under that premise the catalog curates
operating-model practice: how real projects explain their purpose, decisions,
ownership, contribution, release, security reporting, and continuation. Project
kind serves as the key for retrieving examples.

## How this was checked

- Web searches located candidates. Each claim below is marked by how it was
  verified:
  - **Fetched:** the page was read directly on 2026-11-23.
  - **API:** checked through the GitHub API or the source's own API, with the
    commit or date shown.
  - **Search only:** seen in search results and not verified. These are gaps,
    and nothing rests on them.
- Commits are the default-branch head reported by the GitHub API on 2026-11-23,
  shortened to 12 characters.
- Galleon was read at commit `1219002`, read only.

## Check 1: prior art

### Agent instruction files

**ossrules.md** ([https://ossrules.md](https://ossrules.md)). Fetched, plus API.

- This is the closest existing work.
- It is a reference library of agent instruction files (AGENTS.md, CLAUDE.md, and
  rule files) from 100 open-source projects. It also lists 1,214 agent skills.
  It is built and sponsored by Modem.
- Each project record pins the instruction file to a commit SHA and carries an
  evaluation date. For example, the record for `47ng/nuqs` pins `fb0835c7ba00`,
  evaluated 2026-09-15.
- Each record also carries an editorial summary, named techniques with a short
  body and a quoted excerpt, and a list of practices to borrow.
- Records are tagged with 14 patterns. Examples: verification by change type
  (60 projects), hard prohibitions (49), router files (34), and context
  budgeting (7).
- A public read-only JSON API and an `llms.txt` are aimed at agents.
- Limits:
  - It covers only the agent-instruction layer.
  - Its inclusion criteria are not stated; it describes its sources as popular
    projects.
  - It quotes source text, which this catalog's rules exclude.
  - It does not index by project kind beyond language.

**agents.md** ([https://agents.md](https://agents.md)). Fetched. Repository `agentsmd/agents.md` at
`d001185d792e` (API; `openai/agents.md` resolves to the same repository).

- It hosts the format specification, now stewarded by the Agentic AI Foundation
  under the Linux Foundation.
- It shows four example repositories without selection criteria.
- It claims use by "over 60k" projects through a GitHub code search. That figure
  was not verified.

**tairov/awesome-agents.md**. API: archived, last push 2025-10-23, at
`41a8cbca5443`. A link list with no evaluation.

**Research on agent instruction files.** Fetched (abstracts only).

- *Agent READMEs* (arXiv 2511.12884, v2 2026-08-09):
  - Studied 2,303 context files from 1,925 repositories.
  - The files grow through frequent small additions and read like configuration.
  - Functional content dominates: test procedures (75.9%), implementation
    details (70.8%), and architecture (68.1%).
  - Security and performance appear in fewer than 15% of files.
- *Evaluating AGENTS.md* (Gloaguen, Mündler, Mueller, Raychev, and Vechev; ICLR
  2026 workshop poster):
  - Context files tended to reduce task success compared with no repository
    context, and they raised inference cost by over 20%.
  - The authors recommend that human-written files state only minimal
    requirements.
  - This is the only outcome-based evidence found in Wave 0. It bears directly
    on how catalog content should reach the model; see "Implications" below.

### Governance documents

**FOSS Governance Collection** ([https://fossgovernance.org](https://fossgovernance.org)). Fetched.

- An indexed collection of governance documents from FOSS projects. The
  documents are stored in a public Zotero group and browsed by search and tags.
- It collects and catalogs; it does not evaluate or annotate.
- It is licensed CC BY 4.0. The latest release post is dated 2023-Q1.
- The document count is not shown on the pages read. Search results reported
  164 documents at launch in 2020; that figure was not verified.

**opengovernance.dev**. Fetched, plus API: `opengovernance/opengovernance.dev`
at `a7aa94402c28`, last push 2019-07-24.

- A governance question checklist, plus 14 links: seven project governance
  documents and seven foundation documents.
- There is no explanation of why each example is good.

**Minimum Viable Governance**, `github/MVG`. API: at `46e84d4f4919`, last push
2024-06-06. A governance template set from GitHub, labeled beta in search
results. Its content was not fetched.

**CNCF governance templates** (contribute.cncf.io). Search only. Three
governance patterns to copy and adapt are reported; not verified.

**CORSA oss-documents**. Search only. Governance and contribution examples
were reported; not verified.

### Decision records

**joelparkerhenderson/architecture-decision-record**. API: at
`2f3d996c96d8`, last push 2026-11-21, about 17,500 stars. Search results
describe templates and example records. Its content was not fetched, so whether
its examples are real project records or illustrations is unknown.

### Guides and checklists

**Open Source Guides**, `github/opensource.guide`. API: at `e7ac98e94600`,
last push 2026-11-16. Advice prose from GitHub and community reviewers.
Whether it points to pinned real examples was not checked.

**Checks for whether documents exist** (they score files without explaining
them):

- **GitHub community profile.** Fetched. It checks that files such as README,
  CODE_OF_CONDUCT, LICENSE, and CONTRIBUTING exist in supported locations, and
  it validates issue templates.
- **OpenSSF Scorecard**, `ossf/scorecard`. API: at `b62c617675f5`, active. Its
  checks were not fetched.
- **TODO Group repolinter**, `todogroup/repolinter`. API: archived, last push
  2026-02-06.

**Scientific Python Development Guide** and `sp-repo-review`. Search only.
Repository `scientific-python/cookie` at `159a987b5839`, via the API.

- A guide written for one project kind, scientific Python packages. Each check
  links to the guide section that explains it.
- This is the nearest found example of guidance chosen by project kind. Its
  content is mostly tooling and packaging configuration, not operating-model
  practice.

### Codebase categorization (the original premise)

- **Borges et al. (2016)**, as restated in Zanartu et al., arXiv 2208.00269.
  Fetched. Six application domains: Application Software, System Software, Web
  Libraries and Frameworks, Non-Web Libraries and Frameworks, Software Tools,
  and Documentation. This is the most reused domain scheme found.
- **Systematic mapping of repository classification** (Balla et al., 43 primary
  sources). Search only. It reportedly finds no standard datasets, tasks, or
  metrics.
- **GitHub topics.** Search only. A 2026 preprint (ATLAS) reports that topics
  are flat and cover about two thirds of repositories; not verified.
- **opensourcealternative.to.** Fetched.
  - 501 alternatives across 63 categories. The largest are Developer Tools
    (49), Communication (36), and Database (28).
  - It has no library category, and end-user, business, and self-hosted
    applications dominate.
  - It classifies products by what they replace. That gives no signal about
    how a project runs itself.

### Close, and the gap

No source found combines the four properties the revised premise needs:

1. **Breadth across the operating model.** This means governance, decisions,
   contribution, release, security reporting, onboarding, agent instructions,
   and continuation.
2. **Selection by stated quality criteria**, with the signal recorded.
3. **Distilled notes** on what the practice does, why it works, at what scale,
   and at what cost, in the curator's own words.
4. **Retrieval by project kind and contract need.**

How the closest sources compare:

| Source | Has | Lacks |
| --- | --- | --- |
| ossrules.md | Pinning, distilled techniques, a pattern taxonomy, and an agent-facing API | Breadth beyond agent files, stated criteria, and retrieval by kind |
| FOSS Governance Collection | Breadth within governance, and real documents | Evaluation, notes, and recent maintenance |
| Existence checks (community profile, Scorecard, repolinter) | Coverage and automation | Any explanation of why a practice works |
| Scientific Python guide | Guidance chosen by project kind | Operating-model content, and kinds beyond one |

The gap is a catalog that connects these. It would select operating-model
practice by recorded quality signals, describe each practice in distilled
notes, and let a guide retrieve it by project kind and need. Several existing
sources could feed it instead of being rebuilt: ossrules.md for the agent
layer, the FOSS Governance Collection as a candidate pool, and foundation
lists as candidate pools.

## Check 2: authority

PLAN.md's authority check names known products and opensourcealternative.to.
Under decision 4 of the premise audit, authority keeps both fame and craft
signals, with each claim marked by its signal. What each signal measures, as
fetched:

| Signal | Source and version | What it measures |
| --- | --- | --- |
| CNCF graduation | `cncf/toc` application template v1.6, at `1b7fcf58d180` | Required items: discoverable, current governance; documented decision making; a maintainer lifecycle including offboarding and emeritus; contributing docs and a contributor ladder; a release document; a code of conduct; a security reporting process and self-assessment; the OpenSSF passing badge; and at least three independent adopters. It mixes presence with currency ("kept current with real activity"). |
| Apache maturity model | community.apache.org, v1.4, December 2024 | A self-assessment guide, explicitly "not a requirements document". Its relevant items cover decisions documented on the main channel (CS20, CS50), how contributors earn rights (CO50), a public list of decision makers (CS10), private security reporting (QU30), and a documented release process (RE50). |
| OpenSSF Best Practices, passing | bestpractices.dev criteria (no version shown); repository at `32447ea1c63d` | Presence of the contribution process, contribution requirements, a bug reporting process, vulnerability reporting, a test process, and human-readable release notes. One outcome item: response to vulnerability reports within 14 days. No governance or roles criterion appeared at the passing level; silver and gold were not checked. |
| CHAOSS metrics | chaoss.community (98 metrics and 19 metrics models shown) | Definitions such as Documentation Discoverability, Documentation Usability, and Documentation Accessibility, plus a governance metrics model. These define what to measure; they are not ratings of projects. |
| GitHub community profile | docs.github.com (no date shown) | File presence only. |
| Product fame: opensourcealternative.to and well-known products | Fetched as above | Adoption of end-user and business products. It tells nothing about operating-model quality and skews away from libraries and tools. |

Findings:

1. **Graduation is the strongest composite signal found.** CNCF graduation
   requires many operating-model documents and adds a currency test. Apache
   graduation uses a maturity model that is a guide, not a requirement.
2. **Most signals measure presence.** A project can pass them with documents
   that a newcomer or an agent cannot follow.
3. **No signal found measures followability.** That is whether a fresh
   reader, human or agent, can find the rules, current state, and next action
   from the records. It is the property Galleon cares about most.
4. **Fame stays useful for the retrieval key.** opensourcealternative.to
   offers diverse end-user product kinds. That supports PLAN.md's note on
   end-user diversity, as a source of project kinds rather than of authority.

## Check 3: the local skills library (ASE)

Assumption: the ASE catalog is the installed skills library on this machine.
It holds about 70 skills, counted by directory. Where curated human work
reaches the model, it does so through five delivery patterns:

| Pattern | Examples | Evidence |
| --- | --- | --- |
| Distilled named authority | emil-design-eng, apple-design | A single file each. emil-design-eng names one practitioner's philosophy and has no outbound links. apple-design names its source talks (WWDC 2018 *Designing Fluid Interfaces*) and translates them to the web. |
| Curated library with specimens and live capture | huashu-design, snowe-ui-skill | huashu-design: 389 files, 86 named styles, each tied to a named real reference, plus rendered specimen images and a script that captures live references for the model to view. snowe-ui-skill: 25 reference files and 12 scripts, including observation and visual review. |
| Maintained retrieval | modern-web-guidance | 210 guide files, retrieved through a versioned command, on the stated ground that training weights hold obsolete patterns. |
| Bundled reference guides | chrome-extensions, copywriting, visualize | Topic references read on demand, such as copywriting's list of AI tells. |
| Method only | Galleon's skills, many single-file skills | Procedure without exemplars. Galleon's charter examples are labeled synthetic. |

Further precedents:

- **Project kind selects a procedure.** code-summary chooses one of four
  repository archetypes (software codebase, knowledge dossier, long-form text,
  and specification), and the archetype decides how the study is sliced. That
  is a local precedent for "kind is the retrieval key, and it branches a real
  decision".
- **Upstream pinning.** icm-architect records its upstream repository and
  commit in an `UPSTREAM.md`, the same pinning discipline this catalog uses.
- **Recorded human judgment.** huashu-design keeps the user's stated
  preferences and a ledger of past deliveries. snowe-ui-skill keeps correction
  memory. In both, the human's own recorded judgment is a second source of
  curation alongside outside exemplars. A project's accepted decisions play the
  same role for Galleon.

No skill in the library catalogs project kinds or operating-model exemplars.

## Implications for Wave 1

These are proposals; Madrid decides them in the Wave 0 report.

1. **Pull on a gap, in small pieces.** The *Evaluating AGENTS.md* result
   suggests that putting more context in front of an agent can lower success.
   Catalog entries should be read one at a time when a named gap calls for
   them. That matches Galleon's existing rule in `docs/resources.md`.
2. **Reuse ossrules.md for the agent layer.** Link to its pinned analyses, and
   spend curation effort on the layers nothing covers.
3. **Add a followability mark.** The catalog could record its own observed
   check, a fresh reader finding the rules and next action, as a third signal
   next to fame and graduation.
4. **Seed the retrieval key from Borges et al.** Use its six domains, extended
   only where samples show a different operating model, for example research
   and data projects. Wave 1 tests whether each kind branches a decision.

## Gaps carried forward

- Search only, not verified: CNCF governance templates, CORSA oss-documents,
  the Balla et al. mapping study, the ATLAS topic coverage figure, the FOSS
  Governance Collection document count, and the Scientific Python guide's
  content.
- Not fetched: the content of the decision-record repository, Open Source
  Guides, and OpenSSF Scorecard checks, and OpenSSF silver and gold criteria.
- The agents.md "60k" usage figure was not verified.
- The ASE location is an assumption.
