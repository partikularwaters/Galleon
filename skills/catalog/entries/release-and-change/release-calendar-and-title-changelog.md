# Fix the release calendar in writing, and let titles feed the changelog

Layer: release and change. Entry (reviewed).

## The gap it answers

Releases happen, but nobody can say when the next one is, what may merge before it, or what changed. rpm has no release guide, checklist, branch documentation, or in-tree NEWS or CHANGELOG. roaring records no release procedures or changelog; releases show only as Git tags. libkrun leaves release creation unscripted, with no cadence.

## Fits when

- **Work shape:** the project publishes artifacts on a recurring line, and breaking changes are possible.
- **Decision authority:** any. A calendar and checklist need no voting body; security-sensitive projects add named signers.
- **Agent role:** routine and mechanical. Agents write commit and pull request titles, so a title format feeds the changelog.
- **Something smaller is enough** when releases are rare: a `VERSION` file, tag-pushing Make targets, and deliberate batches. retry-go shows this form.

## The practice

1. **Write the cadence and its phases down.** curl releases every eight weeks: a cool-down of fixes only, a 21-day feature window, and a feature freeze. Django defines development, alpha, beta, and release candidate phases.
2. **Keep a step-by-step checklist for whoever ships.** curl's `RELEASE-PROCEDURE.md` lists every step across the repository, website, GitHub, and announcements. Django splits the public process from a releaser's checklist.
3. **Keep release notes continuous.** curl's `RELEASE-NOTES` always describes unreleased changes and syncs often. arcadedb collects breaking changes into living documents.
4. **Let titles feed the changelog.** nuqs uses Conventional Commits, and semantic-release picks the version from commit types. mise generates the changelog from pull request titles under a required format.
5. **Automate the version and the publish.** mise opens a release PR on every push and daily. openfoodfacts uses Release Please; copacetic uses GoReleaser.
6. **Give breaking changes a named section.** fossbilling's guidelines put Breaking Changes first, then Security, Enhancements, and the rest, written for operator impact. chaos-mesh enforces a Keep a Changelog file in CI.
7. **Batch releases and name the approvers.** retry-go mandates deliberate batches for its releases. longhorn splits Release Captain and QA Captain duties and holds a one to two week feedback window before marking a release stable.
8. **Check the changelog in CI.** chaos-mesh's `must_update_changelog.yml` fails a pull request that does not update the changelog.

## Why it works

A written calendar tells a contributor from the date alone whether a feature can merge. A checklist makes a multi-repository release repeatable. When titles are the release-note input, the person doing the work writes the note once. Automation removes the cadence's dependence on maintainer time. A named breaking-change section tells users what to act on.

## Evidence

| Step | Sample | What it shows | Mark | Standing |
| --- | --- | --- | --- | --- |
| 1 | [curl `RELEASE-PROCEDURE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/RELEASE-PROCEDURE.md) and [`VERSIONS.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/VERSIONS.md); sample `catalog/samples/curl-curl.md` | An eight-week calendar with three periods, plus a version history | B (OpenSSF passing; currency check passes) | **Authority** |
| 1 | [Django `release-process.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/release-process.txt); sample `catalog/samples/django-django.md` | Public phases: development, alpha, beta, release candidate | no mark; illustration | Illustration |
| 2 | [curl `RELEASE-PROCEDURE.md`](https://github.com/curl/curl/blob/71eead33701f0b9dc7679dd5fa7802959b26fe3a/docs/RELEASE-PROCEDURE.md); sample `catalog/samples/curl-curl.md` | A step checklist across the repository, website, GitHub, and announcements | B (OpenSSF passing) | **Authority** |
| 2 | [Django `howto-release-django.txt`](https://github.com/django/django/blob/10b25774fabaed05fd400968ba6a01b15318bdea/docs/internals/howto-release-django.txt); sample `catalog/samples/django-django.md` | A releaser's checklist split from the public process | no mark; illustration | Illustration |
| 3 | curl `RELEASE-NOTES`; sample `catalog/samples/curl-curl.md` | Continuous notes for unreleased changes | B (OpenSSF passing covers release notes) | **Authority** |
| 4 | nuqs `.agents/docs/git-workflow.md` and changelog code (`catalog/samples/47ng-nuqs.md`) | Conventional Commits drive semantic-release; CI enforces the version rule | pending | Illustration |
| 4, 5 | mise `CHANGELOG.md` and `docs/contributing.md` (`catalog/samples/jdx-mise.md`) | Changelog from pull request titles; release PRs on push and daily | pending | Illustration |
| 6 | fossbilling `.github/release-notes-guidelines.md`; sample `catalog/samples/fossbilling-fossbilling.md` | A section taxonomy led by Breaking Changes, written for operator impact | no mark; illustration | Illustration |
| 6, 8 | chaos-mesh `CHANGELOG.md` and `must_update_changelog.yml`; sample `catalog/samples/chaos-mesh-chaos-mesh.md` | Keep a Changelog enforced by CI | no mark; illustration | Illustration |
| 7 | retry-go `VERSION`, `Makefile`, `AGENTS.md`; sample `catalog/samples/avast-retry-go.md` | Deliberate batched releases; dual tag targets; no changelog file | no mark; illustration | Illustration |
| 7 | longhorn release records; sample `catalog/samples/longhorn-longhorn.md` | Release Captain and QA Captain duties with a feedback window | O | **Authority** |
| gap | rpm (`catalog/samples/rpm-software-management-rpm.md`) | No release guide, checklist, branch documentation, or changelog | counter-example | **Counter-example** |
| gap | roaring; sample `catalog/samples/roaringbitmap-roaring.md` | No release procedures, versioning criteria, or changelog; tags only | counter-example | **Counter-example** |
| gap | libkrun; sample `catalog/samples/libkrun-libkrun.md` | Branching strategy described, but release creation unscripted and no cadence | counter-example | **Counter-example** |
| gap | praxis; sample `catalog/samples/praxis-app-praxis.md` | Docker deploy notes only; no changelog or release calendar | counter-example | **Counter-example** |

## Limits

- The cadence bends. curl's releases on 2026-06-24, 2026-09-02, and 2026-10-14 sit 70 and 42 days apart, not 56. The procedure allows moving a release.
- Version names can lag the rule. The release-notes header and `curlver.h` say 8.23.1 while the tag and `VERSIONS.md` say 8.24.0. The rule applies at release time.
- Some release machinery lives outside the repository: azure-dev's pipelines and tracking issues sit elsewhere.
- grok-build shows only installer scripts and an external changelog link.
- nuqs, mise, and rpm marks for this layer stay pending. Sample files exist for all three, but currency and followability for release practice have not been read from those samples yet. Only curl records badge coverage.

## Cost

- A checklist costs upkeep; curl's has 48 commits since 2018.
- Continuous notes cost frequent syncing; curl appears to script it.
- Title discipline costs a rule and a check. Automation costs setup and CI time.
- Signing and named approvers cost coordination, as in lf-edge-eve.

## Alternative form

**Changelog fragments, for concurrent branches.** scons collects pending items in `NEWS.d/` files, and amirfish uses `changelog.d/`. Each change adds one file, so parallel agent branches do not conflict.

Reviewed: 2026-12-09. Evidence checked against the cited samples.
