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

# Copy valid datasets into a scraper workspace. Vary two counts to prove
# staging retention. On Sunday, simulate HackenProof failing and Immunefi
# returning an empty dataset rejected by the actual scraper sanity guard.
# Produce the same metadata shape/hashes as the real scraper.
prepare() {
  export FIXTURE_TODAY="$1"
  printf '%s\n' "$1" > "$root/ws/scrape-date"
  mode="${3:-complete}"
  if [[ "$mode" == degraded ]]; then
    echo incomplete > "$root/ws/scrape-status"
    echo "Scrape summary — failed (1): hackenproof" > "$root/ws/scrape-report"
  else
    echo complete > "$root/ws/scrape-status"
    echo "Scrape summary — complete (16): all platforms" > "$root/ws/scrape-report"
  fi
  python3 - "$source_repo" "$root/ws/platforms" "$1" "$2" "$mode" <<'PY'
import hashlib, json, pathlib, sys
source = pathlib.Path(sys.argv[1]) / "data/platforms"
out = pathlib.Path(sys.argv[2])
date, remove, mode = sys.argv[3], int(sys.argv[4]), sys.argv[5]
(out / "scopes").mkdir(exist_ok=True)
def write(path, doc):
    raw = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode()
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()
for path in sorted(source.glob("*.json")):
    # Failed scraper output has no candidate; simulate scrape.sh cleanup.
    if mode == "degraded" and path.stem == "hackenproof":
        for candidate in (out / path.name, out / f"{path.stem}.meta.json", out / "scopes" / path.name):
            candidate.unlink(missing_ok=True)
        continue
    doc = json.loads(path.read_text())
    doc["synced_at"] = date
    removed = set()
    if path.stem in {"bugbase", "hackenproof"}:
        assert len(doc["programs"]) > 2 * remove
        removed = {p["id"] for p in doc["programs"][:remove]}
        doc["programs"] = doc["programs"][remove:]
    elif mode == "degraded" and path.stem == "immunefi":
        removed = {p["id"] for p in doc["programs"]}
        doc["programs"] = []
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

# A human change to English copy arrives on main midweek. The next staging
# build must incorporate it without copying a stale generated README.
python3 - "$source_repo/scripts/build.py" <<'PYFIX'
import pathlib, sys
path = pathlib.Path(sys.argv[1])
text = path.read_text()
old = "An open dataset of vulnerability disclosure programs"
assert old in text
path.write_text(text.replace(old, old + " Fixture human change.", 1))
PYFIX
printf '\n<!-- Fixture static Indonesian documentation change. -->\n' >> "$source_repo/README-id.md"
(cd "$source_repo" && python3 scripts/build.py .)
git -C "$source_repo" add .
git -C "$source_repo" commit -qm 'Human change to English copy'
git -C "$source_repo" push -q origin main
human=$(ref "$main_ref")

prepare 2027-01-07 2
publish
staged=$(ref "$stage_ref")
test "$(ref "$main_ref")" = "$human"
git -C "$atlas" merge-base --is-ancestor "$human" "$staged"
git -C "$atlas" show "$staged:README.md" | grep -q 'Fixture human change.'
hackenproof_stage=$(git -C "$atlas" rev-parse "$staged:data/platforms/hackenproof.json")
test "$hackenproof_stage" != "$(git -C "$atlas" rev-parse "$human:data/platforms/hackenproof.json")"
immunefi_stage=$(git -C "$atlas" rev-parse "$staged:data/platforms/immunefi.json")
immunefi_scopes_stage=$(git -C "$atlas" rev-parse "$staged:data/platforms/scopes/immunefi.json")

prepare 2027-01-10 3 degraded
publish
weekly=$(ref "$main_ref")
test "$(ref "$stage_ref")" = "$weekly"
test "$(ref "$weekly^")" = "$human"
test "$(git -C "$atlas" rev-list --count "$human..$weekly")" = 1
# Keep the latest staged snapshot, not an older main snapshot, byte for byte.
test "$(git -C "$atlas" rev-parse "$weekly:data/platforms/hackenproof.json")" = "$hackenproof_stage"
test "$(git -C "$atlas" rev-parse "$weekly:data/platforms/immunefi.json")" = "$immunefi_stage"
test "$(git -C "$atlas" rev-parse "$weekly:data/platforms/scopes/immunefi.json")" = "$immunefi_scopes_stage"
test "$(git -C "$atlas" rev-parse "$weekly:data/platforms/bugbase.json")" != "$(git -C "$atlas" rev-parse "$staged:data/platforms/bugbase.json")"
bugbase_before=$(git -C "$atlas" show "$human:data/platforms/bugbase.json" | python3 -c 'import json,sys; print(len(json.load(sys.stdin)["programs"]))')
git -C "$atlas" show "$weekly:data/platforms/bugbase.json" | python3 -c 'import json,sys; d=json.load(sys.stdin); assert d["synced_at"] == "2027-01-10"; assert len(d["programs"]) == int(sys.argv[1]) - 3' "$bugbase_before"
git -C "$atlas" show "$weekly:data/platforms/hackenproof.json" | python3 -c 'import json,sys; d=json.load(sys.stdin); assert d["synced_at"] == "2027-01-07"'
git -C "$atlas" show "$weekly:data/manifest.json" | python3 -c 'import json,sys; p={p["id"]:p for p in json.load(sys.stdin)["platforms"]}; assert p["hackenproof"]["synced_at"] == "2027-01-07"; assert p["bugbase"]["synced_at"] == "2027-01-10"'
git -C "$atlas" log -1 --format=%B "$weekly" | grep -q 'failed (1): hackenproof'
git -C "$atlas" log -1 --format=%B "$weekly" | grep -q 'Preserved by sanity guard: immunefi'
git -C "$atlas" log -1 --format=%B "$weekly" | grep -q 'Scrape status: incomplete or guarded'
for target in gitlab codeberg; do
  test "$(git -C "$root/$target.git" rev-parse main^{tree})" = "$(ref "$weekly^{tree}")"
done

git clone -q --branch main "$atlas" "$root/fresh"
(cd "$root/fresh" && python3 scripts/build.py . && git diff --exit-code)
test "$(git -C "$atlas" rev-parse "$weekly:README-id.md")" = "$(git -C "$atlas" rev-parse "$human:README-id.md")"
test "$(git -C "$atlas" rev-parse "$staged:README-id.md")" = "$(git -C "$atlas" rev-parse "$human:README-id.md")"
test ! -e "$root/fresh/locales"
test ! -e "$root/fresh/directory/self-hosted/id"
test ! -e "$root/fresh/directory/do-not-test-id.md"
for readme in README.md README-id.md; do
  grep -q 'https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/directory/platforms' "$root/fresh/$readme"
  grep -q 'https://github.com/alfa-reza/vdp-atlas/tree/sync/platforms/data/platforms' "$root/fresh/$readme"
done
printf 'PASS: real Atlas data, full validation, human change, one degraded weekly commit, unchanged failed and guarded platform snapshots, mirror trees and fresh clone\n'
git -C "$atlas" log -3 --format='%h %s' "$main_ref"
