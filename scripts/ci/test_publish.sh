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
for file in data/platforms/test.json data/platforms/scopes/test.json README.md locales/id/README.md directory/test.md; do
  echo initial > "$root/source/$file"
done
echo '{"programs": ["initial"]}' > "$root/source/data/platforms/test.json"
cat > "$root/source/scripts/validate_platforms.py" <<'PYVAL'
import json
from pathlib import Path
assert json.loads(Path("data/platforms/test.json").read_text())["programs"] != ["invalid"]
PYVAL
cat > "$root/source/scripts/build.py" <<'PYBUILD'
from pathlib import Path
import sys
assert sys.argv[2] == "--staging-readmes"
for page in (Path("README.md"), Path("locales/id/README.md")):
    with page.open("a") as f:
        f.write(f"Directory refreshed: {sys.argv[3]}\n")
PYBUILD
# No network or real dataset needed: deliberately simple fixture build.
cat > "$root/source/scripts/ci/check.sh" <<'SH'
set -e
python3 scripts/validate_platforms.py data
cat data/platforms/test.json > README.md
if [[ -f data/human.txt ]]; then cat data/human.txt >> README.md; fi
cp README.md locales/id/README.md
mkdir -p "${1:?output required}"
cp README.md "$1/test.md"
SH
git -C "$root/source" add .
git -C "$root/source" commit -qm initial
git -C "$root/source" remote add origin "$root/atlas.git"
# Simulate the cutover: staging already serves the legacy directory from
# the old main commit. The new main removes it; the first daily run refreshes it.
git -C "$root/source" push -q origin HEAD:refs/heads/sync/platforms
git -C "$root/source" rm -qr directory
printf '/directory/\n' > "$root/source/.gitignore"
git -C "$root/source" add .gitignore
git -C "$root/source" commit -qm 'Remove generated directory from main'
git -C "$root/source" push -q origin main
git -C "$root/atlas.git" symbolic-ref HEAD refs/heads/main
mkdir -p "$root/ws/platforms" "$root/bin"
echo 0123456789012345678901234567890123456789 > "$root/ws/scraper-sha"
echo 2027-01-04 > "$root/ws/scrape-date"
echo complete > "$root/ws/scrape-status"
cat > "$root/ws/sync_to_atlas.py" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[2])
(p / "data/platforms/test.json").write_text((pathlib.Path(sys.argv[1]) / "test.json").read_text())
print("Updated: fixture: 3")
print("Preserved by sanity guard: test (fixture guard)" if (pathlib.Path(sys.argv[1]) / "guard").exists() else "Preserved by sanity guard: none")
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
assert_source_only() {
  test -z "$(git -C "$atlas" ls-tree "$1" directory)"
}
assert_snapshot() {
  local main="$1" stage="$2"
  assert_source_only "$main"
  test "$(ref "$stage^")" = "$main"
  git -C "$atlas" diff --quiet "$main" "$stage" -- . ':(exclude)directory/**' ':(exclude)README.md' ':(exclude,glob)locales/*/README.md'
  git -C "$atlas" show "$stage:directory/test.md" | grep -q '"programs"'
}

set_data daily1
bash "$publish" "$root/ws"
stage1=$(ref refs/heads/sync/platforms)
base1=$(ref refs/heads/main)
test "$(read_data "$stage1")" = daily1
test "$(read_data "$base1")" = initial
assert_source_only "$base1"
git -C "$atlas" show "$stage1:directory/test.md" | grep -q daily1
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
git -C "$atlas" show refs/heads/sync/platforms:directory/test.md | grep -qx human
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
# Partial Sunday: stage the guarded result but main must stay untouched.
echo incomplete > "$root/ws/scrape-status"
if bash "$publish" "$root/ws"; then
  echo 'Partial weekly landing was accepted' >&2; exit 1
fi
test "$(ref refs/heads/main)" = "$base2"
test "$(read_data refs/heads/sync/platforms)" = weekly
echo complete > "$root/ws/scrape-status"
touch "$root/ws/platforms/guard"
if bash "$publish" "$root/ws"; then
  echo 'Weekly landing with rejected data was accepted' >&2; exit 1
