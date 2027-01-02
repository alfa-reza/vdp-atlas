#!/usr/bin/env bash
# Offline integration fixture: all remote URLs resolve to disposable local repos.
set -euo pipefail
publish="$(cd "$(dirname "$0")" && pwd)/publish.sh"
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
export GIT_CONFIG_GLOBAL="$root/config" GIT_CONFIG_NOSYSTEM=1 GIT_ALLOW_PROTOCOL=file
git config --global user.name 'Fixture maintainer'
git config --global user.email 'fixture@example.invalid'
git config --global protocol.file.allow always
for target in atlas gitlab codeberg; do git init --bare -q "$root/$target.git"; done
git config --global url."file://$root/atlas.git".insteadOf https://github.com/alfa-reza/vdp-atlas.git
git config --global url."file://$root/gitlab.git".insteadOf https://gitlab.com/alfa-reza/vdp-atlas.git
git config --global url."file://$root/codeberg.git".insteadOf https://codeberg.org/alfa-reza/vdp-atlas.git
git init -q -b main "$root/source"
mkdir -p "$root/source/data/platforms/scopes" "$root/source/locales/id" "$root/source/directory" "$root/source/scripts/ci"
for file in data/manifest.json data/platforms/test.json data/platforms/scopes/test.json README.md locales/id/README.md directory/test.md; do
  echo initial > "$root/source/$file"
done
echo '{"programs": ["initial"]}' > "$root/source/data/platforms/test.json"
cat > "$root/source/scripts/validate_platforms.py" <<'PYVAL'
import json
from pathlib import Path
assert json.loads(Path("data/platforms/test.json").read_text())["programs"] != ["invalid"]
PYVAL
# No network or real dataset needed: deliberately simple fixture build.
cat > "$root/source/scripts/ci/check.sh" <<'SH'
set -e
python3 scripts/validate_platforms.py data
cat data/platforms/test.json > data/manifest.json
cat data/platforms/test.json > README.md
if [[ -f data/human.txt ]]; then cat data/human.txt >> README.md; fi
cp README.md locales/id/README.md
cp README.md directory/test.md
SH
git -C "$root/source" add .
git -C "$root/source" commit -qm initial
git -C "$root/source" remote add origin "$root/atlas.git"
git -C "$root/source" push -q origin main
git -C "$root/atlas.git" symbolic-ref HEAD refs/heads/main
mkdir -p "$root/ws/platforms" "$root/bin"
echo 0123456789012345678901234567890123456789 > "$root/ws/scraper-sha"
echo 2027-01-04 > "$root/ws/scrape-date"
echo complete > "$root/ws/scrape-status"
echo "Scrape summary — complete (1): fixture" > "$root/ws/scrape-report"
cat > "$root/ws/sync_to_atlas.py" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[2])
if (pathlib.Path(sys.argv[1]) / "all-rejected").exists():
    print("ERROR: no accepted platform datasets.", file=sys.stderr)
    sys.exit(1)
(p / "data/platforms/test.json").write_text((pathlib.Path(sys.argv[1]) / "test.json").read_text())
print("Updated: fixture: 3")
print("Preserved by sanity guard: guarded (fixture guard)" if (pathlib.Path(sys.argv[1]) / "guard").exists() else "Preserved by sanity guard: none")
PY
cat > "$root/bin/date" <<'SH'
#!/bin/bash
if [[ "$*" == "-u +%F" ]]; then echo "$FIXTURE_TODAY"; else exec /usr/bin/date "$@"; fi
SH
chmod +x "$root/bin/date"
export PATH="$root/bin:$PATH" GITHUB_TOKEN=fixture GITLAB_TOKEN=fixture CODEBERG_TOKEN=fixture FIXTURE_TODAY=2027-01-04
atlas="$root/atlas.git"
ref() { git -C "$atlas" rev-parse "$1"; }
set_data() { printf '{"programs": ["%s"]}\n' "$1" > "$root/ws/platforms/test.json"; }
read_data() { git -C "$atlas" show "$1:data/platforms/test.json" | python3 -c 'import sys,json; print(json.load(sys.stdin)["programs"][0])'; }

