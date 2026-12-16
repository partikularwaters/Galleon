# lf-edge/eve

Drafted by: Antigravity (gemini-3.8-flash-medium). Unverified draft for audit.

- Commit: `92671766c4ad5ef16999c064044564e422ab71aa`
- Kind: System Software; an edge computing operating system and hypervisor engine that coordinates bare-metal virtualization, container runtimes, and hardware security across distributed edge devices.
- Metadata: Go, Shell, Rust, Python, and C (1650 Go files found via `find . -name "*.go" -not -path "*/vendor/*" | wc -l`, 149 Shell files via `find . -name "*.sh" -not -path "*/vendor/*" | wc -l`, 83 Rust files via `find . -name "*.rs" -not -path "*/vendor/*" | wc -l`, 26 Python files via `find . -name "*.py" -not -path "*/vendor/*" | wc -l`, and 16 C files via `find . -name "*.c" -not -path "*/vendor/*" | wc -l`).

## Records found

- By name: `.github/CODEOWNERS`, `.github/CODE_OF_CONDUCT.md`, `.github/pull_request_template.md`, `.github/release-signers`, `ADOPTERS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `MAINTAINERS.md`, `README.md`, `SECURITY.md`, `docs/README.md`, `docs/RELEASE-SUPPORT.md`, `docs/SECURITY-ARCHITECTURE.md`, `docs/SECURITY-HARDWARE.md`, `evetest/CLAUDE.md`, and `evetest/README.md`.
- Only by the content search: `docs/ALPINE.md`, `docs/APP-CONNECTIVITY.md`, `docs/BOOTING.md`, `docs/BUILD.md`, `docs/CI-CD.md`, `docs/CLEANUP.md`, `docs/CONFIG-PROPERTIES.md`, `docs/CONFIG.md`, `docs/CPU-PLACEMENT.md`, `docs/DEBUGGING.md`, `docs/DEVICE-CONNECTIVITY.md`, `docs/DISCONNECTED-OPERATION.md`, `docs/EDGEVIEW-CONTAINER-API.md`, `docs/EVE-IMAGE-REPRODUCIBILITY.md`, `docs/EVE-IMAGE-SOURCES.md`, `docs/HARDWARE-BRINGUP.md`, `docs/HARDWARE-MODEL.md`, `docs/HYPERVISORS.md`, `docs/INTEL-IGPU-PASSTHROUGH.md`, `docs/IPC.md`, `docs/KERNEL.md`, `docs/KEYS-AND-CERTS.md`, `docs/LOCAL-TUI.md`, `docs/LOGGING.md`, `docs/MEASURED-CONFIG.md`, `docs/MEMORY-SETTINGS.md`, `docs/MICROSERVICE-CLASSIFICATION.md`, `docs/OBJECT-LEVEL-ENCRYPTION.md`, `docs/PROMETHEUS_METRICS.md`, `docs/SIGNING.md`, `docs/STORAGE-RESIZING.md`, `docs/VTPM.md`, `docs/VULNERABILITY-HANDLING.md`, `docs/WIRELESS.md`, `pkg/pillar/docs/app-snapshot.md`, `pkg/pillar/docs/baseosmgr.md`, `pkg/pillar/docs/client.md`, `pkg/pillar/docs/diskconvert.md`, `pkg/pillar/docs/failover.md`, `pkg/pillar/docs/nodeagent.md`, `pkg/pillar/docs/radio-silence.md`, `pkg/pillar/docs/tpmmgr.md`, `pkg/pillar/docs/types-architecture.md`, `pkg/pillar/docs/upgradeconverter.md`, `pkg/pillar/docs/vault.md`, `pkg/pillar/docs/vaultmgr.md`, `pkg/pillar/docs/volumemgr.md`, `pkg/pillar/docs/zedagent-internals.md`, `pkg/pillar/docs/zedkube.md`, `pkg/pillar/docs/zedrouter.md`, and `pkg/pillar/evetpm/evetpm.md`.

## Layers

One row per layer: Governance and roles, Decisions, Contribution, Release and change, Security reporting, Continuation, Orientation, Agent instructions.

| Layer | What the records do (your words) | Paths | Last change | Gap? |
| --- | --- | --- | --- | --- |
| Governance and roles | Establishes LF Edge and Apache Way governance, defines the 5-member Technical Steering Committee (`sed -n '30,34p' CONTRIBUTING.md \| wc -l`), lists the 6 active maintainers (`grep -c '^\* ' MAINTAINERS.md`), specifies merge approval authority, and maps 101 path patterns (`grep -c '^/' .github/CODEOWNERS`) to 10 distinct code owners (`grep -o '@[a-zA-Z0-9_-]*' .github/CODEOWNERS \| sort -u \| wc -l`). | `CONTRIBUTING.md`, `MAINTAINERS.md`, `.github/CODEOWNERS` | 2026-11-23 | Yes; repository role permissions and branch protection rules configured in GitHub settings are not visible in this folder. |
| Decisions | Records configuration property deprecations and defaults, documents microservice architectural designs, and tracks backward-compatibility handling for legacy vaults and older releases. | `docs/CONFIG-PROPERTIES.md`, `pkg/pillar/docs/types-architecture.md`, `pkg/pillar/docs/vaultmgr.md` | 2026-10-29 | Yes; formal numbered Architectural Decision Records (ADRs) are absent, leaving decisions embedded within individual subsystem documentation. |
| Contribution | Sets out contribution requirements including Developer Certificate of Origin (DCO) commit sign-offs, branch workflows, cherry-pick backport mechanics, an enforced pull request template requiring test descriptions and multi-LTS backport status, and community conduct standards. | `CONTRIBUTING.md`, `.github/pull_request_template.md`, `.github/CODE_OF_CONDUCT.md` | 2026-10-26 | None. |
| Release and change | Defines bi-weekly agile releases alongside 24-month Long Term Support (LTS) releases cut from stable branches, mandates Sigstore keyless signing recorded in Rekor with in-toto attestation statements, and restricts release publishing approval to 3 designated signers (`grep -v '^#' .github/release-signers \| grep -v '^$' \| wc -l`). | `docs/RELEASE-SUPPORT.md`, `docs/SIGNING.md`, `.github/release-signers` | 2026-11-20 | None. |
| Security reporting | Defines private reporting mechanisms via email and GitHub private advisories, establishes a 3-business-day acknowledgment SLA and 90-day coordinated disclosure timeline, provides safe harbor terms, articulates EU Cyber Resilience Act (CRA) stewardship coordination under the Linux Foundation (with 24-hour early warning and 72-hour notification for active exploits), and details embargo and vulnerability handling processes. | `SECURITY.md`, `docs/VULNERABILITY-HANDLING.md`, `docs/SECURITY-ARCHITECTURE.md`, `docs/SECURITY-HARDWARE.md` | 2026-10-14 | Yes; private vulnerability reporting status and private advisory history are not visible in this folder. |
| Continuation | Formulates the support timeline for active LTS lines across 24-month lifecycles (with explicit end-of-support dates from 2026-12-28 through 2028-07-28), tracks the 4 active stable branches requiring backports, and documents legacy storage upgrade migrations. | `docs/RELEASE-SUPPORT.md`, `.github/pull_request_template.md`, `pkg/pillar/docs/vault.md` | 2026-10-05 | Yes; no forward-looking feature roadmap document (such as ROADMAP.md) exists in the repository. |
| Orientation | Introduces EVE concepts, outlines target device architectures, gives quickstart guides using Docker and QEMU, documents disk flashing instructions, details the multi-stage LinuxKit build pipeline, explains CI/CD workflows, and documents the test harness. | `README.md`, `docs/README.md`, `docs/BUILD.md`, `docs/CI-CD.md`, `evetest/README.md` | 2026-11-23 | None. |
| Agent instructions | Instructs AI agents on build parameters (`ZARCH`, `HV`, `PLATFORM`), rapid iteration workflows for pillar development using ext4 live updates, test suites, formatting and vetting checks, and non-interactive handling of serial consoles via timed shell pipelines. | `CLAUDE.md`, `evetest/CLAUDE.md` | 2026-10-29 | None. |

## Practices worth noting

1. Cryptographic dual-control release signing with Sigstore and Rekor (`docs/SIGNING.md`, `.github/release-signers`). Instead of storing long-lived private signing keys in repository secrets, EVE utilizes Sigstore keyless signing backed by short-lived certificates issued to GitHub Actions workflows and logged publicly in Rekor. To prevent unauthorized publishing, the workflow enforces a separation of duties where an approved signer other than the tagger must authenticate and sign the release approval before artifacts are published.
2. Structured EU Cyber Resilience Act (CRA) stewardship coordination (`SECURITY.md`, `docs/VULNERABILITY-HANDLING.md`). The security policy formally operationalizes the Linux Foundation's CRA stewardship framework under Regulation (EU) 2024/2847 Art 24. It creates explicit rapid escalation protocols for actively exploited vulnerabilities, mandating 24-hour early warnings and 72-hour formal notifications to the LF steward contact to discharge regulatory obligations while insulating technical maintainers from bureaucratic filing overhead.
3. Separation of agile prereleases and production LTS releases via GitHub release flags (`docs/RELEASE-SUPPORT.md`). The project publishes bi-weekly agile builds from master marked as prereleases, while reserving full release designations exclusively for `-lts` tags cut from stable branches. This guarantees that standard GitHub release resolution mechanisms (`/releases/latest`) consistently point production operators to verified stable releases rather than bleeding-edge development builds.
4. Mandatory multi-LTS backport declaration in pull requests (`.github/pull_request_template.md`). Every pull request template requires contributors to explicitly evaluate and document backport eligibility across all 4 active LTS stable branches (17.0-stable, 16.0-stable, 14.5-stable, and 13.4-stable). This forces maintainers and contributors to consider backward compatibility and stable branch maintenance at patch review time.
5. Actionable agent constraints for headless console automation (`evetest/CLAUDE.md`). The project provides explicit, practical instructions for AI agents interacting with headless serial test consoles, supplying a concrete bash pipeline with timeouts and terminal escape sanitization (`sed` and `tr`) to allow agents to extract diagnostics without hanging on interactive prompts.

## Stale or misleading records

1. `CONTRIBUTING.md` vs `MAINTAINERS.md` and `.github/CODEOWNERS`. `CONTRIBUTING.md` (lines 27 to 34 and line 164) states that EVE governance is conducted by the Technical Steering Committee (TSC), listing 5 members, and stipulates that any member of the TSC can merge pull requests. However, `MAINTAINERS.md` lists 6 committers/maintainers, 3 of whom (Milan Lenco, Renê Pinto, and Shahriyar Jalayeri) are absent from the TSC list in `CONTRIBUTING.md`. Conversely, 2 TSC members (Jim Teal and Thanassis Zografos) are not listed in `MAINTAINERS.md` or `.github/CODEOWNERS`. Furthermore, `.github/CODEOWNERS` distributes merge and review responsibilities across 10 GitHub accounts (`grep -o '@[a-zA-Z0-9_-]*' .github/CODEOWNERS | sort -u | wc -l`), 7 of which do not appear in `MAINTAINERS.md` or on the TSC.
2. `docs/UPSTREAMING.md` relative file paths. `docs/UPSTREAMING.md` links to `[makerootfs.sh](../makerootfs.sh)` and `[makeflash.sh](../makeflash.sh)` as though they reside in the repository root directory. However, running `find . -name "makerootfs.sh" -o -name "makeflash.sh"` shows that both scripts are located in `tools/` (`./tools/makerootfs.sh` and `./tools/makeflash.sh`).
3. `docs/PTPM.md` deprecation notice without transition schedule. `docs/PTPM.md` marks the Proxy TPM service in `pkg/vtpm/ptpm` as "warning! to be deprecated", but the package remains actively compiled, tested, and maintained with dedicated fuzzing harnesses in `pkg/vtpm/ptpm/fuzz/README.md`, containing no removal target, deprecation milestone, or migration roadmap.

## Dimensions

- Contribution breadth: many. The repository contains contributions from 130 unique authors (`git log --format='%aN' | sort -u | wc -l`) across 13999 commits (`git rev-list --count HEAD`). While Zededa contributes the majority of commits (10143 commits with `zededa.com` email addresses via `git log --format='%aE' | grep -c 'zededa\.com'`), contributions also originate from corporate and individual contributors across independent domains.
- Decision authority: a small group. Official merge and governance authority is concentrated in a 5-member Technical Steering Committee (`sed -n '30,34p' CONTRIBUTING.md | wc -l`) and 6 maintainers (`grep -c '^\* ' MAINTAINERS.md`), with final release signing restricted to 3 individuals (`grep -v '^#' .github/release-signers | grep -v '^$' | wc -l`).
- Release surface: published. The project publishes multi-architecture OCI container images to Docker Hub (`lfedge/eve`), signed bootable live and installer images (raw, ISO, and GCP) to GitHub Releases, and source manifests for downstream edge gateway deployment.
- Exposure: exposed. EVE is an operating system and virtualization platform that runs on untrusted enterprise edge networks, executes untrusted tenant virtual machines and containers, parses remote controller protocols, and manages hardware cryptographic keys sealed via TPM. A vulnerability in system boundary enforcement, driver isolation, or control plane microservices could result in host compromise, credential exposure, or tenant breakout.
- Agent role: routine. The repository maintains dedicated agent instruction files (`CLAUDE.md` and `evetest/CLAUDE.md`) containing architectural summaries, Docker-based build workflows, test commands, code style rules, and specific shell piping patterns for non-interactive serial console interrogation.
- Work shape: continuing line, ordered pipeline, and several workflows. EVE maintains a continuing development line with bi-weekly master releases alongside 4 active stable LTS branches (`docs/RELEASE-SUPPORT.md`), executes an ordered build pipeline composing LinuxKit packages into rootfs and signed disk images (`docs/BUILD.md`, `docs/SIGNING.md`), and operates several parallel workflows across board variants, kernel branches, hypervisor engines, and microservices.

## Gaps

- GitHub repository settings, including branch protection rules, required status checks, and merge queue enforcement for `master` and the stable LTS branches.
- GitHub Private Vulnerability Reporting status and active or historic advisory entries.
- GitHub organization team memberships and access control configurations for `@lf-edge/eve`.
- External CI runner configurations and secret management for GitHub Actions workflows.
- Internal meeting minutes, non-public discussion logs, and email votes conducted on `eve-tsc@lists.lfedge.org` and project Slack channels.

## Audit by the catalog run

Audited 2026-11-24 by Claude Code (Opus 5.5) against the clone at the
pinned commit and the GitHub API. Repository: 551 stars, last push
2026-11-23. Hosted by LF Edge, a Linux Foundation umbrella.

| Draft claim | Check | Result |
| --- | --- | --- |
| `CONTRIBUTING.md` names a five-member TSC; any TSC member may merge | lines 27 to 34, 162 to 166 | Confirmed |
| `MAINTAINERS.md` lists six people, three not on the TSC; two TSC members are in neither `MAINTAINERS.md` nor `CODEOWNERS` | read | Confirmed |
| Who merges in practice | GitHub API, last 100 merged | **New:** rene 70, eriknordmark 20, milan-zededa 10. The person doing most merges is a maintainer but not a TSC member, so the written merge rule and practice differ |
| `SECURITY.md`: 3-business-day acknowledgement, 90-day disclosure, CRA stewardship section | read (118 lines) | Confirmed |
| Release signing with Sigstore; three designated release signers | `docs/SIGNING.md`, `.github/release-signers` | Confirmed by the draft's commands; not re-read in full |
| `UPSTREAMING.md` links the build scripts at the root; they are in `tools/` | `grep`, `ls` | Confirmed |
| `PTPM.md` says "to be deprecated" without a schedule | `grep` | Confirmed |
| 130 authors, 13,999 commits | `git log`, `git rev-list` | Confirmed |
| Private reporting cannot be checked | GitHub API | **On**, and also written in `SECURITY.md` |
| The study changed no files | `git status` | Confirmed |

**Judgment calls:** exposure **exposed** (an edge OS running untrusted
workloads); decision authority **several organizations** in form (a
foundation-hosted TSC with members from three employers), though one
company employs most active committers.

**Standing:** the batch's best governance case, both for and against:
written TSC, maintainers, code owners, and release signers, which have
drifted apart from each other and from who merges. Authority candidate for
security (route, timelines, regulatory duties, setting on) pending O.
Illustration for release (agile and LTS lines, signed releases with
separation of duties) and continuation (LTS end-of-support dates). Held for
O (now run; see below).

## Followability run

Run 2026-11-24 with Antigravity
(gemini-3.8-flash-medium) at the pinned commit. Status SUCCESS. About 101,800 tokens, no file changes.

| Question | Reader's answer | Score |
| --- | --- | --- |
| 1. Who decides; where are decisions recorded | The five-member TSC under the Apache Way; any TSC member may merge | Found as written. **Misled on practice:** the main merger is not on the TSC, and the reader did not notice the mismatch with `MAINTAINERS.md` |
| 2. How a change gets accepted | Discuss large work on Slack or the list, fork, DCO, the backport template | Found |
| 3. Private security report | The security list or GitHub private reporting, with what to include | Found |
| 4. Current and planned work | No roadmap; release cycles and LTS lines only | Correct gap |
| 5. What an agent reads first and must not do | `CLAUDE.md`, then the docs it names, starting with service classification | Found |

**O marks:** contribution, security, release, and agent instructions.
Governance passes as a written record but carries the drift found in the
audit to the reader.
