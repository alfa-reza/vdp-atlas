#!/usr/bin/env bash
set -euo pipefail
mkdir -p /tmp/platforms-out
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
  if ! bundle exec ruby bin/vdp-atlas-scraper --platform "$p" --out /tmp/platforms-out; then
    echo "WARNING: $p failed; existing data in vdp-atlas will be preserved."
    FAILED="$FAILED $p"
    rm -f "/tmp/platforms-out/$p.json" "/tmp/platforms-out/$p.meta.json" "/tmp/platforms-out/scopes/$p.json"
  fi
done
python3 - <<'PY' "$FAILED" "$INTENTIONALLY_SKIPPED"
import json, pathlib, sys
failed = sys.argv[1].split()
skipped = sys.argv[2].split()
out_dir = pathlib.Path("/tmp/platforms-out")
complete, partial = [], []
for mfile in sorted(out_dir.glob("*.meta.json")):
    meta = json.loads(mfile.read_text(encoding="utf-8"))
    name = meta.get("platform", mfile.stem.removesuffix(".meta"))
    if meta.get("status") == "complete":
        complete.append(name)
    else:
        partial.append(name)
print(f"Scrape summary — complete ({len(complete)}): {', '.join(complete) or 'none'}")
print(f"Scrape summary — partial ({len(partial)}): {', '.join(partial) or 'none'}")
print(f"Scrape summary — intentionally skipped ({len(skipped)}): {', '.join(skipped) or 'none'}")
print(f"Scrape summary — failed ({len(failed)}): {', '.join(failed) or 'none'}")
if not complete and not partial:
    print("ERROR: zero valid datasets produced.", file=sys.stderr)
    sys.exit(1)
PY
