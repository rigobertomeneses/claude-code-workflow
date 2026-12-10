"""Installs the toolkit for one user or into one project. Dry run by default.

  python scripts/install.py --user                 skills and agents into ~/.claude
  python scripts/install.py --project <path>       skills, agents, rules, the guard hook and settings.json
                                                   into <path>/.claude (an existing settings.json is kept)
  add --apply to write; without it, only lists what would be copied. Existing files are never overwritten
  unless --force is given.
"""
import argparse
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def plan(target, project):
    items = []
    for name in os.listdir(os.path.join(ROOT, 'skills')):
        items.append((os.path.join(ROOT, 'skills', name), os.path.join(target, 'skills', name)))
    for name in os.listdir(os.path.join(ROOT, 'agents')):
        items.append((os.path.join(ROOT, 'agents', name), os.path.join(target, 'agents', name)))
    if project:
        for name in os.listdir(os.path.join(ROOT, 'rules')):
            items.append((os.path.join(ROOT, 'rules', name), os.path.join(target, 'rules', name)))
        items.append((os.path.join(ROOT, 'hooks', 'guard.py'), os.path.join(target, 'hooks', 'guard.py')))
        items.append((os.path.join(ROOT, 'templates', 'settings.json'), os.path.join(target, 'settings.json')))
    return items


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--user', action='store_true')
    group.add_argument('--project')
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--force', action='store_true')
    args = parser.parse_args()

    target = os.path.join(os.path.expanduser('~'), '.claude') if args.user else os.path.join(args.project, '.claude')
    for source, dest in plan(target, bool(args.project)):
        exists = os.path.exists(dest)
        action = 'skip (exists)' if exists and not args.force else ('overwrite' if exists else 'copy')
        print(f'{action:14} {os.path.relpath(source, ROOT)} -> {dest}')
        if not args.apply or action.startswith('skip'):
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.isdir(source):
            shutil.copytree(source, dest, dirs_exist_ok=True)
        else:
            shutil.copy2(source, dest)
    if not args.apply:
        print('Dry run. Add --apply to write.')


if __name__ == '__main__':
    main()
