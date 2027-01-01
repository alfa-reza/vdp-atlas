#!/usr/bin/env bash
set -euo pipefail
workspace=$(realpath "${1:?workspace is required}")
out="$workspace/platforms"
mkdir "$out"
INTENTIONALLY_SKIPPED=""
if [ -z "${FIRECRAWL_API_KEY:-}" ]; then
  echo "WARNING: FIRECRAWL_API_KEY is unset; intentionally skipping secuna and redstorm (and bugbountych paid enrichment)."
  PLATFORMS="hackerone-hosted hackerone-external bugcrowd intigriti yeswehack immunefi bugbountych gobugfree whitehub bugbase hackenproof bugbop standoff365 issuehunt"
  INTENTIONALLY_SKIPPED="redstorm secuna"
else
  PLATFORMS="hackerone-hosted hackerone-external bugcrowd intigriti yeswehack immunefi bugbountych gobugfree whitehub bugbase hackenproof bugbop standoff365 issuehunt redstorm secuna"
fi
FAILED=""
for p in $PLATFORMS; do
  echo "[$(date -u +%H:%M:%S)] Scraping $p..."
  if ! bundle exec ruby bin/vdp-atlas-scraper --platform "$p" --out "$out"; then
    echo "WARNING: $p failed; existing data in vdp-atlas will be preserved."
    FAILED="$FAILED $p"
    rm -f "$out/$p.json" "$out/$p.meta.json" "$out/scopes/$p.json"
  fi
done
python3 - <<'PY' "$FAILED" "$INTENTIONALLY_SKIPPED" "$PLATFORMS" "$workspace"
import json, pathlib, sys
failed = sys.argv[1].split()
skipped = sys.argv[2].split()
expected = set(sys.argv[3].split())
workspace = pathlib.Path(sys.argv[4])
out_dir = workspace / "platforms"
from datetime import date, timedelta
started = date.fromisoformat((workspace / "scrape-date").read_text().strip())
valid_dates = {started.isoformat(), (started + timedelta(days=1)).isoformat()}
complete, partial = [], []
for mfile in sorted(out_dir.glob("*.meta.json")):
    meta = json.loads(mfile.read_text(encoding="utf-8"))
    name = meta.get("platform", mfile.stem.removesuffix(".meta"))
    if (meta.get("status") == "complete" and meta.get("synced_at") in valid_dates
            and name == mfile.name.removesuffix(".meta.json")
            and (out_dir / f"{name}.json").is_file()):
        complete.append(name)
    else:
        partial.append(name)
print(f"Scrape summary — complete ({len(complete)}): {', '.join(complete) or 'none'}")
print(f"Scrape summary — partial ({len(partial)}): {', '.join(partial) or 'none'}")
print(f"Scrape summary — intentionally skipped ({len(skipped)}): {', '.join(skipped) or 'none'}")
missing = expected - set(complete) - set(partial) - set(failed)
print(f"Scrape summary — missing ({len(missing)}): {', '.join(sorted(missing)) or 'none'}")
print(f"Scrape summary — failed ({len(failed)}): {', '.join(failed) or 'none'}")
# Weekly main publication requires a fresh, complete scrape of every platform.
# Daily staging may preserve incomplete or intentionally skipped data.
ready = bool(expected) and not (partial or skipped or failed or missing) and set(complete) == expected
(workspace / "scrape-status").write_text("complete\n" if ready else "incomplete\n")
if not complete and not partial:
    print("ERROR: zero valid datasets produced.", file=sys.stderr)
    sys.exit(1)
PY
