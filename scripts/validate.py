"""Validates the toolkit: frontmatter of skills, agents and rules, and every relative Markdown link.

Exit 0 when everything is valid, 1 with one line per problem otherwise.
Usage: python scripts/validate.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'.git', 'node_modules', '__pycache__', 'templates'}  # templates hold placeholder links on purpose
LINK = re.compile(r'\[[^\]]*\]\(([^)#\s]+)(#[^)]*)?\)')


def frontmatter(path):
    text = open(path, encoding='utf-8').read()
    match = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        if re.match(r'^[a-z_]+:', line):
            key, _, value = line.partition(':')
            fields[key.strip()] = value.strip()
    return fields


def main():
    problems = []

    def check(path, required, expected_name=None):
        fields = frontmatter(path)
        rel = os.path.relpath(path, ROOT)
        if fields is None:
            problems.append(f'{rel}: missing frontmatter')
            return
        for key in required:
            if key not in fields:
                problems.append(f'{rel}: missing "{key}"')
        if expected_name and fields.get('name') != expected_name:
            problems.append(f'{rel}: name "{fields.get("name")}" should be "{expected_name}"')
        if 'description' in fields and len(fields['description']) < 40:
            problems.append(f'{rel}: description too short to trigger reliably')

    for base in ('skills', os.path.join('.claude', 'skills')):
        folder = os.path.join(ROOT, base)
        for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            skill = os.path.join(folder, name, 'SKILL.md')
            if not os.path.isfile(skill):
                problems.append(f'{base}/{name}: missing SKILL.md')
            else:
                check(skill, ('name', 'description'), name)
    for name in sorted(os.listdir(os.path.join(ROOT, 'agents'))):
        check(os.path.join(ROOT, 'agents', name), ('name', 'description', 'tools'), name[:-3])
    for name in sorted(os.listdir(os.path.join(ROOT, 'rules'))):
        check(os.path.join(ROOT, 'rules', name), ('paths',))

    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in files:
            if not name.endswith('.md'):
                continue
            path = os.path.join(folder, name)
            text = re.sub(r'```.*?```', '', open(path, encoding='utf-8').read(), flags=re.S)
            for target, _ in LINK.findall(text):
                if re.match(r'^[a-z]+:', target):
                    continue
                if not os.path.exists(os.path.normpath(os.path.join(folder, target))):
                    problems.append(f'{os.path.relpath(path, ROOT)}: broken link {target}')

    for problem in problems:
        print(problem)
    print(f'{len(problems)} problems')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
