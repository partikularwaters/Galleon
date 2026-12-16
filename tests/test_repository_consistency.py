"""Drift checks: public records match the repository they describe.

Links in authored navigation Markdown resolve, authored tracked files carry no machine
paths or real email addresses, and the check counts quoted in docs/verification.md match
the test suite. Evidence and result records are exempt from the authored scan: exact
archive copies, benchmark and followability results, orchestration pilot results, and
research drafts quote other projects and record what was observed. Sample studies are
exempt from the authored scan too, because sample studies quote other projects, but
sample studies carry one narrow private-reference scan: the patterns name this
repository's own private machinery and people, in contexts public sample content does
not produce. These run only in a Git checkout, because the tracked-file list comes
from Git.
"""
from pathlib import Path
import hashlib
import re
import shutil
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
GIT = shutil.which('git')
NUMBERS = {'two': 2, 'seven': 7}
PERSONAL = [re.compile(p) for p in (r'/Users/[^/\s]+/', r'/home/[a-z][^/\s]*/', r'/root/',
                                     r'[A-Za-z]:[\\/]Users[\\/]')]
EMAIL = re.compile(r'(?<![\w.%+-])[A-Za-z][A-Za-z0-9._%+-]*@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}\b')
# Synthetic domains, Git remote addresses, and image-scale names such as icon@2x.png are not personal.
SYNTHETIC = re.compile(r'@(?:[A-Za-z0-9-]+\.)*(?:invalid|example\.(?:com|org|net))$|^git@|@\dx\.')
# Evidence and result records. Their bytes are the record; never edit them to pass.
EVIDENCE_PREFIXES = (
    'catalog/archive/',
    'catalog/benchmark/',
    'catalog/followability/',
    'catalog/orchestration-pilot/',
    'catalog/research/',
    'catalog/samples/',
)
# Historical verification records quote inventories and pilot output verbatim.
LINK_EXEMPT_PREFIXES = EVIDENCE_PREFIXES + ('logbook/verification/',)
# Private references that must never reach a published sample study. The
# patterns are built from fragments so the literals themselves stay out of
# this published test. Each pattern is narrow: a private script name, a
# private record path, the operator named in a run context, a private home
# folder, a machine path, the operator username, the private repository
# name, and internal skill names. Public words that merely resemble a
# pattern, such as a local-fork workflow in a studied project, do not match.
PRIVATE_SAMPLE = [re.compile(pattern, re.IGNORECASE) for pattern in (
    r'run-' + r'reader',
    r'catalog/' + r'research/',
    r'\bMad' + r"rid(?:'s|\s+(?:run|request|separate))",
    r'\bby Mad' + r'rid\b',
    r'~/' + r'fresh',
    r'/Users/[^/\s]+/',
    r'\bmadrid' + r'j1689\b',
    r'galleon' + r'-harness',
    r'\blocal-(?:run' + r'ner|pur' + r'sue|pro' + r'duce|in' + r'take|la' + r'nd'
    r'|le' + r'arn|main' + r'tain|remem' + r'ber|save' + r'this)\b',
)]


def tracked(pattern=None):
    args = [GIT, 'ls-files', '-z'] + ([pattern] if pattern else [])
    run = subprocess.run(args, cwd=ROOT, capture_output=True, timeout=60)
    if run.returncode:
        raise unittest.SkipTest('not a Git checkout')
    return [name for name in run.stdout.decode('utf-8').split('\0') if name]


def count(name):
    """Count the tests in a module, or in one of its classes when named as module.Class."""
    module, _, cls = name.partition('.')
    suite = unittest.defaultTestLoader.discover(str(ROOT / 'tests'), pattern=module + '.py')

    def tests(item):
        if isinstance(item, unittest.TestSuite):
            for child in item:
                yield from tests(child)
        else:
            yield item
    return sum(1 for test in tests(suite) if not cls or type(test).__name__ == cls)


def count_all():
    """Count every test in the repository suite, deep checks excluded."""
    suite = unittest.defaultTestLoader.discover(str(ROOT / 'tests'), pattern='test_*.py')

    def tests(item):
        if isinstance(item, unittest.TestSuite):
            for child in item:
                yield from tests(child)
        else:
            yield item
    return sum(1 for _test in tests(suite))


def number(word):
    return int(word) if word.isdigit() else NUMBERS[word.lower()]


