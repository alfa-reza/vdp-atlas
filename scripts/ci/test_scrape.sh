#!/usr/bin/env bash
# Exercise scrape classification and rejected-output cleanup with no network.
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
mkdir -p "$out/scopes"
echo '{}' > "$out/scopes/$platform.json"
if [[ "$CASE" == all_failed || ( "$platform" == hackenproof && "$CASE" == failed ) ]]; then
  echo '{}' > "$out/$platform.json"  # even partially written output is discarded
  exit 1
fi
if [[ "$platform" == bugbase && "$CASE" == missing ]]; then exit 0; fi
status=complete date=2027-01-10
if [[ "$platform" == bugbase && "$CASE" == partial ]]; then status=partial; fi
if [[ "$CASE" == all_stale || ( "$platform" == bugbase && "$CASE" == stale ) ]]; then date=2027-01-01; fi
echo '{"programs":[]}' > "$out/$platform.json"
if [[ "$platform" == bugbase && "$CASE" == malformed ]]; then
  echo '{broken' > "$out/$platform.meta.json"
  exit 0
fi
printf '{"platform":"%s","status":"%s","synced_at":"%s"}\n' "$platform" "$status" "$date" > "$out/$platform.meta.json"
MOCK
chmod +x "$root/bin/bundle"
export PATH="$root/bin:$PATH" FIRECRAWL_API_KEY=fixture
for CASE in complete failed missing partial stale malformed skipped; do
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
  case "$CASE" in
    failed)
      grep -q 'failed (1): hackenproof' "$workspace/scrape-report"
      rejected=hackenproof ;;
    missing)
      grep -q 'missing (1): bugbase' "$workspace/scrape-report"
      rejected=bugbase ;;
    stale|malformed)
      grep -q 'rejected (invalid or stale metadata) (1): bugbase' "$workspace/scrape-report"
      rejected=bugbase ;;
    partial)
      grep -q 'partial (1): bugbase' "$workspace/scrape-report"
      test -f "$workspace/platforms/bugbase.json"
      rejected= ;;
    skipped)
      grep -q 'intentionally skipped (2): redstorm, secuna' "$workspace/scrape-report"
      rejected= ;;
    *) rejected= ;;
  esac
  if [[ -n "$rejected" ]]; then
    test ! -e "$workspace/platforms/$rejected.json"
    test ! -e "$workspace/platforms/$rejected.meta.json"
    test ! -e "$workspace/platforms/scopes/$rejected.json"
  fi
done
export FIRECRAWL_API_KEY=fixture
for CASE in all_failed all_stale; do
  export CASE
  workspace="$root/$CASE"
  mkdir "$workspace"
  echo 2027-01-10 > "$workspace/scrape-date"
  if bash "$scrape" "$workspace"; then
    echo "Zero valid datasets accepted ($CASE)" >&2; exit 1
  fi
  test -z "$(find "$workspace/platforms" -name '*.json' -print)"
done
echo 'PASS: scrape classification (complete, failed, missing, partial, stale, malformed, intentionally skipped, zero valid candidates)'
