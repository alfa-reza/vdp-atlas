#!/usr/bin/env python3
"""Allow only the one-time, content-preserving HackerOne naming migration in PRs.

Platform datasets are managed by Atlas CircleCI. The single exception is the
rename of ``hackerone-hosted`` to ``hackerone-platform`` (including the
``h1-hosted-*`` to ``h1-platform-*`` record IDs and scope keys), verified here
as a one-to-one, content-preserving transform of the primary dataset and its
scope sidecar. Any other platform JSON change is rejected.
"""
import json
import subprocess
import sys

PAIRS = {
    'data/platforms/hackerone-hosted.json': 'data/platforms/hackerone-platform.json',
    'data/platforms/scopes/hackerone-hosted.json': 'data/platforms/scopes/hackerone-platform.json',
}


def git(*args):
    return subprocess.check_output(['git', *args], text=True)


def load(rev, path):
    return json.loads(git('show', f'{rev}:{path}'))


def check_pair(old_path, new_path):
    try:
        old = load('HEAD^1', old_path)
        new = load('HEAD', new_path)
    except (subprocess.CalledProcessError, json.JSONDecodeError):
        return False
    if old.get('platform') != 'hackerone-hosted':
        return False
    old['platform'] = 'hackerone-platform'
    if 'programs' in old:
        for record in old['programs']:
            if record.get('platform') != 'hackerone-hosted' or not record.get('id', '').startswith('h1-hosted-'):
                return False
            record['platform'] = 'hackerone-platform'
            record['id'] = 'h1-platform-' + record['id'][len('h1-hosted-'):]
    if 'scopes' in old:
        scopes = {}
        for key, value in old['scopes'].items():
            if not key.startswith('h1-hosted-'):
                return False
            scopes['h1-platform-' + key[len('h1-hosted-'):]] = value
        if len(scopes) != len(old['scopes']):
            return False
        old['scopes'] = scopes
    return old == new


paths = git('diff', '--no-renames', '--name-only', 'HEAD^1', 'HEAD', '--', 'data/platforms/').splitlines()
for path in paths:
    if path == 'data/platforms/README.md':
        continue
    pair = next(((old, new) for old, new in PAIRS.items() if path in (old, new)), None)
    if pair is None or not set(pair).issubset(paths) or not check_pair(*pair):
        print('Platform datasets are managed by Atlas CircleCI; only the HackerOne naming migration is permitted:', path, file=sys.stderr)
        sys.exit(1)
