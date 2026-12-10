"""Runs every check of this repository: frontmatter and links, then the guard tests.

Exit 0 only when both pass. Usage: python scripts/check.py
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STEPS = [
    ('validate', [sys.executable, os.path.join('scripts', 'validate.py')]),
    ('guard tests', [sys.executable, '-m', 'unittest', 'discover', '-s', os.path.join('hooks', 'tests')]),
]

failed = []
for name, command in STEPS:
    print(f'== {name}')
    if subprocess.run(command, cwd=ROOT).returncode != 0:
        failed.append(name)
print('All checks passed' if not failed else f'Failed: {", ".join(failed)}')
sys.exit(1 if failed else 0)
