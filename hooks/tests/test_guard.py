import json
import os
import subprocess
import sys
import tempfile
import unittest

GUARD = os.path.join(os.path.dirname(__file__), '..', 'guard.py')


def run(tool, cwd=None, **tool_input):
    payload = {'tool_name': tool, 'tool_input': tool_input, 'cwd': cwd or tempfile.gettempdir()}
    out = subprocess.run([sys.executable, GUARD], input=json.dumps(payload), capture_output=True, text=True)
    if not out.stdout.strip():
        return 'allow'
    return json.loads(out.stdout)['hookSpecificOutput']['permissionDecision']


class GitPush(unittest.TestCase):
    def test_force_push_to_main_is_denied(self):
        self.assertEqual(run('Bash', command='git push --force origin main'), 'deny')

    def test_force_push_without_branch_is_denied(self):
        self.assertEqual(run('Bash', command='git push -f'), 'deny')

    def test_plus_refspec_is_denied(self):
        self.assertEqual(run('Bash', command='git push origin +main'), 'deny')

    def test_force_push_to_feature_branch_asks(self):
        self.assertEqual(run('Bash', command='git push --force origin feature/login'), 'ask')

    def test_force_with_lease_asks(self):
        self.assertEqual(run('Bash', command='git push --force-with-lease origin feature/x'), 'ask')

    def test_normal_push_passes(self):
        self.assertEqual(run('Bash', command='git push origin main'), 'allow')


class GitAdd(unittest.TestCase):
    def test_env_file_is_denied(self):
        self.assertEqual(run('Bash', command='git add .env'), 'deny')

    def test_private_key_is_denied(self):
        self.assertEqual(run('Bash', command='git add certs/server.pem'), 'deny')

    def test_force_add_asks(self):
        self.assertEqual(run('Bash', command='git add -f build/output.log'), 'ask')

    def test_env_example_passes(self):
        self.assertEqual(run('Bash', command='git add .env.example'), 'allow')

    def test_regular_add_passes(self):
        self.assertEqual(run('Bash', command='git add src/app.ts && git commit -m "feat: x"'), 'allow')


class Secrets(unittest.TestCase):
    def test_read_tool_on_env_is_denied(self):
        self.assertEqual(run('Read', file_path='/repo/api/.env'), 'deny')

    def test_cat_env_is_denied(self):
        self.assertEqual(run('Bash', command='cat .env.production'), 'deny')

    def test_read_regular_file_passes(self):
        self.assertEqual(run('Read', file_path='/repo/api/app/Models/User.php'), 'allow')


class RecursiveDelete(unittest.TestCase):
    def test_root_is_denied(self):
        self.assertEqual(run('Bash', command='rm -rf /'), 'deny')

    def test_outside_project_is_denied(self):
        with tempfile.TemporaryDirectory() as project:
            self.assertEqual(run('Bash', cwd=project, command='rm -rf ../other-project'), 'deny')

    def test_inside_project_passes(self):
        with tempfile.TemporaryDirectory() as project:
            self.assertEqual(run('Bash', cwd=project, command='rm -rf node_modules dist'), 'allow')


class IrreversibleCommands(unittest.TestCase):
    def test_production_deploy_asks(self):
        self.assertEqual(run('Bash', command='vercel deploy --prod'), 'ask')

    def test_destructive_migration_asks(self):
        self.assertEqual(run('Bash', command='php artisan migrate:fresh --seed'), 'ask')

    def test_package_publish_asks(self):
        self.assertEqual(run('Bash', command='npm publish --access public'), 'ask')

    def test_regular_migration_passes(self):
        self.assertEqual(run('Bash', command='php artisan migrate'), 'allow')


class FailOpen(unittest.TestCase):
    def test_invalid_payload_passes(self):
        out = subprocess.run([sys.executable, GUARD], input='not json', capture_output=True, text=True)
        self.assertEqual((out.returncode, out.stdout), (0, ''))


if __name__ == '__main__':
    unittest.main()
