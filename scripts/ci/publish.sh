#!/usr/bin/env bash
# Run only in the restricted Atlas production job.
set -euo pipefail
workspace=$(realpath "${1:?workspace is required}")
: "${GITHUB_TOKEN:?Atlas write token required}"
: "${GITLAB_TOKEN:?GitLab mirror token required}"
: "${CODEBERG_TOKEN:?Codeberg mirror token required}"
scraper_sha=$(cat "$workspace/scraper-sha")
scrape_date=$(cat "$workspace/scrape-date")
scrape_status=$(cat "$workspace/scrape-status")
[[ "$scrape_status" == complete || "$scrape_status" == incomplete ]]
[[ "$scraper_sha" =~ ^[0-9a-f]{40}$ ]]
# Refuse replay of an old workspace. A failed scrape never reaches here.
today=$(date -u +%F)
yesterday=$(date -u -d "$today - 1 day" +%F)
[[ "$scrape_date" == "$today" || "$scrape_date" == "$yesterday" ]] || { echo "Stale scrape workspace; run a new pipeline." >&2; exit 1; }
weekday=$(date -u -d "$scrape_date" +%u)

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export GIT_TERMINAL_PROMPT=0
export GIT_ASKPASS="$tmp/askpass"
cat > "$GIT_ASKPASS" <<'SH'
#!/bin/sh
case "$1" in
  *Username*) printf '%s\n' "$GIT_AUTH_USER" ;;
  *) printf '%s\n' "$GIT_AUTH_TOKEN" ;;
esac
SH
chmod 700 "$GIT_ASKPASS"
export GIT_AUTH_USER=x-access-token GIT_AUTH_TOKEN="$GITHUB_TOKEN"
git clone --branch main https://github.com/alfa-reza/vdp-atlas.git "$tmp/atlas"
cd "$tmp/atlas"
git config user.name lilac-pony
git config user.email 235009506+lilac-pony@users.noreply.github.com

