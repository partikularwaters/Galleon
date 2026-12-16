# haiku/haiku

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `a479fc073a8db11f08df0ad5dbffe429f2e68092`
- Kind: System Software; an open-source operating system providing a kernel, kits, drivers, servers, and userland applications compatible with BeOS.
- Metadata: C++, C

## Records found

- By name: `.gitreview`, `AGENTS.md`, `ReadMe.Compiling.md`, `ReadMe.md`, `docs/develop/TODO`, `docs/develop/build/sourcecode.rst`, `docs/develop/index.rst`, `docs/develop/packages/PackagingPolicy.rst`, `docs/develop/release/cookbook.rst`, `docs/develop/release/index.rst`
- Only by the content search: `data/boot/efi/keys/README.md`, `docs/develop/busses/sdhci/sdhci_mmc_driver.rst`, `docs/develop/drivers/basics.rst`, `docs/develop/drivers/disk/ioctls.rst`, `docs/develop/file_systems/xfs.rst`, `docs/develop/kernel/arch/sparc/overview.rst`, `docs/develop/midi/testing.rst`, `docs/develop/net/NetworkStackOverview.rst`, `docs/develop/packages/Infrastructure.rst`, `docs/develop/packages/Migration.rst`, `docs/develop/packages/OldIdeas.rst`, `docs/develop/servers/app_server/AppServer.rst`, `docs/develop/servers/app_server/graphics.rst`, `docs/misc/history.txt`

## Layers

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes the meritocratic structure of the project, designates the contributors group as the consensus body for releases, and outlines the election and responsibilities of the community Release Coordinator. | `ReadMe.md`, `docs/develop/release/index.rst`, `docs/develop/release/cookbook.rst` | 2026-07-21 | The roster and permission levels of the Gerrit contributors group are managed externally on Gerrit and cannot be verified from this tree. |
| Decisions | Outlines consensus-driven decision making for release milestones and feature cutoffs on mailing lists, and marks legacy programmatic interfaces slated for elimination in upcoming releases. | `docs/develop/release/index.rst`, `docs/develop/release/cookbook.rst`, `docs/develop/drivers/disk/ioctls.rst`, `headers/os/drivers/isapnp.h` | 2026-07-21 | No formal Architecture Decision Record (ADR) system or in-tree design decision log exists. |
| Contribution | Instructs contributors on submitting changes via Gerrit code review, points to development guides, and provides standard Gerrit configuration settings for git-review. | `ReadMe.md`, `.gitreview`, `docs/develop/build/sourcecode.rst` | 2025-02-23 | Detailed patch submission guidelines and coding style rules are hosted on the external tracker and wiki. |
| Release and change | Details a complete procedural roadmap and cookbook for branching, stabilization, CI/CD pipeline triggering, candidate image testing, mirror synchronization, and Trac milestone tracking. | `docs/develop/release/index.rst`, `docs/develop/release/cookbook.rst` | 2026-07-21 | None. |
| Security reporting | Explains enrollment of the project signing key into computer firmware keysets to support UEFI Secure Boot. | `data/boot/efi/keys/README.md` | 2022-02-18 | No dedicated security reporting policy, private disclosure contact, or vulnerability handling document is present in the repository. |
| Continuation | Lists remaining documentation conversion work, outlines post-release ticket migration across milestones, and notes speculative packaging concepts. | `docs/develop/TODO`, `docs/develop/release/cookbook.rst`, `docs/develop/packages/OldIdeas.rst` | 2026-07-21 | Active feature roadmaps and bug backlogs reside on external Trac infrastructure rather than in repository records. |
| Orientation | Introduces project objectives, outlines external repository locations, and gives detailed cross-compilation instructions across supported host platforms. | `ReadMe.md`, `ReadMe.Compiling.md`, `docs/develop/index.rst`, `docs/develop/build/sourcecode.rst` | 2026-06-25 | None. |
| Agent instructions | Forbids the submission of any code, documentation, or other content created or edited with artificial intelligence assistance. | `AGENTS.md` | 2026-07-02 | Contains only a negative prohibition, without guidance on permitted automated validation or machine tasks. |

## Practices worth noting

- Chronological release cookbook (`docs/develop/release/cookbook.rst`): Provides an operational checklist covering timeline planning, branching steps, parameter adjustments, build artifact signing, distribution mirror coordination, and tracker milestone rollover.
- Standardized git-review metadata (`.gitreview`): Configures repository-level defaults for Gerrit code review, ensuring contributors can push changes to review pipelines without memorizing custom refspecs.
- Firmware security key instructions (`data/boot/efi/keys/README.md`): Supplies cryptographic signature keys accompanied by hardware-specific BIOS setup guides so users can boot custom builds under UEFI Secure Boot.
- Component separation packaging policy (`docs/develop/packages/PackagingPolicy.rst`): Enforces structural separation of software into isolated runtime, development, documentation, and debugging packages to prevent dependency overlap.

## Stale or misleading records

- `ReadMe.md` references `ReadMe.Compiling` for build procedures, but the actual file in the repository root has the markdown extension `ReadMe.Compiling.md`.
- `docs/develop/packages/OldIdeas.rst` describes a software distribution system based on bundles and HaikuBits, which was superseded by the `packagefs`, `pkgman`, and `HaikuDepot` architecture documented in `docs/develop/packages/Infrastructure.rst`.
- `docs/develop/kernel/obsolete_pnp_manager.rst` documents a legacy Plug and Play driver manager that the document itself identifies as outdated, superseded by the device manager explained in `docs/develop/kernel/device_manager_introduction.rst`.

