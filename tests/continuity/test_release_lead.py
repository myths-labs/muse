#!/usr/bin/env python3
"""Exercise a local relay over real daily CLI calls with synthetic identities."""
import importlib.util
import json
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('state_fixtures', Path(__file__).with_name('test_release_state.py'))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)


class LeadRelayTests(unittest.TestCase):
    def setUp(self):
        case = self.case = fixtures.ReleaseStateTests()
        case._testMethodName = self._testMethodName
        self.addCleanup(case.doCleanups)
        case.setUp()
        self.pointer = case.project / '.muse/lead-relay.json'

    def status(self):
        return self.case.cli('muse-cli.py', 'lead-status', '--workspace', str(self.case.project))

    def pin(self, version='absent', sha=None):
        c = self.case
        return c.cli('muse-cli.py', 'lead-pin', *c.identity_args(),
                     '--expected-pointer', version, '--expected-sha256', sha or fixtures.sha(c.checkpoint.read_bytes()))

    def test_actual_daily_save_claim_roundtrip(self):
        c = self.case
        self.assertEqual(c.accept(self.status())['status'], 'NO_RELAY')
        self.assertFalse(self.pointer.exists())
        self.assertEqual(c.accept(c.submit('save-daily', c.delta()))['status'], 'SAVED')
        first = c.accept(self.pin())
        self.assertEqual(first['status'], 'PINNED')
        self.assertEqual(first['command'], c.identity_command)
        self.assertEqual(first['checkpoint_path'], str(c.checkpoint))
        self.assertNotIn('session_id', self.pointer.read_text())
        self.assertNotIn(str(c.project), self.pointer.read_text())
        version = first['pointer']
        self.assertEqual(c.accept(self.pin(version))['status'], 'UNCHANGED')
        original_env = c.env.copy()
        for who in ('claude', 'codex'):
            before = self.pointer.read_bytes(), c.checkpoint.read_bytes()
            packet = c.accept(self.status())
            self.assertEqual(packet['status'], 'REVIEW_REQUIRED')
            self.assertEqual(before, (self.pointer.read_bytes(), c.checkpoint.read_bytes()))
            if who == 'claude':
                c.env.update(MUSE_RUNTIME_PLATFORM='claude', MUSE_RUNTIME_SESSION_ID='synthetic-claude',
                             MUSE_RUNTIME_WORKSPACE=str(c.project))
            else:
                c.env = dict(original_env, CODEX_THREAD_ID='synthetic-codex-2')
            self.assertIn('WRITER', self.pin(version).stderr)
            review = c.prepare()
            self.assertEqual(packet['sha256'], review['sha256'])
            request = dict(schema_version=1, command=packet['command'], workspace=packet['workspace'],
                           expected=c.expected(), source=dict(c.ref(c.source), coverage='partial'),
                           intent='continue_this_lane',
                           review=dict(checkpoint_sha256=packet['sha256'], git_sha256=review['git']['sha256'],
                                       source_tail='unknown', allowed_work='Only the test Lane',
                                       authorization_ref='Synthetic client switch'))
            self.assertEqual(c.accept(c.submit('claim-lane', request))['status'], 'WRITER_CLAIMED')
            self.assertEqual(c.accept(self.status())['status'], 'STALE_RELAY')
            self.assertEqual(before[0], self.pointer.read_bytes())
            self.assertIn('STALE_VERSION', self.pin(version, packet['sha256']).stderr)
            current = c.env
            c.env = original_env
            self.assertIn('WRITER', self.pin(version).stderr)
            c.env = current
            version = c.accept(self.pin(version))['pointer']
            self.assertEqual(c.accept(self.status())['status'], 'REVIEW_REQUIRED')
            self.assertIn('RELAY_CHANGED', self.pin(packet['pointer']).stderr)
        self.assertIn('Previously failing regression remains NOT PASS.', c.checkpoint.read_text())
        self.assertIn('Run the remaining regression.', c.checkpoint.read_text())

    def test_unsafe_pointers_and_symlinks(self):
        c = self.case
        c.accept(self.pin())
        initial = self.pointer.read_bytes()
        record = json.loads(initial)
        before = c.checkpoint.read_bytes()
        cases = [dict(workspace='../other'), dict(workspace='/tmp'), dict(extra=1), dict(version=True),
                 dict(resume='unrelated'), dict(resume='/resume strategy Lane ../X'), dict(checkpoint_sha256='wrong')]
        for update in cases:
            with self.subTest(update=update):
                self.pointer.write_text(json.dumps(dict(record, **update)))
                self.assertNotEqual(self.status().returncode, 0)
                self.assertNotEqual(self.pin().returncode, 0)
        self.pointer.write_text(initial.decode().replace('{', '{"version": 1,', 1))
        self.assertIn('DUPLICATE_JSON_KEY', self.status().stderr)
        other = c.root / 'real'
        self.pointer.rename(other)
        self.pointer.symlink_to(other)
        self.assertIn('UNSAFE_PATH', self.status().stderr)
        self.assertNotEqual(self.pin().returncode, 0)
        self.assertEqual(before, c.checkpoint.read_bytes())

    def test_old_sha_and_missing_identity(self):
        c = self.case
        self.assertIn('STALE_VERSION', self.pin(sha='0'*64).stderr)
        c.env.pop('CODEX_THREAD_ID')
        self.assertNotEqual(self.pin().returncode, 0)
        self.assertFalse(self.pointer.exists())


if __name__ == '__main__':
    unittest.main()