set_data daily1
bash "$publish" "$root/ws"
stage1=$(ref refs/heads/sync/platforms)
base1=$(ref refs/heads/main)
test "$(read_data "$stage1")" = daily1
test "$(read_data "$base1")" = initial
gl1=$(git -C "$root/gitlab.git" rev-parse refs/heads/main)
bash "$publish" "$root/ws"
test "$stage1" = "$(ref refs/heads/sync/platforms)"
test "$gl1" = "$(git -C "$root/gitlab.git" rev-parse refs/heads/main)"

# Successful no-change dates still record a daily audit entry on staging.
for day in 05 06; do
  echo "2027-01-$day" > "$root/ws/scrape-date"
  export FIXTURE_TODAY="2027-01-$day"
  bash "$publish" "$root/ws"
  test "$(ref refs/heads/main)" = "$base1"
  test "$(read_data refs/heads/sync/platforms)" = daily1
done
test "$(git -C "$atlas" rev-list --count "$base1..refs/heads/sync/platforms")" = 3

echo human > "$root/source/data/human.txt"
git -C "$root/source" add .
git -C "$root/source" commit -qm human
git -C "$root/source" push -q origin main
base2=$(ref refs/heads/main)
echo 2027-01-07 > "$root/ws/scrape-date"
export FIXTURE_TODAY=2027-01-07
set_data daily2
bash "$publish" "$root/ws"
test "$(git -C "$atlas" show refs/heads/sync/platforms:data/human.txt)" = human
test "$(ref refs/heads/main)" = "$base2"

for day in 08 09; do
  echo "2027-01-$day" > "$root/ws/scrape-date"
  export FIXTURE_TODAY="2027-01-$day"
  bash "$publish" "$root/ws"
  test "$(ref refs/heads/main)" = "$base2"
done
test "$(git -C "$atlas" rev-list --count "$base2..refs/heads/sync/platforms")" = 6

echo 2027-01-10 > "$root/ws/scrape-date"
export FIXTURE_TODAY=2027-01-11
set_data weekly
# A degraded Sunday still lands: failed platform and guard rejection must not
# veto accepted results from other platforms.
echo incomplete > "$root/ws/scrape-status"
echo "Scrape summary — failed (1): hackenproof" > "$root/ws/scrape-report"
touch "$root/ws/platforms/guard"
bash "$publish" "$root/ws"
rm "$root/ws/platforms/guard"
published=$(ref refs/heads/main)
test "$published" = "$(ref refs/heads/sync/platforms)"
test "$(ref "$published^")" = "$base2"
test "$(read_data "$published")" = weekly
git -C "$atlas" log -1 --format=%B "$published" | grep -q "2027-01-04 to 2027-01-10"
git -C "$atlas" log -1 --format=%B "$published" | grep -q "Updated: fixture: 3"
git -C "$atlas" log -1 --format=%B "$published" | grep -q "Scrape status: incomplete or guarded"
git -C "$atlas" log -1 --format=%B "$published" | grep -q "failed (1): hackenproof"
git -C "$atlas" log -1 --format=%B "$published" | grep -q "Preserved by sanity guard: guarded"
for target in gitlab codeberg; do
  test "$(git -C "$root/$target.git" rev-parse refs/heads/main^{tree})" = "$(ref refs/heads/main^{tree})"
done

# A complete failure (zero accepted candidates) must not move either ref.
touch "$root/ws/platforms/all-rejected"
if bash "$publish" "$root/ws"; then
  echo 'Zero accepted candidates were published' >&2; exit 1
