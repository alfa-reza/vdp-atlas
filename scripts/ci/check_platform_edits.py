#!/usr/bin/env python3
"""Allow only the one-time, content-preserving platform ID migration in PRs."""
import json
import subprocess
import sys

RENAMES = {'bugbase': ('bb-', 'bugbase-'), 'immunefi': ('im-', 'immunefi-'), 'redstorm': ('rs-', 'redstorm-')}


def git(*args):
    return subprocess.check_output(['git', *args], text=True)


def check(path):
    parts = path.split('/')
    name = parts[-1].removesuffix('.json')
    sidecar = len(parts) == 4 and parts[:3] == ['data', 'platforms', 'scopes']
    primary = len(parts) == 3 and parts[:2] == ['data', 'platforms']
    if not path.endswith('.json') or name not in RENAMES or not (primary or sidecar):
        return False
    try:
        old = json.loads(git('show', 'HEAD^1:' + path))
        new = json.loads(git('show', 'HEAD:' + path))
    except (subprocess.CalledProcessError, json.JSONDecodeError):
        return False
    before, after = RENAMES[name]
    if sidecar:
        original = old['scopes']
        if not all(k.startswith(before) for k in original):
            return False
        old['scopes'] = {after + k[len(before):]: v for k, v in original.items()}
    else:
        for record in old['programs']:
            if not record['id'].startswith(before):
                return False
            record['id'] = after + record['id'][len(before):]
    return old == new


paths = git('diff', '--no-renames', '--name-only', 'HEAD^1', 'HEAD', '--', 'data/platforms/').splitlines()
for path in paths:
    if path != 'data/platforms/README.md' and not check(path):
        print('Platform datasets are managed by Atlas CircleCI; only the ID migration is permitted:', path, file=sys.stderr)
        sys.exit(1)
