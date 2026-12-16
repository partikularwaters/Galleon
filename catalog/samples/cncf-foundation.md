# cncf/foundation

Batch 1 sample (candidate 12), drafted by DeepSeek (chat, web search
on) in one pass on 2026-12-07, in a manually driven run, and
gated by Muse (Muse Spark 1.3). Gate note on file.

- Commit: 88c278c16176050f03905403b2b9ca1e322f57e3, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/
- Kind: Documentation; the repository holds Markdown policies, CSV maintainer rosters, PDF legal records, and no application source tree
- Metadata: Rich Text Format (GitHub's own language classification); no framework observed; repository created 2016-08-17; 702 stars as of 2026-12-07 (gate-verified exact)
- Dimensions:
  - Contribution breadth: many; evidence: the contributors API page 5 (30 per page) is full of distinct named contributors, so well over 120 contributor records (gate-verified)
  - Decision authority: several organizations; evidence: charter.md section 4 (Membership) and section 5 (Governing Board), with member representatives and technical community representatives on the Governing Board
  - Release surface: none; evidence: root tree holds documentation, CSV, PDF, JSON/SPDX, and a Netlify configuration for the license exceptions site, with no package manifest or software release artifact
  - Exposure: low; evidence: the repository ships documentation and data, with a static license exceptions site, and no runtime service handling user data was observed
  - Agent role: none; evidence: skills/ contains only README.md, no agent instruction file appears in .github, and a filename search for AGENTS.md returns no hits (gate-verified)
  - Work shape: accumulating records; evidence: license-exceptions/CNCF-licensing-exceptions.csv runs to 496 lines (gate-verified against the archived copy), and the repository accumulates project newsletters, strategy PDFs, and legal documents

## Signals

Signals: none verified in this pass.

Foundation: this repository is the Cloud Native Computing Foundation's
own policy repository, per its README and charter.md. That is an
observed fact, not a signal mark: the repository is not a CNCF project,
so no graduation mark applies, and no OpenSSF Best Practices badge or
ossrules.md listing covers it (ossrules record check returned 404 at
the gate; the badge negative is the drafter's recorded search).

Both target layers stand as Illustration.

## Layers

### Governance and roles

- Records:
  - [charter.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/charter.md) is the foundation charter and creates the Governing Board, TOC, End User TAB, Marketing Committee, and membership classes
  - [maintainers-election-policy.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/policies-guidance/maintainers-election-policy.md) defines maintainer elections for board and TOC seats
  - [legal-committee-charter.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/legal-committee-charter.md) defines Legal Committee composition and voting
  - [coc-committee-charter.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/code-of-conduct/coc-committee-charter.md) defines Code of Conduct Committee roles and decisions
  - [cncfgroups.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/cncfgroups.md) defines how CNCF groups are sponsored and chartered
  - [cncf-membership-guide.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/cncf-membership-guide.md) describes member engagement and governance participation
- Practice: The charter separates business oversight and budget authority in the Governing Board from technical authority in the TOC. Membership classes appoint or elect board representatives, and the TOC is composed through board, end user, maintainer, and TOC selections. Committees have written charters, quorum rules, terms, and conflict of interest limits.
- Why it seems to work: Authority is assigned to named bodies, seats are tied to defined constituencies, and election and removal rules are written down. The split between business and technical decisions reduces ambiguity, while related company limits and committee charters constrain capture.
- Scale fit and cost: This structure fits a foundation with many member organizations and projects. The cost is high: many charters, elections, quorums, and committee records must be maintained, and some authority routes cross into the separate TOC repository.
- Currency: current for the election rules: maintainers-election-policy.md last changed 2026-10-19, charter.md last changed 2025-07-02, and the repository head is dated 2026-12-04 (all gate-verified). The election policy has been updated more recently than the charter, so the layer is not frozen.

### Decisions

- Records:
  - [charter.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/charter.md) sets board and TOC decision procedures and gives the board authority over license exceptions
  - [license-exceptions/README.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/license-exceptions/README.md) describes board-approved license exceptions and the staff workflow that records approvals, denials, and ineligible requests
  - [CNCF-licensing-exceptions.csv](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/license-exceptions/CNCF-licensing-exceptions.csv) is the decision log, with status, issue link, and decision date columns
  - [legal-committee-charter.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/legal-committee-charter.md) sets voting rules for license exception decisions
  - [Proposal to exit NATS from CNCF.pdf](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/documents/nats/Proposal%20to%20exit%20NATS%20from%20CNCF.pdf) is a proposal to exit NATS from CNCF, with stated reasons and a maintainer vote
- Practice: License exception decisions are recorded as structured rows with an outcome, a date, and a link to the request issue. The README says staff apply one decision label and a workflow writes the entry, after which a maintainer reviews and merges the generated pull request. The charter and Legal Committee charter define who votes and how quorum works. The NATS document records a proposal and its reasons, not a final foundation decision.
- Why it seems to work: The exception log is searchable, dated, and tied to an issue, so an approval or denial can be traced. The Legal Committee charter supplies voting and quorum rules for a sensitive class of decisions. The NATS proposal preserves rationale even though it is a proposal rather than a final decision record.
- Scale fit and cost: The structured exception log scales well because outcomes are uniform and machine-readable. The cost is workflow maintenance, label discipline, staff review, and generated files. Proposal and legal PDFs are less searchable and less uniform than the exception CSV.
- Currency: current for license exceptions: license-exceptions/README.md and CNCF-licensing-exceptions.csv were last changed 2026-09-07 (gate-verified), the CSV header is itself stamped "Last updated: 2026-09-07", and the CSV contains decisions dated through 2026-08-19 (gate-verified, first row). The NATS proposal is dated 2025-04-09 and was added 2025-04-23 (add date gate-verified). General board minutes and a complete vote archive were not found in the opened repository paths, so broader decision currency cannot be dated.

### Orientation (scan level)

- Records:
  - [README.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/README.md) is the repository entry point and links governance, project guidance, community guidance, and maintainer roster files
  - [code-of-conduct.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/code-of-conduct.md) sets community behavior and reporting routes
- Practice: The README orients a reader to the policy repository and routes them to the charter, election policy, membership agreement, Code of Conduct, and maintainer records. The Code of Conduct gives reporting routes for incidents and links to the incident resolution procedures.

### Contribution (scan level)

- Records:
  - [dco-guidelines.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/policies-guidance/dco-guidelines.md) explains the Developer Certificate of Origin and real name expectations
  - [README.md](https://github.com/cncf/foundation/blob/88c278c16176050f03905403b2b9ca1e322f57e3/README.md) says non-technical issues are welcome and explains maintainer roster updates
- Practice: Contribution guidance centers on DCO sign-off and issue filing. Held in settings: the GitHub API repository record shows web_commit_signoff_required set to true (gate-verified).

## Followability

Followability: not run in this pass.

## Observed vs claimed

The README calls this the CNCF Policy Repo, and the files show a multi organization foundation with a board, TOC, and committees. The expectation of decision authority as several organizations matches the charter. The expectation of release surface none matches the absence of software release artifacts; the Netlify configuration is for a documentation site, not a software release. The expectation of work shape accumulating records matches the exception CSV and the accumulated PDFs and newsletters.

## Gaps

Release and change, security reporting, continuation, and agent instructions were not studied in this pass. No complete contributor total is stated; the contributors API shows multiple pages but was not counted to a final total. General board meeting minutes and a full vote archive were not found in the opened repository paths. Project lifecycle proposals and graduation or archival records are not present in the opened foundation paths and are pointed to the separate TOC repository. Last change dates for some committee charters were not read. No OpenSSF Best Practices badge was found; a bestpractices.dev search for cncf/foundation returned zero projects (drafter's recorded search; the gate's own endpoint check was inconclusive). No ossrules.md listing was found (gate-verified: the per-project record returns 404).

## Archive

Exact copies of the twelve evidence files cited above are held in the
run's archive at archive/cncf-foundation/, with PROVENANCE.md, under
the archive rule adopted 2026-12-07. This is the first study filed
with an archive set.
