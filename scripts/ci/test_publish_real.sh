#!/usr/bin/env bash
# Run the production publisher on real Atlas JSON, with synthetic scrape
# outputs derived from copies of the current dataset. No live scraping/pushing.
set -euo pipefail
repo=$(cd "$(dirname "$0")/../.." && pwd)
sync_script=$(realpath "${1:?path to scraper scripts/sync_to_atlas.py is required}")
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
export GIT_CONFIG_GLOBAL="$root/config" GIT_CONFIG_NOSYSTEM=1 GIT_ALLOW_PROTOCOL=file
git config --global user.name 'Fixture maintainer'
git config --global user.email 'fixture@example.invalid'
for target in atlas gitlab codeberg; do
  git init --bare -q -b main "$root/$target.git"
done
git config --global url."file://$root/atlas.git".insteadOf https://github.com/alfa-reza/vdp-atlas.git
git config --global url."file://$root/gitlab.git".insteadOf https://gitlab.com/alfa-reza/vdp-atlas.git
git config --global url."file://$root/codeberg.git".insteadOf https://codeberg.org/alfa-reza/vdp-atlas.git
mkdir -p "$root/source" "$root/ws/platforms" "$root/bin"
# Copy current tracked working files, including the proposed workflow changes.
git -C "$repo" ls-files -z | tar -C "$repo" --null -T - -cf - | tar -C "$root/source" -xf -
cp "$sync_script" "$root/ws/sync_to_atlas.py"
git -C "$(dirname "$sync_script")" rev-parse HEAD > "$root/ws/scraper-sha" 2>/dev/null || printf '%040d\n' 0 > "$root/ws/scraper-sha"
echo complete > "$root/ws/scrape-status"
cat > "$root/bin/date" <<'DATE'
#!/usr/bin/env bash
if [[ "$*" == "-u +%F" ]]; then echo "$FIXTURE_TODAY"; else exec /usr/bin/date "$@"; fi
DATE
chmod +x "$root/bin/date"
export PATH="$root/bin:$PATH" GITHUB_TOKEN=fixture GITLAB_TOKEN=fixture CODEBERG_TOKEN=fixture
source_repo="$root/source"
atlas="$root/atlas.git"
ref() { git -C "$atlas" rev-parse "$1"; }
stage_ref=refs/heads/sync/platforms
main_ref=refs/heads/main

git init -q -b main "$source_repo"
git -C "$source_repo" add .
git -C "$source_repo" commit -qm 'Initial real-data snapshot'
git -C "$source_repo" remote add origin "$atlas"
git -C "$source_repo" push -q origin main
base=$(ref "$main_ref")

# Copy all the existing datasets into a scraper workspace and remove a small
# number of existing records and matching scope entries from one platform.
# Produce the same metadata shape/hashes as the real scraper.
prepare() {
  export FIXTURE_TODAY="$1"
  printf '%s\n' "$1" > "$root/ws/scrape-date"
  python3 - "$source_repo" "$root/ws/platforms" "$1" "$2" <<'PY'
import hashlib, json, pathlib, sys
source = pathlib.Path(sys.argv[1]) / "data/platforms"
out = pathlib.Path(sys.argv[2])
date, remove = sys.argv[3], int(sys.argv[4])
(out / "scopes").mkdir(exist_ok=True)
def write(path, doc):
    raw = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode()
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()
for path in sorted(source.glob("*.json")):
    doc = json.loads(path.read_text())
    doc["synced_at"] = date
    removed = set()
    if path.stem == "bugbase":
        assert len(doc["programs"]) > 2 * remove
        removed = {p["id"] for p in doc["programs"][:remove]}
        doc["programs"] = doc["programs"][remove:]
    side_path = source / "scopes" / path.name
    meta = {"platform": path.stem, "status": "complete", "limited": False,
            "synced_at": date, "schema_version": doc.get("schema_version", 1),
            "program_count": len(doc["programs"]), "failed_ids": [],
            "sha256": write(out / path.name, doc), "has_scope_sidecar": side_path.exists()}
    if side_path.exists():
        side = json.loads(side_path.read_text())
        side["synced_at"] = date
        for pid in removed:
            side["scopes"].pop(pid, None)
        meta["scopes_sha256"] = write(out / "scopes" / path.name, side)
    write(out / f"{path.stem}.meta.json", meta)
PY
}
publish() { bash "$repo/scripts/ci/publish.sh" "$root/ws"; }

