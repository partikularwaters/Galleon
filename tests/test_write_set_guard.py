"""Planted-failure checks for the write-set guard, without external packages."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/galleon-scaffold/scripts/check_write_set.py'


class WriteSetGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve() / 'project'
        self.root.mkdir()
        self.evidence = self.root / '.galleon/evidence/galleon-scaffold'
        self.evidence.mkdir(parents=True)
        self.record_path = self.evidence / 'write-set.json'

    def tool(self, *args):
        command = [sys.executable, '-B', str(SCRIPT), '--json'] + list(args)
        return subprocess.run(command, capture_output=True,
                              env=dict(os.environ, PYTHONIOENCODING='cp1252:strict'), timeout=15)

    def report(self, run, code):
        self.assertEqual(run.returncode, code, run.stdout + run.stderr)
        self.assertEqual(run.stderr, b'')
        self.assertTrue(run.stdout.isascii())
        result = json.loads(run.stdout)
        self.assertNotIn(str(self.root), json.dumps(result))
        return result

    def record(self, *allow):
        run = self.tool('record', '--root', str(self.root), '--out', str(self.record_path),
                        *[item for path in allow for item in ('--allow', path)])
        return self.report(run, 0)

    def check(self, code):
        run = self.tool('check', '--root', str(self.root), '--record', str(self.record_path))
        return self.report(run, code)

    def test_inside_set_addition_and_modification_pass(self):
        (self.root / 'plan.md').write_bytes(b'before')
        self.record('plan.md', 'new.md', '.galleon/evidence/galleon-scaffold/')
        (self.root / 'plan.md').write_bytes(b'after')
        (self.root / 'new.md').write_bytes(b'created')
        result = self.check(0)
        self.assertTrue(result['complete'])
        self.assertEqual(result['changed_outside'], [])
        self.assertEqual({item['path'] for item in result['changed_inside']},
                         {'plan.md', 'new.md'})

    def test_outside_set_addition_is_caught_and_named(self):
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        (self.root / 'approved.md').write_bytes(b'ok')
        (self.root / 'sneaky.md').write_bytes(b'outside')
        result = self.check(1)
        self.assertTrue(result['complete'])
        self.assertEqual(result['changed_outside'],
                         [{'path': 'sneaky.md', 'change': 'added'}])

    def test_outside_set_modification_and_deletion_are_caught(self):
        (self.root / 'keep.md').write_bytes(b'original')
        (self.root / 'gone.md').write_bytes(b'here')
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        (self.root / 'keep.md').write_bytes(b'tampered')
        (self.root / 'gone.md').unlink()
        result = self.check(1)
        self.assertEqual({(item['path'], item['change']) for item in result['changed_outside']},
                         {('keep.md', 'modified'), ('gone.md', 'deleted')})

    def test_pre_existing_dirt_is_baselined_not_counted(self):
        # Dirt that predates the record: an untracked file and a modified
        # tracked-looking file. Unchanged, neither counts. Changed, the
        # outside path fails.
        (self.root / 'dirty.md').write_bytes(b'pre-existing')
        (self.root / 'untracked.log').write_bytes(b'pre-existing')
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        result = self.check(0)
        self.assertEqual(result['changed_inside'], [])
        self.assertEqual(result['changed_outside'], [])
        (self.root / 'dirty.md').write_bytes(b'changed during work')
        result = self.check(1)
        self.assertEqual(result['changed_outside'],
                         [{'path': 'dirty.md', 'change': 'modified'}])

    def test_ignored_and_untracked_paths_are_seen(self):
        (self.root / '.gitignore').write_bytes(b'build/\n')
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        (self.root / 'build').mkdir()
        (self.root / 'build/out.bin').write_bytes(b'ignored but real')
        result = self.check(1)
        self.assertEqual({item['path'] for item in result['changed_outside']},
                         {'build', 'build/out.bin'})

    def test_malformed_record_fails_closed(self):
        (self.root / 'seed.md').write_bytes(b'seed')
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        good = self.record_path.read_bytes()
        for broken in (b'not json', b'{}', b'{"method": "write-set-guard-v1"}',
                       good.replace(b'"approved.md"', b'"../escape.md"'),
                       good.replace(b'"file"', b'"bogus"', 1) if b'"file"' in good else b'[]'):
            with self.subTest(broken=broken[:40]):
                self.record_path.write_bytes(broken)
                result = self.check(2)
                self.assertFalse(result['complete'])
                self.assertTrue(result['errors'])
        self.record_path.write_bytes(good)
        self.assertTrue(self.check(0)['complete'])

    def test_record_refuses_overwrite_and_invalid_approved_paths(self):
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        run = self.tool('record', '--root', str(self.root), '--out', str(self.record_path),
                        '--allow', 'approved.md')
        self.assertFalse(self.report(run, 2)['complete'])
        other = self.evidence / 'other.json'
        for bad in ('../escape.md', '/absolute.md', '.git/config', 'a//b.md', 'a\\b.md'):
            with self.subTest(bad=bad):
                run = self.tool('record', '--root', str(self.root), '--out', str(other),
                                '--allow', bad)
                self.assertFalse(self.report(run, 2)['complete'])
                self.assertFalse(other.exists())

    def test_git_directory_churn_is_excluded(self):
        git = self.root / '.git'
        git.mkdir()
        (git / 'HEAD').write_bytes(b'ref: refs/heads/main\n')
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        (git / 'HEAD').write_bytes(b'ref: refs/heads/other\n')
        (git / 'index').write_bytes(b'churn')
        result = self.check(0)
        self.assertEqual(result['changed_outside'], [])

    def test_symlink_target_change_is_caught_without_following(self):
        (self.root / 'target-a.md').write_bytes(b'a')
        (self.root / 'target-b.md').write_bytes(b'b')
        try:
            (self.root / 'link.md').symlink_to('target-a.md')
        except (OSError, NotImplementedError):
            self.skipTest('symlink creation unavailable')
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        (self.root / 'link.md').unlink()
        (self.root / 'link.md').symlink_to('target-b.md')
        result = self.check(1)
        self.assertEqual(result['changed_outside'],
                         [{'path': 'link.md', 'change': 'modified'}])

    def test_symlink_inside_approved_subtree_pointing_outside_fails(self):
        outside_dir = Path(self.temp.name).resolve() / 'outside'
        outside_dir.mkdir()
        link = self.evidence / 'escape'
        try:
            link.symlink_to(outside_dir, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest('symlink creation unavailable')
        # The escape link predates the record and sits inside the approved
        # evidence subtree. Unchanged, the link still fails: writes through
        # the link would land outside the inventory.
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        result = self.check(1)
        self.assertEqual(result['changed_inside'], [])
        self.assertEqual(result['changed_outside'],
                         [{'path': '.galleon/evidence/galleon-scaffold/escape',
                           'change': 'symlink-escape',
                           'reason': 'symlink target resolves outside the root'}])
        # Removing the link is an inside change. Planting the link again
        # after the record fails the same way.
        link.unlink()
        self.assertEqual(self.check(0)['changed_outside'], [])
        link.symlink_to(outside_dir, target_is_directory=True)
        result = self.check(1)
        self.assertEqual([item['path'] for item in result['changed_outside']],
                         ['.galleon/evidence/galleon-scaffold/escape'])

    def test_fresh_root_record_creates_only_approved_parents(self):
        # A missing ancestor outside the approved set is never created to
        # make the record run.
        refused = Path(self.temp.name).resolve() / 'refused'
        refused.mkdir()
        run = self.tool('record', '--root', str(refused),
                        '--out', str(refused / '.galleon/evidence/galleon-scaffold/write-set.json'),
                        '--allow', 'approved.md',
                        '--allow', '.galleon/evidence/galleon-scaffold/')
        self.assertFalse(self.report(run, 2)['complete'])
        self.assertFalse((refused / '.galleon').exists())
        # Fresh project sequence: the plan approves each evidence parent
        # exact and the evidence home as a subtree, the record creates the
        # approved parents, and the baseline includes the parents empty.
        fresh = Path(self.temp.name).resolve() / 'fresh'
        fresh.mkdir()
        record_path = fresh / '.galleon/evidence/galleon-scaffold/write-set.json'
        run = self.tool('record', '--root', str(fresh), '--out', str(record_path),
                        '--allow', '.galleon', '--allow', '.galleon/evidence',
                        '--allow', '.galleon/evidence/galleon-scaffold/',
                        '--allow', 'approved.md', '--allow', '.galleon/probe.tmp')
        self.assertTrue(self.report(run, 0)['complete'])
        baseline = json.loads(record_path.read_text(encoding='utf-8'))['baseline']
        for parent in ('.galleon', '.galleon/evidence',
                       '.galleon/evidence/galleon-scaffold'):
            self.assertEqual(baseline[parent], {'kind': 'directory'})
        (fresh / '.galleon/probe.tmp').write_bytes(b'probe')
        (fresh / '.galleon/probe.tmp').unlink()
        (fresh / 'approved.md').write_bytes(b'ok')
        (fresh / '.galleon/evidence/galleon-scaffold/check.json').write_bytes(b'{}')
        run = self.tool('check', '--root', str(fresh), '--record', str(record_path))
        result = self.report(run, 0)
        self.assertEqual(result['changed_outside'], [])
        (fresh / 'sneaky.md').write_bytes(b'outside')
        run = self.tool('check', '--root', str(fresh), '--record', str(record_path))
        self.assertEqual(self.report(run, 1)['changed_outside'],
                         [{'path': 'sneaky.md', 'change': 'added'}])

    def test_text_output_names_outside_paths_loudly(self):
        self.record('approved.md', '.galleon/evidence/galleon-scaffold/')
        (self.root / 'outside.md').write_bytes(b'x')
        run = subprocess.run([sys.executable, '-B', str(SCRIPT), 'check', '--root',
                              str(self.root), '--record', str(self.record_path)],
                             capture_output=True, timeout=15)
        self.assertEqual(run.returncode, 1)
        self.assertIn(b'FAIL', run.stdout)
        self.assertIn(b'outside.md', run.stdout)
        self.assertNotIn(b'PASS', run.stdout)


if __name__ == '__main__':
    unittest.main()