stage_ref=refs/heads/sync/platforms
bot_email=235009506+lilac-pony@users.noreply.github.com
# Retry only if the remote moved. Reapply the same guarded scrape and rebuild
# from the new main/staging base; never rebase already-generated Markdown.
for attempt in 1 2 3; do
  unset published
  landing_skipped=0
  git fetch origin main
  base=$(git rev-parse FETCH_HEAD)
  stage=$(git ls-remote --refs origin "$stage_ref" | cut -f1)
  git reset --hard HEAD
  git checkout --detach "$base"
  git clean -fd
  latest_stage_date=""
  parent="$base"
  if [[ -n "$stage" ]]; then
    git fetch origin "$stage_ref"
    [[ "$(git rev-parse FETCH_HEAD)" == "$stage" ]] || continue
    if ! git merge-base --is-ancestor "$stage" "$base"; then
      parent="$stage"
      # The staging branch is automation-owned. Refuse foreign history, including
      # a stale pre-history-rewrite branch. Main is never force-pushed.
      while IFS='|' read -r author subject; do
        [[ -z "$author" ]] && continue
        if [[ "$author" != "$bot_email" || "$subject" != "chore(platforms): daily staging sync ("* ]]; then
          echo "Unexpected commit on sync/platforms; inspect before continuing." >&2
          exit 1
        fi
      done < <(git log "$base..$stage" --format='%ae|%s')
      # Do not overwrite changes to platform JSON that arrived on main after
      # staging diverged (for example a schema/data migration).
      common=$(git merge-base "$base" "$stage")
      if ! git diff --quiet "$common" "$base" -- ':(glob)data/platforms/**/*.json'; then
        echo "Platform JSON changed on main after staging diverged; reconcile before publishing." >&2
        exit 1
      fi
      latest_stage_date=$(git log -1 --format=%s "$base..$stage" | sed -n 's/^chore(platforms): daily staging sync (\([0-9-]*\)).*/\1/p')
      if [[ -n "$latest_stage_date" && "$scrape_date" < "$latest_stage_date" ]]; then
        echo "Scrape workspace predates latest staging sync; refusing replay." >&2
        exit 1
      fi
      # Carry forward only machine-owned JSON (including scope sidecars), not
      # old schema, README, scripts, or human-curated files.
      git restore --source="$stage" --staged --worktree -- ':(glob)data/platforms/**/*.json'
      # Carry forward the generated manifest timestamp so an unchanged daily
      # snapshot stays byte-identical. The build recomputes its contents below.
      if git cat-file -e "$stage:data/manifest.json" 2>/dev/null; then
        git restore --source="$stage" --staged --worktree -- data/manifest.json
      fi
      # Validate the carried-forward dataset with current main's schema before
      # applying fresh data, so a scrape cannot hide invalid staged data.
      env -u GITHUB_TOKEN -u GITLAB_TOKEN -u CODEBERG_TOKEN -u GIT_AUTH_TOKEN python3 scripts/validate_platforms.py data
    fi
  fi

  # The scraper-side module only materializes guarded datasets locally.
  sync_report=$(env -u GITHUB_TOKEN -u GITLAB_TOKEN -u CODEBERG_TOKEN -u GIT_AUTH_TOKEN python3 "$workspace/sync_to_atlas.py" "$workspace/platforms" "$PWD")
  printf '%s\n' "$sync_report"
  env -u GITHUB_TOKEN -u GITLAB_TOKEN -u CODEBERG_TOKEN -u GIT_AUTH_TOKEN bash scripts/ci/check.sh
  git add -A -- data/platforms data/manifest.json README.md ':(glob)locales/*/README.md' directory/
  tree=$(git write-tree)
  # sync_to_atlas.py reports per-platform guards even when its exit status is
  # successful (other platforms were accepted). Never land that partial result.
  weekly_ready=0
  if [[ "$scrape_status" == complete ]] && grep -qx 'Preserved by sanity guard: none' <<< "$sync_report"; then
    weekly_ready=1
  fi
  if [[ "$weekly_ready" == 0 ]]; then
    scrape_status_report="incomplete or guarded"
  else
    scrape_status_report="complete"
  fi
  counts=$(python3 - <<'PYCOUNTS'
import json
from pathlib import Path
print("Platform counts: " + ", ".join(
    f"{p.stem}={len(json.loads(p.read_text())['programs'])}"
    for p in sorted(Path("data/platforms").glob("*.json"))
))
PYCOUNTS
  )

  # A rerun after a successful changed weekly landing can update staging for
  # the next week, but cannot produce another main commit for the same Sunday.
  landed_today=$(git log --first-parent -1 --format=%H --grep="^chore(platforms): weekly platform sync (.* to $scrape_date)$" "$base")
  # On Sunday UTC land the current validated data as one ordinary main commit.
  # Reset the automation-owned staging ref atomically with that landing.
  if [[ "$weekday" == 7 && "$weekly_ready" == 1 && -z "$landed_today" ]]; then
    if [[ "$tree" == "$(git rev-parse "$base^{tree}")" ]]; then
      published="$base"
    else
      summary=""
      first_date="$scrape_date"
      if [[ -n "$stage" ]]; then
        summary=$(git log --reverse --format='%s%n%b' "$base..$stage")
        first_date=$(git log --reverse --format=%s "$base..$stage" | sed -n 's/^chore(platforms): daily staging sync (\([0-9-]*\)).*/\1/p' | sed -n '1p')
        first_date=${first_date:-$scrape_date}
      fi
      published=$(git commit-tree "$tree" -p "$base" \
        -m "chore(platforms): weekly platform sync ($first_date to $scrape_date)" \
        -m "Daily staging commits:" -m "${summary:-No prior staging changes.}" \
        -m "Scraper: $scraper_sha" -m "Scrape status: $scrape_status_report" -m "$sync_report" -m "$counts")
    fi
    # No force update of main; only the staging ref uses an explicit lease.
    if git push --atomic --force-with-lease="$stage_ref:$stage" origin \
      "$published:refs/heads/main" "$published:$stage_ref"; then
      break
    fi
  else
    if [[ "$weekday" == 7 && -z "$landed_today" ]]; then
      landing_skipped=1
      echo "Weekly landing skipped: scrape incomplete or a sanity guard preserved stale data." >&2
    fi
    # Keep staging history until weekly landing; incorporate current main
    # ancestry and use its tree plus the latest staged platform data.
    if [[ "$tree" == "$(git rev-parse "$parent^{tree}")" && "$latest_stage_date" == "$scrape_date" ]] && git merge-base --is-ancestor "$base" "$parent"; then
      candidate="$parent"
    else
      parents=(-p "$parent")
      if ! git merge-base --is-ancestor "$base" "$parent"; then
        parents+=(-p "$base")
      fi
      candidate=$(git commit-tree "$tree" "${parents[@]}" \
        -m "chore(platforms): daily staging sync ($scrape_date)" -m "Scraper: $scraper_sha" -m "Scrape status: $scrape_status_report" -m "$sync_report" -m "$counts")
    fi
    if [[ "$(git ls-remote origin refs/heads/main | cut -f1)" != "$base" ]]; then
      continue
    fi
    if git push --force-with-lease="$stage_ref:$stage" origin "$candidate:$stage_ref"; then
      published="$base"
      break
    fi
  fi
  # An unchanged remote indicates auth/protection/network failure, not a race.
  if [[ "$(git ls-remote origin refs/heads/main | cut -f1)" == "$base" &&
        "$(git ls-remote origin "$stage_ref" | cut -f1)" == "$stage" ]]; then
    echo "Push failed without a concurrent ref change." >&2
    exit 1
  fi
  unset published
