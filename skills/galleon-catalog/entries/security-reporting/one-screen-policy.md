# A one-screen security policy with a private route

Layer: security reporting. Entry (reviewed).

## The gap it answers

A finder discovers a vulnerability and needs a private reporting path. Without one, the finder opens a public issue or walks away. For example, nuqs has no security policy and keeps private vulnerability reporting off, even though it parses untrusted input inside host applications.

## Fits when

- **Exposure:** exposed. The project handles untrusted input, processes other people's data, or runs with privilege.
- **Release surface:** published. Other users or systems run the code.
- **Something smaller is enough** when nothing is released and nobody else runs the code.

## The practice

Place a `SECURITY.md` file at the repository root or in `.github/`. Keep it short enough to read in one minute, and include five parts:

1. **The private route.** Give an email address, a reporting platform, or GitHub private vulnerability reporting. Add a plain line telling reporters not to open public issues. Write the route directly in the repository file, rather than only in repository settings or an organization `.github` repository. Settings and organization files are invisible in a local clone. Verify that any platform setting you name is turned on.
2. **Supported versions.** List which releases receive security fixes.
3. **What happens next.** State the expected response time and how disclosure works.
4. **What is not a security issue.** Name common invalid reports for your project, such as API misuse or attacks requiring local access.
5. **AI-assisted reports.** Require reporters to name the tools they used and confirm that the bug is real and reproducible.

Link to a longer policy only when the project needs detailed procedures.

## Why it works

- Putting the private route first ensures reporters find the contact path immediately.
- Writing the route in a repository file makes it visible in clones and offline checkouts.
- Listing non-security issues lets small teams close invalid reports by citing one line instead of arguing each case.
- Requiring AI disclosure and reproduction filters out fabricated reports. curl ended its bug bounty in January 2026 because of invented submissions.

## Evidence

