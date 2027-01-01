# Automation

```mermaid
flowchart TD
    A[Atlas CircleCI daily schedule] --> B[Clone scraper main]
    B --> C[Scrape platforms]
    C --> D[Apply data guards]
    D --> E[Validate, build and smoke-test]
    E --> F{Sunday UTC?}
    F -->|No| G[Update sync/platforms]
    F -->|Yes, complete scrape| H[Single weekly data/README commit on main]
    F -->|Yes, incomplete scrape| G
    H --> I[Reset sync/platforms with directory intact]
    G --> J[Select current main SHA]
    I --> J
    J --> K[GitLab mirror]
    J --> L[Codeberg mirror]
```

| Workflow | Responsibility |
| --- | --- |
| Atlas CircleCI | Daily scraping, dataset validation, generated output, weekly landing and mirroring |
| Atlas GitHub Actions | Read-only validation of contributor PRs, including forks |
| Scraper CircleCI | Ruby syntax checks, regression tests and cross-repository validation |

The scraper remains an independent repository. Atlas clones its latest `main` once per run and records the scraper commit SHA.

Daily platform data and generated pages land together on `sync/platforms`. On Sundays (UTC), a fresh, complete, validated scrape lands directly on `main` in at most one commit; the staging branch is reset atomically to a new snapshot commit on top of the selected `main` commit, retaining the complete generated directory. If a platform fails, is partial, is skipped (including missing Firecrawl credentials), or is rejected by the scraper guard, the job reports a skipped weekly landing and preserves the daily staging data for the next successful weekly landing. Validation failure or unexpected staging history blocks publication entirely. A successful unchanged week resets staging to a directory snapshot without adding a main commit. Both mirrors use the same selected `main` revision and skip unchanged snapshots. They contain source data and READMEs, not the generated directory; their README links point to the GitHub staging branch.

Contributor PRs include regenerated READMEs only and run the same validation checks as scheduled synchronization, rendering the directory to a temporary location. Failed validation prevents publication.

Staging READMEs also show the UTC scrape date used for the directory build, independently of the latest platform data change. The daily staging commits record the scraper SHA, result and platform counts, including successful no-change days. After a weekly reset, individual staging diffs are no longer retained on that branch; the weekly commit message records the daily summaries for a changed week. The generated directory exists only on the staging branch and is rebuilt from current main plus staged platform data; it is never included in the weekly main commit.

To test the publishing flow without contacting any production target, trigger a CircleCI pipeline with `run_sync_dry_run: true` (production is disabled for that pipeline). The dry-run job uses disposable local Git remotes and fixture scrape data, and does not require publishing or scraping credentials.