done
: "${published:?Unable to publish after concurrent branch updates}"
echo "Selected main revision: $published"

# Archive tracked files only from the exact chosen commit. Both targets use
# the same snapshot, even if a human merge lands between mirror pushes.
mkdir "$tmp/snapshot"
git archive "$published" | tar -x -C "$tmp/snapshot"
mirror() (
  set -euo pipefail
  url=$1
  export GIT_AUTH_USER="$2" GIT_AUTH_TOKEN="$3"
  name=$4 email=$5 target=$6
  # Distinguish an empty remote from auth/network failures.
  head=$(git ls-remote --refs "$url" refs/heads/main) || exit 1
  if [[ -n "$head" ]]; then
    git clone --depth 1 --branch main "$url" "$target" || exit 1
  else
    git init -b main "$target" || exit 1
    git -C "$target" remote add origin "$url" || exit 1
  fi
  find "$target" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} + || exit 1
  cp -a "$tmp/snapshot/." "$target/" || exit 1
  git -C "$target" config user.name "$name" || exit 1
  git -C "$target" config user.email "$email" || exit 1
  git -C "$target" add -A || exit 1
  if git -C "$target" diff --cached --quiet; then
    echo "Mirror unchanged: $url"
    exit 0
  fi
  git -C "$target" commit -m "sync github $(TZ=Asia/Jakarta date +%d-%m-%Y) - $published" || exit 1
  git -C "$target" push origin HEAD:refs/heads/main
)
status=0
mirror https://gitlab.com/alfa-reza/vdp-atlas.git oauth2 "$GITLAB_TOKEN" github-mirror-bot github-mirror-bot@users.noreply.gitlab.com "$tmp/gitlab" || status=1
mirror https://codeberg.org/alfa-reza/vdp-atlas.git alfa-reza "$CODEBERG_TOKEN" "Faturahman Alfareza" alfareza.dv@gmail.com "$tmp/codeberg" || status=1
if [[ "$landing_skipped" == 1 ]]; then status=1; fi
exit "$status"
