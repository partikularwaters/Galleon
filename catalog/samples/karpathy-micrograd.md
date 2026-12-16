# karpathy/micrograd

Batch 1 sample (candidate 4), drafted by DeepSeek (chat, web search on)
in one pass on 2026-12-07 and gated by Muse (Muse Spark 1.3).
Gate note on file.

- Commit: 7bc720e951fe422b8f8814aa5aa1b64121d26b4c, read 2026-12-07, at depth: standard
- Permalink base: https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/
- Kind: Non-Web Libraries and Frameworks; a tiny scalar autograd engine and neural net library with a PyTorch-like API, packaged as a Python library
- Metadata: Python and Jupyter Notebook; repository created 2020-04-13; about 19,286 stars and 3,063 forks as of 2026-12-07; 25 commits on the default branch in total
- Dimensions:
  - Contribution breadth: a few; evidence: the contributors API lists two accounts, karpathy with 24 contributions and bpesquet with 1 (gate count of the full commit history agrees exactly). This disagrees with the sourcing expectation of one; the observed count is two distinct accounts.
  - Decision authority: one person; evidence: setup.py names Andrej Karpathy as author, the repository owner is karpathy, and the tree at the commit contains no governance or CODEOWNERS file
  - Release surface: published; evidence: the README installation route is pip install micrograd, and setup.py declares package name micrograd and version 0.1.0; the releases and tags APIs return empty arrays, so no GitHub release records exist. The package index page itself was not opened in this pass, so the value rests on the README, setup.py, and third-party package guides that describe a PyPI install.
  - Exposure: low; evidence: the repository is an educational local library with no service, network endpoint, credentials, or deployment configuration
  - Agent role: none; evidence: the recursive tree at the commit contains no AGENTS.md, CLAUDE.md, .cursorrules, or .github/copilot-instructions.md, and the README has no agent instructions
  - Work shape: single job; evidence: the tree centers on one engine module, one neural net module, one demo notebook, one tracing notebook, and one test file, and the commit history is 25 commits with no release series

## Signals

OpenSSF Best Practices badge: no project for micrograd was found on bestpractices.dev in the sources checked, no deps.dev record surfaced in this pass, and the repository makes no badge claim.

ossrules.md listing: not found.

Foundation status: none; a personal repository.

No signal covers any layer, so every layer below stands as Illustration.

## Layers

### Orientation

Records: [README.md](https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/README.md) is the only orientation record; it gives install, usage, training demo, tracing, test, and license routes.

Practice: The README is the sole newcomer entry point. It sends readers in order from installation to a small usage example, then to the demo notebook for training an MLP, then to the tracing notebook, then to the test command and MIT license. It does not provide a documentation directory, a contributing guide, or a map of the repository beyond naming a few files.

Why it seems to work: The project is small enough that one README can cover the whole surface, and it routes readers to runnable notebooks instead of prose documentation.

Scale fit and cost: It pays off for a tiny educational library with one main artifact. The cost is weak onboarding for contributors and no explicit map of where code and tests live.

Currency: Current. The README last changed on 2026-08-03 in the pinned head commit, the same date as the most recent repository commit.

### Continuation

Records: No continuation records found. A recursive tree search at the pinned commit returned no TODO, CHANGELOG, ROADMAP, PLAN, or milestone file, and a README search returned no roadmap or planned text. The README only points to the external microgpt gist and an explainer post, which are not project plan records.

Practice: The repository has no in-repo statement of current or next work. Work direction is not recorded in a roadmap, changelog, todo list, or milestone page.

Why it seems to work: The library is small and stable, so the absence of a plan has not blocked its core educational use. The external successor pointer shows where more advanced work lives, but it is not a continuation record for this repository.

Scale fit and cost: This fits a finished educational artifact with low maintenance cost. The cost is that readers cannot tell from the repository whether the project is active, frozen, or accepting changes.

Currency: Not assessable. There is no continuation record with a last-change date. The repository head is 2026-08-03, but no plan or roadmap exists to compare against that activity.

### Agent instructions

Records: None found. The recursive tree at the pinned commit contains no AGENTS.md, CLAUDE.md, .cursorrules, .github/copilot-instructions.md, or other agent guide. README searches for maintainer, decide, decision, roadmap, planned, governance, security, and vulnerab returned no agent instructions; the only "decision" hit was the phrase "decision boundary" in the training demo description.

Practice: There is no written guide for coding agents. The repository addresses human readers only, through the README and notebooks.

Why it seems to work: The code surface is very small and the README already gives install, usage, and test commands, so a separate agent guide has not been needed.

Scale fit and cost: This fits a compact human-oriented teaching repository. The cost is that an agent has no repository-specific rules for scope, testing, or change style beyond what it can infer from the README and tests.

Currency: Not assessable. No agent guide exists, so there is no last-change date to compare with recent activity.

### Release and change, scan level

Records: [setup.py](https://github.com/karpathy/micrograd/blob/7bc720e951fe422b8f8814aa5aa1b64121d26b4c/setup.py) declares package name micrograd, version 0.1.0, author, MIT license classifier, and Python 3 support. No CHANGELOG file, GitHub releases, or tags were observed.

Practice: Version and package metadata are held in setup.py. Change history is left to commit messages, with no release notes or changelog file.

- Followability: not run in this pass.
- Observed vs claimed: The README claims the project is potentially useful for educational purposes, describes the library as tiny, and gives a pip install route. The files show a small Python package with engine, nn, tests, and notebooks, plus setup.py package metadata. The microgpt gist and explainer post are external claims and were not used as layer evidence.
- Gaps: The followability check was not run, and the pull-request merge record was not checked. Governance and roles, decisions, contribution, and security reporting were not studied in this pass; the tree and README searches found no governance file, decision record, CONTRIBUTING file, CODE_OF_CONDUCT file, SECURITY.md, or security reporting text. The package index page was not opened, so the published value is inference from the README and setup.py, corroborated by third-party package guides. Kind note: the repository fits Non-Web Libraries and Frameworks as an installable Python library with tests; its records do not show research data, experiment tracking, or a data pipeline that would strain that kind, so this probe gives no evidence for a separate Research and Data kind.