| Sample | Step | What it shows | Marks | Standing |
| --- | --- | --- | --- | --- |
| [curl `SECURITY.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/SECURITY.md) and [`VULN-DISCLOSURE-POLICY.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/VULN-DISCLOSURE-POLICY.md) (`catalog/samples/curl-curl.md`) | 1, 2, 4, 5 | Short entry with private route; full policy with severity levels, ~20 non-issues, and incident procedure | B, O (security) | **Authority** |
| [curl `BUG-BOUNTY.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/BUG-BOUNTY.md) (`catalog/samples/curl-curl.md`) | 5 | Bug bounty ended in January 2026 because of bad-faith and invented reports | B, O (security) | **Authority** |
| [Django `security.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/security.txt) (`catalog/samples/django-django.md`) | 1, 3, 5 | Root file links only to its website; the full policy is also in the repository. 3-day ack, 90-day target, AI disclosure and verification | O (security) | Illustration |
| [mise `SECURITY.md`](https://github.com/jdx/mise/blob/27e25502d76b35e1ffa0491a11aa10f012100a10/SECURITY.md) (`catalog/samples/jdx-mise.md`) | 1, 2 | Risk inventory per area, current measures, remaining work, and latest-release support | O (security) | Illustration |
| [grok-build `SECURITY.md`](https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/SECURITY.md) (`catalog/samples/xai-org-grok-build.md`) | 1 | Three-line file with HackerOne bounty route and no public issues | pending | Illustration |
| [libkrun `README.md`](https://github.com/libkrun/libkrun/blob/715c1c9857576c7a1e2057abcaf4a782ba527f97/README.md) (`catalog/samples/libkrun-libkrun.md`) | 1 | Private email list and no-public-issues line in README without a policy file | O (security) | Illustration of the minimum |
| [EVE `SECURITY.md`](https://github.com/lf-edge/eve/blob/92671766c4ad5ef16999c064044564e422ab71aa/SECURITY.md) (`catalog/samples/lf-edge-eve.md`) | 1, 3 | Two private routes (list and enabled GitHub reporting), 3-day ack, 90-day disclosure, and EU CRA duties | O (security) | Illustration |
| [ArcadeDB `SECURITY.md`](https://github.com/ArcadeData/arcadedb/blob/3439a63fe6c6897799e1e7c9faf75f59bbcd715a/SECURITY.md) (`catalog/samples/arcadedata-arcadedb.md`) | 1, 3, 4 | Advisories or email, 3- and 10-day targets, and scanner triage rules | O (security) | Illustration |
| [azure-dev `SECURITY.md`](https://github.com/Azure/azure-dev/blob/5538bb9a91dbbacbc47a23b80f58c42790e23868/SECURITY.md) (`catalog/samples/azure-azure-dev.md`) | 1 | Company-wide MSRC response route reused across repositories | O (security) | Illustration |
| [FOSSBilling `.github/SECURITY.md`](https://github.com/FOSSBilling/FOSSBilling/blob/b4b6bdb2cabfcede3b177b8ddfb532e3892adcd2/.github/SECURITY.md) (`catalog/samples/fossbilling-fossbilling.md`) | 1, 4, 5 | Advisories route, rejected report kinds, and ban on fully AI-written reports | O (security) | Illustration |
| [Mudlet `SECURITY.md`](https://github.com/Mudlet/Mudlet/blob/2837eb8c581940c68c41028bbf811c057f814d4b/SECURITY.md) (`catalog/samples/mudlet-mudlet.md`) | 1, 2, 3 | Working route and 7-day response, but supported-version table is two major versions behind | O (security, stale) | Counter-example |
| [training-material `SECURITY.md`](https://github.com/galaxyproject/training-material/blob/2372a1c2ac0595c08365fab5fd9c08f932fde0a1/SECURITY.md) (`catalog/samples/galaxyproject-training-material.md`) | 1, 3 | Points to GitHub private reporting, which is off in settings (dead route) | counter-example | Counter-example |
| [Longhorn `SECURITY.md`](https://github.com/longhorn/longhorn/blob/0321ced5c16eeace7babad218efaca7a98ef5d0d/SECURITY.md) (`catalog/samples/longhorn-longhorn.md`) | 1, 5 | Private email route requiring working PoC and AI tool/model disclosure | O (security) | Illustration |
| [Copacetic `SECURITY.md`](https://github.com/project-copacetic/copacetic/blob/40dc9b839e0c3fe057f4dd24ee78b0342d7bac7d/SECURITY.md) and [praxis `SECURITY.md`](https://github.com/praxis-app/praxis/blob/6539684146d95ce5fc49eacabbcb068110e7c02e/SECURITY.md) (`catalog/samples/project-copacetic-copacetic.md`, `catalog/samples/praxis-app-praxis.md`) | 1 | GitHub private reporting written in `SECURITY.md` with setting turned on | O (security) | Illustration |
| [claude-command-center `SECURITY.md`](https://github.com/amirfish1/claude-command-center/blob/d1aa20198376d81d1e11ea81e40ce2edc906bbe3/SECURITY.md) (`catalog/samples/amirfish1-claude-command-center.md`) | 1 | Points to `LICENSE` for contact handle (none exists) while private reporting is off | counter-example | Counter-example |
| nuqs, rpm, retry-go, roaring, pygit2, QuantEcon.py, codecast (`catalog/samples/`: 47ng-nuqs.md, rpm-software-management-rpm.md, avast-retry-go.md, roaringbitmap-roaring.md, libgit2-pygit2.md, quantecon-quantecon-py.md, codecast-sh-codecast.md) | 1 | No written security policy in repository files | pending | Gap |
| zigbee-herdsman, awkward, smooth-app, foundry-book (`catalog/samples/`: koenkk-zigbee-herdsman.md, scikit-hep-awkward.md, openfoodfacts-smooth-app.md, foundry-rs-book.md) | 1 | Route only in settings or organization `.github` repository; invisible in clone | pending | Counter-example |
| nextcloud-docs, woocommerce-ios (`catalog/samples/`: nextcloud-documentation.md, woocommerce-woocommerce-ios.md) | 1 | Bug-bounty route in `AGENTS.md` or `README.md` with no `SECURITY.md` | pending | Illustration of the minimum |

## Limits

- The one-screen form is a composite: no single sample shows all five practice parts together. Curl covers most parts and links to a full policy; Django covers a different subset. Read the practice as assembled from observed parts, not as one observed file.

- Response-time promises were not checked against actual handling in any sample, so operational currency is unchecked.
- Supported-version tables go stale when maintainers ship major releases without updating `SECURITY.md`, as seen in Mudlet.
- Written routes fail when they point to disabled platform settings or missing handles, as seen in training-material and claude-command-center.
- Whether regulatory duties, such as EVE's EU Cyber Resilience Act section, belong in the one-screen file or a linked page remains open.
- Pilot items nuqs, rpm, codecast, zigbee-herdsman, awkward, smooth-app, foundry-book, nextcloud-docs, woocommerce-ios, retry-go, roaring, pygit2, and QuantEcon.py have sample files in the catalog. Their security-reporting marks stay pending until read from those samples.

## Cost

Writing the initial file takes an hour or less. Keeping it accurate requires updating supported versions at each major release and checking that the route still reaches a maintainer.

## Alternative form

**Risk inventory, for a project run by one person:** mise's form lists each area's risk, current mitigations, and remaining gaps. It states single-maintainer risk openly. Choose this form when users must judge how far to trust software that installs or runs other tools.

Reviewed: 2026-12-09. Evidence checked against the cited samples.
