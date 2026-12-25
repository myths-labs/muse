"""Exercise the installed account relay entry points without a model or account."""
import json
import os
from pathlib import Path
import runpy
import shlex
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[2]
FORMS = ('save', '总管', 'status')
WORKFLOW = '.agent/workflows/handoff.md'


class HandoffCliTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='handoff installation ')
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.project = self.base / 'new project with spaces'
        # Use the test interpreter for both shell launchers, including paths with spaces.
        python = self.base / 'test python'
        python.write_text('#!/bin/sh\nexec ' + shlex.quote(sys.executable) + ' -IB "$@"\n', encoding='utf-8')
        python.chmod(0o700)
        self.env = {'HOME': str(self.base), 'PATH': os.defpath, 'TMPDIR': str(self.base),
                    'MUSE_PYTHON': str(python), 'LC_ALL': 'C'}

    def call(self, *args, expected=0):
        result = subprocess.run(args, env=self.env, cwd=str(self.base), stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, encoding='utf-8', timeout=60)
        self.assertEqual(result.returncode, expected, (result.stderr or result.stdout)[-1000:])
        return result

    def install(self, client):
        self.call('bash', str(REPO / 'scripts/install.sh'), '--tool', client, '--target', str(self.project))
        discovery = '.agents' if client == 'codex' else '.claude'
        prefix = self.project / discovery / 'skills/muse-commands'
        self.assertEqual(prefix.resolve(), self.project / '.agent/skills/muse-commands')
        self.assertTrue((prefix / 'SKILL.md').is_file())
        self.helper = str(prefix / 'scripts/muse-doctor.sh')
        self.assertEqual((self.project / WORKFLOW).read_bytes(), (REPO / 'workflows/handoff.md').read_bytes())

    def test_codex_fresh(self):
        self.check_fresh('codex', 'AGENTS.md')

    def test_claude_fresh(self):
        self.check_fresh('claude', 'CLAUDE.md')

    def test_client_without_slash_router(self):
        self.install('codex')
        for arg in FORMS:
            fallback = self.call('bash', self.helper, 'parse', 'MUSE handoff ' + arg, self.project)
            native = self.call('bash', self.helper, 'parse', '/handoff ' + arg, self.project)
            self.assertEqual(fallback.stdout, native.stdout)
        for value in ('MUSE handoffs save', 'MUSE /handoff 总管', 'x MUSE handoff save'):
            self.call('bash', self.helper, 'parse', value, self.project, expected=2)

    def check_fresh(self, client, entry_name):
        self.assertFalse(self.project.exists())
        self.install(client)
        workspace = str(self.project)
        entry = (self.project / entry_name).read_text(encoding='utf-8')
        self.assertFalse((self.project / '.muse/orchestration.json').exists())
        for arg in FORMS + ('orchestrator', 'build-2'):
            command = '/handoff ' + arg
            with self.subTest(client=client, command=command):
                expected = str(self.project / WORKFLOW)
                route = self.call('bash', self.helper, 'resolve', command, workspace)
                self.assertEqual(route.stdout.strip(), expected)
                parsed = self.call('bash', self.helper, 'parse', command, workspace)
                fields = dict(row.split('\t', 1) for row in parsed.stdout.splitlines())
                self.assertEqual(fields['COMMAND'], 'handoff')
                self.assertEqual(shlex.split(fields['ARGUMENTS']), [arg])
                self.assertEqual(fields['WORKFLOW'], expected)
                if arg in FORMS:
                    self.assertIn(command, entry)
        self.assertIn(WORKFLOW, entry)
        self.assertIn('MUSE handoff 总管', entry)
        self.assertIn('muse-orchestration/SKILL.md', entry)
        self.assertFalse((self.project / '.muse/orchestration.json').exists())
        self.assertFalse((self.project / 'memory/lanes').exists())
        for invalid in ('/handoffs save', '/handoff/save', '/handoff "unterminated'):
            with self.subTest(invalid=invalid):
                proc = self.call('bash', self.helper, 'resolve', invalid, workspace, expected=2)
                self.assertEqual(proc.stdout, '')
                self.assertIn('MUSE_ERROR', proc.stderr)

    def test_doctor_requires_shared_workflow_and_lists_relay(self):
        self.install('codex')
        workspace = str(self.project)
        for check in ('doctor', 'smoke'):
            proc = self.call('bash', self.helper, check, workspace)
            report = json.loads(proc.stdout)
            self.assertEqual(report['status'], 'PASS')
            self.assertEqual(report['missing'], [])
        proc = self.call('bash', self.helper, 'list', '--workspace', workspace)
        routes = dict(row.split('\t', 1) for row in proc.stdout.splitlines())
        workflow = self.project / WORKFLOW
        self.assertEqual(routes['/handoff'], str(workflow))
        self.assertTrue(all(Path(route).is_file() for route in routes.values()))
        # A real missing core workflow must still fail every preflight.
        workflow.rename(workflow.with_suffix('.missing'))
        for check in ('doctor', 'smoke'):
            proc = self.call('bash', self.helper, check, workspace, expected=1)
            report = json.loads(proc.stdout)
            self.assertEqual(report['status'], 'FAIL')
            self.assertEqual(report['missing'], [str(workflow)])
        for action in ('resolve', 'parse'):
            proc = self.call('bash', self.helper, action, '/handoff save', workspace, expected=2)
            self.assertIn('WORKFLOW_MISSING: handoff', proc.stderr)
        proc = self.call('bash', self.helper, 'list', '--workspace', workspace, expected=2)
        self.assertIn('WORKFLOW_MISSING: handoff', proc.stderr)

    def test_existing_project_migration_remains_discoverable(self):
        self.install('claude')
        workspace = str(self.project)
        cli = Path(self.helper).with_name('muse-cli.py')
        migration = runpy.run_path(str(cli))['PROJECT_MIGRATION']
        command = '/' + migration
        workflow = self.project / '.agent/workflows' / (migration + '.md')
        self.assertFalse(workflow.exists())
        self.call('bash', self.helper, 'resolve', command, workspace, expected=2)
        workflow.write_text('Project-specific migration.\n', encoding='utf-8')
        self.install('codex')
        listed = self.call('bash', self.helper, 'list', '--workspace', workspace)
        self.assertIn(command + '\t' + str(workflow), listed.stdout.splitlines())
        resolved = self.call('bash', self.helper, 'resolve', command, workspace)
        self.assertEqual(resolved.stdout.strip(), str(workflow))
        workflow.rename(workflow.with_suffix('.saved'))
        workflow.mkdir()
        report = self.call('bash', self.helper, 'doctor', workspace, expected=1)
        self.assertEqual(json.loads(report.stdout)['missing'], [str(workflow)])

    def test_install_both_ways_preserves_project_policies_and_user_command(self):
        for first, second in (('codex', 'claude'), ('claude', 'codex')):
            with self.subTest(first=first):
                self.project = self.base / ('shared project ' + first)
                user_command = self.project / '.claude/commands/handoff.md'
                user_command.parent.mkdir(parents=True)
                user_command.write_bytes(b'Local handoff instructions.\n')
                config = self.project / '.muse/orchestration.json'
                config.parent.mkdir()
                config.write_bytes(b'{"orchestrator":"review","lanes":[]}\n')
                policies = [self.project / name for name in ('AGENTS.md', 'CLAUDE.md')]
                for policy in policies:
                    policy.write_bytes(b'Local policy.\n')
                for provider in (first, second, first, second):
                    self.install(provider)
                    self.assertEqual(user_command.read_bytes(), b'Local handoff instructions.\n')
                    self.assertEqual(config.read_bytes(), b'{"orchestrator":"review","lanes":[]}\n')
                    for policy in policies:
                        self.assertTrue(policy.read_bytes().startswith(b'Local policy.\n'))
                for policy in policies:
                    self.assertEqual(policy.read_text(encoding='utf-8').count('/handoff status'), 1)
                for client in ('.agents', '.claude'):
                    helper = self.project / client / 'skills/muse-commands/scripts/muse-doctor.sh'
                    proc = self.call('bash', str(helper), 'resolve', '/handoff review', str(self.project))
                    self.assertEqual(proc.stdout.strip(), str(self.project / WORKFLOW))

    def test_claude_command_description_and_argument_forwarding(self):
        self.install('claude')
        names = {'handoff': 'handoff', 'away': 'away', '托': 'away', 'back': 'back', '回': 'back'}
        for name, workflow in names.items():
            with self.subTest(command=name):
                command = self.project / ('.claude/commands/' + name + '.md')
                text = command.read_text(encoding='utf-8')
                start, header, body = text.split('---\n', 2)
                self.assertEqual(start, '')
                self.assertIn('Execute MUSE /' + workflow + ' $ARGUMENTS', body)
                self.assertIn('.agent/workflows/' + workflow + '.md', body)
                # A single YAML scalar. Unquoted ': ' inside a description breaks the header.
                key, value = header.strip().split(': ', 1)
                self.assertEqual(key, 'description')
                if value.startswith('"'):
                    value = json.loads(value)
                else:
                    self.assertNotIn(': ', value)
                self.assertIsInstance(value, str)
                self.assertTrue(value.startswith('MUSE '))
                if name == 'handoff':
                    self.assertIn('MUSE account relay', value)
                    self.assertIn('总管', value)
                    self.assertIn('.agent/skills/muse-commands/SKILL.md', body)
                    self.assertIn('read-only', body)
                    self.assertNotIn('Lanes come from', body)
                    self.assertTrue((self.project / '.agent/skills/muse-commands/SKILL.md').is_file())


if __name__ == '__main__':
    unittest.main()
