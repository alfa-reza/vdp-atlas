#!/usr/bin/env bash
# Offline integration fixture: all remote URLs resolve to disposable local repos.
set -euo pipefail
publish="$(cd "$(dirname "$0")" && pwd)/publish.sh"
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
export GIT_CONFIG_GLOBAL="$root/config" GIT_CONFIG_NOSYSTEM=1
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
# No network or real dataset needed: deliberately simple fixture build.
cat > "$root/source/scripts/ci/check.sh" <<'SH'
set -e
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
echo 2027-01-01 > "$root/ws/scrape-date"
cat > "$root/ws/sync_to_atlas.py" <<'PY'
import pathlib, sys
p = pathlib.Path(sys.argv[2])
(p / "data/platforms/test.json").write_text((pathlib.Path(sys.argv[1]) / "test.json").read_text())
print("Updated: fixture: 3")
PY
cat > "$root/bin/date" <<'SH'
#!/bin/bash
if [[ "$*" == "-u +%F" ]]; then echo "$FIXTURE_TODAY"; else exec /usr/bin/date "$@"; fi
SH
chmod +x "$root/bin/date"
export PATH="$root/bin:$PATH" GITHUB_TOKEN=fixture GITLAB_TOKEN=fixture CODEBERG_TOKEN=fixture FIXTURE_TODAY=2027-01-01
atlas="$root/atlas.git"
ref() { git -C "$atlas" rev-parse "$1"; }

echo daily1 > "$root/ws/platforms/test.json"
bash "$publish" "$root/ws"
stage1=$(ref refs/heads/sync/platforms)
base1=$(ref refs/heads/main)
test "$(git -C "$atlas" show "$stage1:data/platforms/test.json")" = daily1
test "$(git -C "$atlas" show "$base1:data/platforms/test.json")" = initial
gl1=$(git -C "$root/gitlab.git" rev-parse refs/heads/main)
bash "$publish" "$root/ws"
test "$stage1" = "$(ref refs/heads/sync/platforms)"
test "$gl1" = "$(git -C "$root/gitlab.git" rev-parse refs/heads/main)"

echo human > "$root/source/data/human.txt"
git -C "$root/source" add .
git -C "$root/source" commit -qm human
git -C "$root/source" push -q origin main
base2=$(ref refs/heads/main)
echo daily2 > "$root/ws/platforms/test.json"
bash "$publish" "$root/ws"
test "$(git -C "$atlas" show refs/heads/sync/platforms:data/human.txt)" = human
test "$(ref refs/heads/main)" = "$base2"

echo 2027-01-03 > "$root/ws/scrape-date"
export FIXTURE_TODAY=2027-01-04
echo weekly > "$root/ws/platforms/test.json"
bash "$publish" "$root/ws"
published=$(ref refs/heads/main)
test "$published" = "$(ref refs/heads/sync/platforms)"
test "$(ref "$published^")" = "$base2"
test "$(git -C "$atlas" show "$published:data/platforms/test.json")" = weekly
git -C "$atlas" log -1 --format=%B "$published" | grep -q "2027-01-01 to 2027-01-03"
git -C "$atlas" log -1 --format=%B "$published" | grep -q "Updated: fixture: 3"
for target in gitlab codeberg; do
  test "$(git -C "$root/$target.git" rev-parse refs/heads/main^{tree})" = "$(ref refs/heads/main^{tree})"
done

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
echo 'PASS: daily staging, no-change, midweek human merge, weekly atomic landing, mirror equality, foreign staging rejection'
