#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 scripts/validate.py data
python3 scripts/i18n_sync.py --lang all --check --github-summary
python3 scripts/validate_platforms.py data
python3 -m unittest scripts/test_validate.py scripts/test_validate_platforms.py scripts/test_i18n.py scripts/test_render.py -v
python3 scripts/build.py .
python3 -m unittest scripts/test_manifest.py -v
python3 scripts/smoke_exports.py "$tmp/dist"
python3 scripts/export.py --source hosted --format json,sqlite,domains --out "$tmp/dist-hosted"
python3 - "$tmp/dist-hosted" <<'PY'
import json, pathlib, sqlite3, sys
out = pathlib.Path(sys.argv[1])
payload = json.loads((out / "vdp-atlas.hosted.json").read_text(encoding="utf-8"))
types = {p["program_type"] for p in payload["programs"]}
conn = sqlite3.connect(out / "vdp-atlas.hosted.sqlite")
active = conn.execute("SELECT COUNT(*) FROM v_active_programs").fetchone()[0]
conn.close()
domains = (out / "domains.hosted.txt").read_text(encoding="utf-8").split()
failures = []
if types != {"platform_hosted"}:
    failures.append(f"hosted program_type(s) {types} != platform_hosted")
if active != 0:
    failures.append(f"v_active_programs for hosted export = {active}, expected 0")
if domains:
    failures.append(f"domains.hosted.txt not empty ({len(domains)} entries)")
if any(p.get("safe_harbor") == "explicit" for p in payload["programs"]):
    failures.append("hosted listing upgraded to explicit safe harbor")
print(f"hosted total={payload['meta']['total_programs']} types={types} active_view={active} domains={len(domains)}")
if failures:
    print("HOSTED SMOKE TEST FAILED:", failures)
    sys.exit(1)
print("Hosted smoke test OK.")
PY
