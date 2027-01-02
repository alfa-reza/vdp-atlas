#!/usr/bin/env bash
set -euo pipefail
workspace=$(realpath "${1:?workspace is required}")
out="$workspace/platforms"
mkdir "$out"
INTENTIONALLY_SKIPPED=""
if [ -z "${FIRECRAWL_API_KEY:-}" ]; then
  echo "WARNING: FIRECRAWL_API_KEY is unset; intentionally skipping secuna and redstorm (and bugbountych paid enrichment)."
  PLATFORMS="hackerone-platform hackerone-external bugcrowd intigriti yeswehack immunefi bugbountych gobugfree whitehub bugbase hackenproof bugbop standoff365 issuehunt"
  INTENTIONALLY_SKIPPED="redstorm secuna"
else
  PLATFORMS="hackerone-platform hackerone-external bugcrowd intigriti yeswehack immunefi bugbountych gobugfree whitehub bugbase hackenproof bugbop standoff365 issuehunt redstorm secuna"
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
complete, partial, missing, rejected = [], [], [], []
def discard(name):
    for path in (out_dir / f"{name}.json", out_dir / f"{name}.meta.json",
                 out_dir / "scopes" / f"{name}.json"):
        path.unlink(missing_ok=True)

for name in sorted(expected - set(failed)):
    mfile = out_dir / f"{name}.meta.json"
    if not mfile.is_file() or not (out_dir / f"{name}.json").is_file():
        missing.append(name)
        discard(name)
        continue
    try:
        meta = json.loads(mfile.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        meta = None
    # Never apply an old or unidentifiable candidate as today's result.
    if (not isinstance(meta, dict) or meta.get("platform") != name
            or meta.get("status") not in ("complete", "partial")
            or not isinstance(meta.get("synced_at"), str)
            or meta["synced_at"] not in valid_dates):
        rejected.append(name)
        discard(name)
        continue
    (complete if meta["status"] == "complete" else partial).append(name)

groups = (
    ("complete", complete), ("partial", partial),
    ("intentionally skipped", skipped), ("missing", missing),
    ("failed", failed), ("rejected (invalid or stale metadata)", rejected),
)
report = "\n".join(
    f"Scrape summary — {label} ({len(names)}): {', '.join(names) or 'none'}"
    for label, names in groups
)
print(report)
(workspace / "scrape-report").write_text(report + "\n", encoding="utf-8")
# Record degraded results without blocking other platforms. The sync adapter
# still validates each candidate and the whole dataset must pass validation.
ready = bool(expected) and not (partial or skipped or failed or missing or rejected) and set(complete) == expected
(workspace / "scrape-status").write_text("complete\n" if ready else "incomplete\n")
if not complete and not partial:
    print("ERROR: zero valid datasets produced.", file=sys.stderr)
    sys.exit(1)
PY
