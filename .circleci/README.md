# Production automation

Related: [#94](https://github.com/alfa-reza/vdp-atlas/issues/94), [#96](https://github.com/alfa-reza/vdp-atlas/issues/96), [#100](https://github.com/alfa-reza/vdp-atlas/issues/100).

## Flow

- Atlas CircleCI owns production. Its schedule explicitly sets `run_sync: true` on `main`. In the absence of that parameter the workflow is inert.
- The scrape job uses a shallow checkout of scraper `main`, logs the full SHA, runs the same platform selection and writes staged JSON and metadata to a workspace. It needs no repository write or mirror tokens. The workspace includes the same revision's local guard script, not a second clone.
- The scrape and publish jobs run as one serialized job group. The publish job applies the existing guards to a fresh Atlas checkout, runs all validation/build/export checks, then publishes to `sync/platforms` daily. Sunday UTC (chosen for the draft) lands a single commit on `main` and resets staging atomically; no force push to main. The staged branch is automation-owned. A concurrent ref change causes a fresh validation/build, not a rebase of generated files. An unexpected non-bot staging commit aborts the job.
- Both mirror destinations snapshot the exact selected **main** SHA with `git archive`. On non-landing days they reflect current main (weekly hosted data). Unchanged mirrors do not make empty commits. Failures are reported separately; trigger a fresh pipeline, not a rerun from the publish job or an old workspace.
- Human PRs include generated files from `python3 scripts/build.py .`; the read-only PR check runs the same validation script and fails on stale generated output or direct edits to hosted JSON. GitHub App CircleCI pipelines do not support fork PRs, so keeping this one GitHub Actions check avoids losing contributor coverage or duplicating CI. No push-triggered writer remains.
- #100 remains separate: retain directory/ on main until website and daily staging are verified.

## Cutover checklist (manual, keep maintenance pause until reviewed)

1. Record existing CircleCI credit usage by job for a representative week and export/record existing schedules and settings. Confirm the branches, bots, and existing required PR check.
2. Disable **both** existing production schedules and the GitHub Actions mirror workflow before merging. Keep the legacy configurations available at the pre-cutover commit for rollback. Do not start the new schedule yet.
3. Merge the Atlas PR while the new workflow is inert. Merge the companion scraper PR removing its production workflow and remote-publication code. Delete its old production schedule/manual trigger; keep lint/test CI. Remove any old scraper project write token and production secrets.
4. Create contexts restricted to the Atlas project, with expression `pipeline.git.branch == "main" and not job.ssh.enabled` and appropriate access restrictions. `atlas-scrape`: FIRECRAWL_API_KEY, INTIGRITI_PAT (optional, as before). `atlas-publish`: GITHUB_TOKEN (contents write, allowed to push automation refs), GITLAB_TOKEN, CODEBERG_TOKEN. Remove these secrets from unrestricted project environment variables. Never give write tokens to PR builds. Confirm the scheduling actor can access the contexts.
5. Set the Atlas CircleCI trigger to one daily schedule on main with `run_sync: true` (e.g. 00:00 UTC to avoid crossing the UTC date boundary). No independent mirror schedule. No secret-bearing workflow may be triggered by ordinary push or PR events. Keep the GitHub Actions `validate-and-build` status required; test a fork PR and intentionally broken data when ready. Configure bot push permission and protection for staging; ensure atomic pushes supported and restrict humans from writing staging. Do not force-update main.
6. Review the first scheduled execution manually after maintenance: verify the scraper SHA, guard reports (including known HackenProof 403), both mirrors, a current staging branch, and no rebuild commit. Verify at least three daily runs and a full weekly landing, including a human merge during the week. Check the generated README links once staging exists. Compare credits/week with the baseline; adjust only after measuring.
7. If rollback is needed, pause all writers first; restore old workflows from the pre-cutover commits in both repos, restore required settings and only then re-enable the desired old schedules. Do not reset main or delete staging blindly. Inspect the staging data first.

## Documentation

- [CircleCI schedule triggers](https://circleci.com/docs/guides/orchestrate/schedule-triggers/)
- [CircleCI GitHub App trigger limitations](https://circleci.com/docs/guides/orchestrate/github-trigger-event-options/)
- [CircleCI contexts and restrictions](https://circleci.com/docs/guides/security/contexts/)
- [CircleCI configuration reference (workspaces, job groups and serial-group)](https://circleci.com/docs/reference/configuration-reference/)

- [CircleCI serial execution and job groups](https://circleci.com/docs/guides/orchestrate/controlling-serial-execution-across-your-organization/)