fi
test "$(ref refs/heads/main)" = "$base2"
rm "$root/ws/platforms/guard"
bash "$publish" "$root/ws"
published=$(ref refs/heads/main)
snapshot=$(ref refs/heads/sync/platforms)
assert_snapshot "$published" "$snapshot"
test "$(ref "$published^")" = "$base2"
test "$(read_data "$published")" = weekly
git -C "$atlas" log -1 --format=%B "$published" | grep -q "2027-01-04 to 2027-01-10"
git -C "$atlas" log -1 --format=%B "$published" | grep -q "Updated: fixture: 3"
for target in gitlab codeberg; do
  test "$(git -C "$root/$target.git" rev-parse refs/heads/main^{tree})" = "$(ref refs/heads/main^{tree})"
done

# Stale workspace cannot move either ref.
echo 2027-01-04 > "$root/ws/scrape-date"
if bash "$publish" "$root/ws"; then
  echo 'Stale scrape was accepted' >&2; exit 1
fi
test "$published" = "$(ref refs/heads/main)"
test "$snapshot" = "$(ref refs/heads/sync/platforms)"
echo 2027-01-10 > "$root/ws/scrape-date"

# An unchanged Sunday rerun must not move either ref.
bash "$publish" "$root/ws"
test "$published" = "$(ref refs/heads/main)"
test "$snapshot" = "$(ref refs/heads/sync/platforms)"

# Sunday rerun with changed data must not produce another weekly commit.
set_data sunday-retry
bash "$publish" "$root/ws"
test "$published" = "$(ref refs/heads/main)"
test "$(read_data refs/heads/sync/platforms)" = sunday-retry

# A staged tree claiming bot ownership but invalid under the current schema
# must be rejected even if the fresh scrape would overwrite the invalid data.
git -C "$root/source" fetch -q origin sync/platforms
git -C "$root/source" checkout -q --detach FETCH_HEAD
valid_stage=$(ref refs/heads/sync/platforms)
echo '{"programs":["invalid"]}' > "$root/source/data/platforms/test.json"
git -C "$root/source" add data/platforms/test.json
git -C "$root/source" commit -qm 'chore(platforms): daily staging sync (2027-01-10)' --author='lilac-pony <235009506+lilac-pony@users.noreply.github.com>'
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
git -C "$root/source" push -q --force-with-lease="refs/heads/sync/platforms:$foreign" origin "$valid_stage:refs/heads/sync/platforms"

# No-change weekly landing: reset to a fresh directory snapshot, not to main.
echo 2027-01-17 > "$root/ws/scrape-date"
export FIXTURE_TODAY=2027-01-17
set_data weekly
bash "$publish" "$root/ws"
unchanged=$(ref refs/heads/sync/platforms)
test "$published" = "$(ref refs/heads/main)"
assert_snapshot "$published" "$unchanged"
bash "$publish" "$root/ws"
test "$unchanged" = "$(ref refs/heads/sync/platforms)"

# Next changed week: the baseline does not become a daily summary.
echo 2027-01-18 > "$root/ws/scrape-date"
export FIXTURE_TODAY=2027-01-18
set_data nextweek
bash "$publish" "$root/ws"
echo 2027-01-24 > "$root/ws/scrape-date"
export FIXTURE_TODAY=2027-01-24
bash "$publish" "$root/ws"
next=$(ref refs/heads/main)
test "$(ref "$next^")" = "$published"
assert_snapshot "$next" "$(ref refs/heads/sync/platforms)"
git -C "$atlas" log -1 --format=%B "$next" | grep -q "2027-01-18 to 2027-01-24"
if git -C "$atlas" log -1 --format=%B "$next" | grep -q "weekly staging snapshot"; then
  echo 'Weekly baseline leaked into daily summaries' >&2; exit 1
fi
for target in gitlab codeberg; do
  test "$(git -C "$root/$target.git" rev-parse refs/heads/main^{tree})" = "$(ref refs/heads/main^{tree})"
done
echo 'PASS: cutover, daily staging, midweek human merge, partial/guarded Sunday, atomic source-only weekly landing, mirror equality, stale/invalid/foreign rejection, unchanged weekly reset, Sunday replay and next-week summary'
