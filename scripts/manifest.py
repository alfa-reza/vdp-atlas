#!/usr/bin/env python3
"""Generate the static dataset manifest; paths are relative to the repository root."""
from __future__ import annotations

import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from dataset import load_countries, load_do_not_test, load_platform_docs

# Prefixes are part of the public routing contract, not platform display names.
PLATFORM_PREFIXES = {
    'bugbase': 'bugbase-', 'bugbop': 'bugbop-', 'bugbountych': 'bbch-',
    'bugcrowd': 'bc-', 'gobugfree': 'gbf-', 'hackenproof': 'hp-',
    'hackerone-external': 'h1-ext-', 'hackerone-platform': 'h1-platform-',
    'immunefi': 'immunefi-', 'intigriti': 'ig-', 'issuehunt': 'issuehunt-',
    'redstorm': 'redstorm-', 'secuna': 'sec-', 'standoff365': 'standoff365-',
    'whitehub': 'wh-', 'yeswehack': 'ywh-',
}


def create_manifest(root: Path) -> dict:
    countries = load_countries(root)
    docs = load_platform_docs(root)
    prefixes = list(PLATFORM_PREFIXES.values())
    country_prefixes = [c['country_code'].lower() + '-' for c in countries]
    all_prefixes = prefixes + country_prefixes
    if any(a.startswith(b) for a in all_prefixes for b in all_prefixes if a != b) or len(all_prefixes) != len(set(all_prefixes)):
        raise ValueError('Ambiguous routing prefixes')
    if set(d['stem'] for d in docs) != set(PLATFORM_PREFIXES):
        raise ValueError('Platform list differs from routing prefix map')
    known = {c['country_code'].lower() for c in countries}
    extra = {p.stem for p in (root / 'data' / 'independent').glob('*.json')} - known
    if extra:
        raise ValueError(f'Unknown country shards: {sorted(extra)}')
    ids = set()
    records = []
    country_rows = []
    for country in countries:
        code = country['country_code']
        path = f'data/independent/{code.lower()}.json'
        file = root / path
        entries = json.loads(file.read_text(encoding='utf-8')) if file.exists() else []
        for record in entries:
            if record['country_code'] != code or not record['id'].startswith(code.lower() + '-') or record['id'] in ids:
                raise ValueError(f'Invalid or duplicate ID in {path}: {record["id"]}')
            ids.add(record['id'])
            records.append(('independent', record))
        country_rows.append({**country, 'count': len(entries), 'path': path if file.is_file() else None})
    platform_rows = []
    for doc in docs:
        stem = doc['stem']
        prefix = PLATFORM_PREFIXES[stem]
        for record in doc['entries']:
            if not record['id'].startswith(prefix) or record['id'] in ids:
                raise ValueError(f'Invalid or duplicate ID in {stem}: {record["id"]}')
            ids.add(record['id'])
            records.append((doc['kind'], record))
        platform_rows.append({'id': stem, 'source_kind': doc['kind'], 'id_prefix': prefix,
                              'count': len(doc['entries']), 'synced_at': doc['synced_at'] or None,
                              'path': f'data/platforms/{stem}.json',
                              'scope_path': f'data/platforms/scopes/{stem}.json' if doc['has_scopes'] else None})
    def counts(values):
        return dict(sorted(Counter(values).items()))
    def value(record, key):
        return str(record.get(key) or 'unknown')
    return {
        'schema_version': 2,
        'platforms': platform_rows,
        'countries': country_rows,
        'stats': {
            'total_programs': len(records),
            'do_not_test_total': len(load_do_not_test(root)),
            'by_source_kind': counts(kind for kind, _ in records),
            'by_platform': {d['stem']: len(d['entries']) for d in docs},
            'by_country': counts(value(p, 'country_code') for _, p in records),
            'by_category': counts(value(p, 'category') if k == 'independent' else value(p, 'org_type') for k, p in records),
            'by_program_type': counts(value(p, 'program_type') if k == 'independent' else k for k, p in records),
            'by_reward': counts(value(p, 'reward') if k == 'independent' else ('bounty' if p.get('offers_bounties') is True else 'none' if p.get('offers_bounties') is False else 'unknown') for k, p in records),
            'by_safe_harbor': counts(value(p, 'safe_harbor') for _, p in records),
        },
    }


def write_manifest(root: Path) -> None:
    path = root / 'data' / 'manifest.json'
    manifest = create_manifest(root)
    if path.exists():
        previous = json.loads(path.read_text(encoding='utf-8'))
        old_time = previous.pop('generated_at', None)
        if previous == manifest and old_time:
            manifest['generated_at'] = old_time
    if 'generated_at' not in manifest:
        manifest['generated_at'] = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
    path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