fi
rm "$root/ws/platforms/all-rejected"
test "$published" = "$(ref refs/heads/main)"
test "$published" = "$(ref refs/heads/sync/platforms)"
# A bad accepted candidate must still fail full validation before publication.
set_data invalid
if bash "$publish" "$root/ws"; then
  echo 'Invalid candidate was published' >&2; exit 1
fi
test "$published" = "$(ref refs/heads/main)"
test "$published" = "$(ref refs/heads/sync/platforms)"
set_data weekly

# Stale workspace cannot move either ref.
echo 2027-01-04 > "$root/ws/scrape-date"
if bash "$publish" "$root/ws"; then
  echo 'Stale scrape was accepted' >&2; exit 1
fi
test "$published" = "$(ref refs/heads/main)"
test "$published" = "$(ref refs/heads/sync/platforms)"
echo 2027-01-10 > "$root/ws/scrape-date"

# Sunday rerun with changed data must not produce another weekly commit.
set_data sunday-retry
echo complete > "$root/ws/scrape-status"
echo "Scrape summary — complete (1): fixture" > "$root/ws/scrape-report"
bash "$publish" "$root/ws"
test "$published" = "$(ref refs/heads/main)"
test "$(read_data refs/heads/sync/platforms)" = sunday-retry

# The next complete Sunday follows the same atomic landing behavior.
echo 2027-01-17 > "$root/ws/scrape-date"
export FIXTURE_TODAY=2027-01-17
set_data second-week
bash "$publish" "$root/ws"
second_week=$(ref refs/heads/main)
test "$(ref "$second_week^")" = "$published"
test "$(ref refs/heads/sync/platforms)" = "$second_week"
test "$(read_data "$second_week")" = second-week
published="$second_week"
# Put a fresh valid daily commit on staging for the rejection tests below.
echo 2027-01-18 > "$root/ws/scrape-date"
export FIXTURE_TODAY=2027-01-18
set_data monday-next
bash "$publish" "$root/ws"

# A staged tree claiming bot ownership but invalid under the current schema
# must be rejected even if the fresh scrape would overwrite the invalid data.
git -C "$root/source" fetch -q origin sync/platforms
git -C "$root/source" checkout -q --detach FETCH_HEAD
valid_stage=$(ref refs/heads/sync/platforms)
echo '{"programs":["invalid"]}' > "$root/source/data/platforms/test.json"
git -C "$root/source" add data/platforms/test.json
git -C "$root/source" commit -qm 'chore(platforms): daily staging sync (2027-01-18)' --author='lilac-pony <235009506+lilac-pony@users.noreply.github.com>'
git -C "$root/source" push -q origin HEAD:refs/heads/sync/platforms
invalid=$(ref refs/heads/sync/platforms)
if bash "$publish" "$root/ws"; then
  echo 'Invalid staging dataset was accepted' >&2; exit 1
fi
test "$invalid" = "$(ref refs/heads/sync/platforms)"
test "$published" = "$(ref refs/heads/main)"
git -C "$root/source" push -q --force-with-lease="refs/heads/sync/platforms:$invalid" origin "$valid_stage:refs/heads/sync/platforms"

# A human commit on staging must fail closed.
git -C "$root/source" fetch -q origin sync/platforms
git -C "$root/source" checkout -q --detach FETCH_HEAD
git -C "$root/source" commit -qm 'unexpected human staging change' --allow-empty
git -C "$root/source" push -q origin HEAD:refs/heads/sync/platforms
foreign=$(ref refs/heads/sync/platforms)
if bash "$publish" "$root/ws"; then
  echo 'Unexpected staging commit was accepted' >&2
  exit 1
fi
test "$foreign" = "$(ref refs/heads/sync/platforms)"
test "$published" = "$(ref refs/heads/main)"
echo 'PASS: daily staging, no-change, midweek human merge, weekly atomic landing, mirror equality, degraded Sunday with guard results, zero accepted data, full validation, complete Sunday, stale workspace, Sunday replay, invalid staging rejection, foreign staging rejection'