@unittest.skipUnless(GIT, 'git is not installed')
class RepositoryConsistency(unittest.TestCase):
    def test_authored_markdown_links_resolve(self):
        files = [name for name in tracked('*.md') if not name.startswith(LINK_EXEMPT_PREFIXES)]
        # The link checker accepts at most 256 named documents per run.
        failures = []
        for start in range(0, len(files), 200):
            batch = files[start:start + 200]
            run = subprocess.run([sys.executable, '-B', str(ROOT / 'skills/galleon-audit/scripts/check_links.py'),
                                  '--root', str(ROOT), *batch], capture_output=True, timeout=120)
            if run.returncode:
                failures.append(run.stdout.decode('utf-8', 'replace'))
        self.assertEqual(failures, [], '\n'.join(failures))

    def test_authored_files_carry_no_machine_paths_or_real_email_addresses(self):
        self.maxDiff = None
        found = []
        for name in tracked():
            if name == Path(__file__).relative_to(ROOT).as_posix():
                continue
            if name.startswith(EVIDENCE_PREFIXES):
                continue
            try:
                text = (ROOT / name).read_text(encoding='utf-8')
            except (UnicodeDecodeError, OSError):
                continue
            for number_, line in enumerate(text.splitlines(), 1):
                if any(p.search(line) for p in PERSONAL):
                    found.append(f'{name}:{number_}: machine path')
                for match in EMAIL.finditer(line):
                    if not SYNTHETIC.search(match.group(0)):
                        found.append(f'{name}:{number_}: email address')
        self.assertEqual(found, [])

    def test_sample_studies_carry_no_private_references(self):
        files = tracked('catalog/samples/*.md')
        self.assertTrue(files, 'no sample studies found to scan')
        found = []
        for name in files:
            text = (ROOT / name).read_text(encoding='utf-8')
            for number_, line in enumerate(text.splitlines(), 1):
                if any(pattern.search(line) for pattern in PRIVATE_SAMPLE):
                    found.append(f'{name}:{number_}: private reference')
        self.assertEqual(found, [])

    def test_verification_counts_match_the_tests(self):
        text = ' '.join((ROOT / 'docs/verification.md').read_text(encoding='utf-8').split())
        helpers = {'reading-cost': 'test_token_count', 'link': 'test_link_checking',
                   'inventory': 'test_file_inventory', 'collision': 'test_collision_checking',
                   'write-set guard': 'test_write_set_guard'}
        helper_counts = {label: count(module) for label, module in helpers.items()}
        quoted = re.findall(r'(?:optional reading-cost helper|'
                            r'\[(link|inventory|collision|write-set guard) helper\]\([^)]*\)) '
                            r'passed (\w+) focused', text)
        self.assertEqual({label or 'reading-cost': number(n) for label, n in quoted}, helper_counts)
        # The four older helpers also quote the same checks on other Python
        # versions. The write-set guard quotes no such rerun.
        same = [number(n) for n in re.findall(r'The same (\w+) checks also passed', text)]
        self.assertEqual(same, [helper_counts[label] for label in
                                ('reading-cost', 'link', 'inventory', 'collision')])
        parity = {label: count('test_fallback_parity.' + name) for label, name in (
            ('reading-cost', 'TokenParity'), ('link', 'LinkParity'), ('inventory', 'InventoryParity'),
            ('collision', 'CollisionParity'))}
        quoted = dict(re.findall(r'The (reading-cost|link|inventory|collision) fallback passed (\d+) parity', text))
        collision_skips = number(re.search(r'collision fallback passed \d+ parity checks with all three '
                                           r'versions\. (\w+) more skip', text).group(1))
        quoted = {label: int(n) + (collision_skips if label == 'collision' else 0) for label, n in quoted.items()}
        self.assertEqual(quoted, parity)
        arguments = int(re.search(r'Command-line parsing passed (\d+) parity', text).group(1))
        self.assertEqual(arguments, count('test_fallback_parity.ArgumentParity'))
        totals = re.search(r'contains (\d+) Python helper checks and (\d+) Node\.js parity checks', text)
        self.assertEqual((int(totals.group(1)), int(totals.group(2))),
                         (sum(helper_counts.values()), count('test_fallback_parity')))
        suite_total = re.search(r'full repository suite contains (\d+) tests', text)
        self.assertEqual(int(suite_total.group(1)), count_all())

    def test_catalog_snapshot_hashes_match_bundle(self):
        snapshot = (ROOT / 'skills/galleon-catalog/reference/snapshot.md').read_text(encoding='utf-8')
        rows = re.findall(r'^\| ((?:reference|entries)/[^ |]+) \| ([0-9a-f]{64}) \|$', snapshot, re.M)
        self.assertEqual(len(rows), 9, 'snapshot must list method plus 8 entries')
        for name, expected in rows:
            data = (ROOT / 'skills/galleon-catalog' / name).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), expected, name)

    def test_catalog_entry_sample_paths_exist(self):
        missing = []
        for entry in sorted((ROOT / 'catalog/entries').rglob('*.md')):
            text = entry.read_text(encoding='utf-8')
            for sample in re.findall(r'catalog/samples/([A-Za-z0-9._-]+\.md)', text):
                if not (ROOT / 'catalog/samples' / sample).is_file():
                    missing.append(f'{entry.relative_to(ROOT)}: {sample}')
        self.assertEqual(missing, [])

    def test_router_skill_paths_exist(self):
        text = (ROOT / 'CONTEXT.md').read_text(encoding='utf-8')
        paths = re.findall(r'`(skills/[^`]+/SKILL\.md)`', text)
        self.assertEqual(len(paths), 4)
        for name in paths:
            self.assertTrue((ROOT / name).is_file(), name)

    def test_bundled_entries_match_source_entries(self):
        for bundled in sorted((ROOT / 'skills/galleon-catalog/entries').rglob('*.md')):
            source = ROOT / 'catalog/entries' / bundled.relative_to(ROOT / 'skills/galleon-catalog/entries')
            self.assertTrue(source.is_file(), str(source))
            self.assertEqual(bundled.read_bytes(), source.read_bytes(), str(bundled))

    def test_catalog_index_entry_paths_exist(self):
        text = (ROOT / 'catalog/INDEX.md').read_text(encoding='utf-8')
        paths = re.findall(r'`(entries/[^`]+\.md)`', text)
        self.assertEqual(len(paths), 8)
        for name in paths:
            self.assertTrue((ROOT / 'catalog' / name).is_file(), name)


if __name__ == '__main__':
    unittest.main()