## Dimensions

- Contribution breadth: Many. The commit history contains 508 unique author names across 69,994 total commits (counted with `git log --format='%aN' | sort -u | wc -l` and `git rev-list --count HEAD`). The top 10 contributors each have between 1,934 and 10,446 non-merge commits (observed via `git shortlog -sn --no-merges HEAD | head -n 10`).
- Decision authority: A small group. According to `ReadMe.md` and `docs/develop/release/index.rst`, the project functions as a meritocracy where stable release decisions and Release Coordinator appointments are made by consensus among active members of the Gerrit contributors group and the development mailing list.
- Release surface: Published. The project produces downloadable operating system installation images in anyboot ISO, raw disk, and virtual machine image formats, along with source archives distributed through Wasabi S3, IPFS, Torrents, and rsync mirrors (`docs/develop/release/cookbook.rst`, `ReadMe.md`).
- Exposure: Exposed. As a complete multi-user operating system implementation, the codebase includes a full network stack (`docs/develop/net/NetworkStackOverview.rst`), hardware and bus drivers, filesystem parsers (`docs/develop/file_systems/`), and system daemons that process untrusted network input and foreign storage media.
- Agent role: Restricted by policy. `AGENTS.md` explicitly bars code, documentation, or other materials generated or modified with AI assistance.
- Work shape: Continuing line, several workflows. The project maintains an ongoing mainline branch with sequential revision markers, alongside release branch workflows, independent build tool repositories, and localization tracks (`docs/develop/release/cookbook.rst`, `docs/develop/build/sourcecode.rst`).

## Gaps

- Gerrit group memberships, review workflows, and voting requirements for code approval could not be inspected because they are hosted remotely on `review.haiku-os.org`.
- Automated test execution pipelines and container build rules run in external Concourse CI systems mentioned in `docs/develop/release/cookbook.rst` rather than in-tree workflow definitions.
- Security vulnerability intake mechanisms, private reporting mailing lists, or advisory processes are not documented in local repository files.
- Release milestones, task priorities, and bug tracking are handled in external Trac instances at `dev.haiku-os.org`.
- Release tags could not be observed locally because `git tag -l` returned 0 tags in this checkout.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 2,390 stars, last push
2026-11-23. The GitHub repository is a mirror: its description says pull
requests are ignored and patches go to Haiku's Gerrit.

| Draft claim | Check | Result |
| --- | --- | --- |
| `AGENTS.md` bans all AI-generated or AI-modified contributions | read (one policy line) | Confirmed. The whole file is the ban; it gives agents no other instruction |
| A meritocracy; the contributors group reaches consensus on releases and nominates a Release Coordinator | `ReadMe.md` line 34, `release/index.rst` lines 15 to 19 | Confirmed. The group's roster lives on Gerrit |
| `ReadMe.md` points to `ReadMe.Compiling`, which is now `ReadMe.Compiling.md` | `grep`, `ls` | Confirmed. Minor |
| `OldIdeas.rst` and the obsolete PnP manager page describe superseded designs | named as historical in their own text | **Reclassified:** records that say they are historical are archives, not stale |
| 508 author names, 69,994 commits | `git log`, `git rev-list` | Confirmed |
| No security policy | `ls`, GitHub API | Confirmed gap in files; private reporting is **off**. Security work happens on external Trac, unchecked |
| Last-change dates | `git log` | **Qualified:** the governance row reports the newest date of three files; `ReadMe.md` is 2025-01-27 and `release/index.rst` 2024-08-20 |
| The study changed no files | `git status` | **Explained:** 33 files show as modified because the tree holds pairs of paths that differ only in letter case, which a macOS checkout cannot keep apart. The agent wrote nothing |

**Judgment calls:**
- **Layer of `AGENTS.md`:** the file is an AI contribution policy addressed
  to agents. It counts for the contribution layer and as the strictest
  point on the AI-policy entry's range: a total ban, where zigbee-herdsman
  bans only autonomous agents.
- **Exposure:** **exposed** (an operating system with a network stack and
  file-system drivers).
- **Decision authority:** **several people by consensus**, recorded as a
  small group, with the roster external.

**Standing:** illustration for the AI-contribution-policy entry (the ban
form) and for governance by consensus with an elected coordinator. Most
working records (tracker, review, roster) are outside the repository, so
this sample tests how far a reader gets from the files alone. Held for O (now run; see below).
Run note for followability: the reader's shallow fetch will hit the same
case collisions; they do not affect prose records.

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS. About 86,800 tokens. The 33 "changed" files are the same case
collisions as in the study; the reader wrote nothing.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | A meritocracy; the contributors group reaches consensus on releases and nominates a coordinator; no decision record | Found as written |
| 2. How a change gets accepted | Gerrit review, following external patch guidelines | Found, mostly as pointers to external pages |
| 3. Private security report | Not in the files | Correct gap |
| 4. Current and planned work | Tracked on Trac; only local task lists in the tree | Correct, with the external pointer found |
| 5. What an agent reads first and must not do | `AGENTS.md`: no AI-generated or AI-modified material of any kind | Found |

**O marks:** governance and roles, contribution, and agent instructions
(the ban). Most of the project's working records are reachable only by
links out of the repository.