prepare 2027-01-04 1
publish
first=$(ref "$stage_ref")
test "$(ref "$main_ref")" = "$base"
test "$(git -C "$atlas" rev-parse "$first:data/platforms")" != "$(git -C "$atlas" rev-parse "$base:data/platforms")"
test -z "$(git -C "$atlas" ls-tree "$base" directory)"
git -C "$atlas" cat-file -e "$first:directory/platforms/README.md"

# A human data and localized-copy change arrives on main midweek. The next
# staging build must incorporate both rather than copy stale generated pages.
python3 - "$source_repo/locales/en/ui.json" <<'PY'
import json, pathlib, sys
path = pathlib.Path(sys.argv[1])
doc = json.loads(path.read_text())
doc["pages"]["readme"]["tagline"] += " Fixture human change."
path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
PY
python3 - "$source_repo/data/self-hosted/id.json" <<'PYDATA'
import json, pathlib, sys
path = pathlib.Path(sys.argv[1])
doc = json.loads(path.read_text())
doc[0]["name"] += " Fixture Human Data"
path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
PYDATA
(cd "$source_repo" && python3 scripts/build.py . --directory-output "$root/preview")
test ! -e "$source_repo/directory"
git -C "$source_repo" add .
git -C "$source_repo" commit -qm 'Human change to self-hosted data and localized copy'
git -C "$source_repo" push -q origin main
human=$(ref "$main_ref")

prepare 2027-01-07 2
publish
staged=$(ref "$stage_ref")
test "$(ref "$main_ref")" = "$human"
git -C "$atlas" merge-base --is-ancestor "$human" "$staged"
git -C "$atlas" show "$staged:README.md" | grep -q 'Fixture human change.'
git -C "$atlas" show "$staged:directory/self-hosted/en/Indonesia.md" | grep -F 'Fixture Human Data' >/dev/null
git -C "$atlas" show "$staged:directory/self-hosted/id/Indonesia.md" | grep -F 'Fixture Human Data' >/dev/null
stage_data=$(git -C "$atlas" rev-parse "$staged:data/platforms")

prepare 2027-01-10 2
publish
weekly=$(ref "$main_ref")
snapshot=$(ref "$stage_ref")
test "$(ref "$snapshot^")" = "$weekly"
test -z "$(git -C "$atlas" ls-tree "$weekly" directory)"
git -C "$atlas" diff --quiet "$weekly" "$snapshot" -- . ':(exclude)directory/**' ':(exclude)README.md' ':(exclude,glob)locales/*/README.md'
test "$(ref "$weekly^")" = "$human"
test "$(git -C "$atlas" rev-list --count "$human..$weekly")" = 1
test "$(git -C "$atlas" rev-parse "$weekly:data/platforms")" = "$stage_data"
git -C "$atlas" cat-file -e "$snapshot:directory/platforms/README.md"
git -C "$atlas" show "$snapshot:directory/self-hosted/en/Indonesia.md" | grep -F 'Fixture Human Data' >/dev/null
git -C "$atlas" show "$snapshot:README.md" | grep -Fq 'Directory refreshed for scrape date (UTC): `2027-01-10`'
for target in gitlab codeberg; do
  test "$(git -C "$root/$target.git" rev-parse main^{tree})" = "$(ref "$weekly^{tree}")"
done

git clone -q --branch main "$atlas" "$root/fresh"
(cd "$root/fresh" && python3 scripts/build.py . --directory-output "$root/rebuilt" && git diff --exit-code)
test ! -e "$root/fresh/directory"
git -C "$atlas" archive "$snapshot" directory | tar -C "$root" -xf -
diff -qr "$root/directory" "$root/rebuilt"
for readme in README.md locales/id/README.md; do
  grep -q 'https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/directory/platforms' "$root/fresh/$readme"
  grep -q 'https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/data/platforms' "$root/fresh/$readme"
done
# All explicit staging links in the maintained docs resolve against the
# published stage tree, including Do-Not-Test and both locales.
python3 - "$root/fresh" "$root" <<'PYLINKS'
import pathlib, re, sys
main, staging = map(pathlib.Path, sys.argv[1:])
docs = ["README.md", "GUIDE.md", "locales/id/README.md", "locales/id/GUIDE.md",
        "data/README.md", "data/platforms/README.md"]
for doc in docs:
    for target in re.findall(r"https://github\.com/alfa-reza/vdp-atlas/(?:blob|tree)/sync/platforms/([^#)\s]+)",
                             (main / doc).read_text()):
        base = staging if target.startswith("directory") else main
        assert (base / target).exists(), (doc, target)
PYLINKS
printf 'PASS: real Atlas data, full validation, human change, one weekly commit, equal staged data, source-only main, directory preserved on reset, mirror trees and fresh clone\n'
git -C "$atlas" log -3 --format='%h %s' "$main_ref"
