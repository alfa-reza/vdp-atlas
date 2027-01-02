#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 scripts/validate.py data
python3 scripts/validate_platforms.py data
python3 -m unittest scripts/test_validate.py scripts/test_validate_platforms.py scripts/test_render.py -v
python3 scripts/build.py .
python3 -m unittest scripts/test_manifest.py -v
python3 scripts/smoke_exports.py "$tmp/dist"
python3 scripts/export.py --source platform --format json,sqlite,domains --out "$tmp/dist-platform"
python3 - "$tmp/dist-platform" <<'PY'
import json, pathlib, sqlite3, sys
out = pathlib.Path(sys.argv[1])
payload = json.loads((out / "vdp-atlas.platform.json").read_text(encoding="utf-8"))
types = {p["program_type"] for p in payload["programs"]}
conn = sqlite3.connect(out / "vdp-atlas.platform.sqlite")
active = conn.execute("SELECT COUNT(*) FROM v_active_programs").fetchone()[0]
conn.close()
domains = (out / "domains.platform.txt").read_text(encoding="utf-8").split()
failures = []
if types != {"platform_program"}:
    failures.append(f"platform program_type(s) {types} != platform_program")
if active != 0:
    failures.append(f"v_active_programs for platform export = {active}, expected 0")
if domains:
    failures.append(f"domains.platform.txt not empty ({len(domains)} entries)")
if any(p.get("safe_harbor") == "explicit" for p in payload["programs"]):
    failures.append("platform listing upgraded to explicit safe harbor")
print(f"platform total={payload['meta']['total_programs']} types={types} active_view={active} domains={len(domains)}")
if failures:
    print("PLATFORM SMOKE TEST FAILED:", failures)
    sys.exit(1)
print("Platform smoke test OK.")
PY
