#!/usr/bin/env bash
# Exercise weekly readiness classification with mock scraper outputs (no network).
set -euo pipefail
scrape=$(cd "$(dirname "$0")" && pwd)/scrape.sh
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
mkdir "$root/bin"
cat > "$root/bin/bundle" <<'MOCK'
#!/usr/bin/env bash
set -euo pipefail
while [[ $# -gt 0 ]]; do
  case "$1" in
    --platform) platform=$2; shift ;;
    --out) out=$2; shift ;;
  esac
  shift
done
if [[ "$platform" == bugbase && "$CASE" == failed ]]; then exit 1; fi
if [[ "$platform" == bugbase && "$CASE" == missing ]]; then exit 0; fi
status=complete date=2027-01-10
if [[ "$platform" == bugbase && "$CASE" == partial ]]; then status=partial; fi
if [[ "$platform" == bugbase && "$CASE" == stale ]]; then date=2027-01-01; fi
echo '{"programs":[]}' > "$out/$platform.json"
printf '{"platform":"%s","status":"%s","synced_at":"%s"}\n' "$platform" "$status" "$date" > "$out/$platform.meta.json"
MOCK
chmod +x "$root/bin/bundle"
export PATH="$root/bin:$PATH" FIRECRAWL_API_KEY=fixture
for CASE in complete failed missing partial stale skipped; do
  export CASE
  workspace="$root/$CASE"
  mkdir "$workspace"
  echo 2027-01-10 > "$workspace/scrape-date"
  if [[ "$CASE" == skipped ]]; then unset FIRECRAWL_API_KEY; fi
  bash "$scrape" "$workspace"
  if [[ "$CASE" == complete ]]; then
    test "$(cat "$workspace/scrape-status")" = complete
  else
    test "$(cat "$workspace/scrape-status")" = incomplete
  fi
done
echo 'PASS: scrape readiness (complete, failed, missing, partial, stale, intentionally skipped)'
