# Automation

```mermaid
flowchart TD
    A[Atlas CircleCI daily schedule] --> B[Clone scraper main]
    B --> C[Scrape platforms]
    C --> D[Apply data guards]
    D --> E[Validate, build and smoke-test]
    E --> F{Sunday UTC?}
    F -->|No| G[Update sync/platforms]
    F -->|Yes| H[Single weekly commit on main]
    H --> I[Reset sync/platforms]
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

Daily platform data and generated pages land together on `sync/platforms`. On Sundays (UTC), a fresh scrape with at least one accepted platform dataset lands directly on `main` in at most one commit after full validation; the staging branch is reset atomically. If a platform fails, is skipped (including missing Firecrawl credentials), has missing or stale output, or is rejected by the scraper guard, its last valid dataset and scope sidecar remain unchanged. Partial scrapes keep the existing record-preservation and validation guards. The other accepted platforms still land, and reports name the degraded platforms without changing the retained snapshots' sync dates. A run with zero accepted datasets, validation failure, or unexpected staging history blocks publication entirely. A successful unchanged week resets staging without adding a main commit. Both mirrors use the same selected `main` revision and skip unchanged snapshots.

Contributor PRs include generated output and run the same validation checks as scheduled synchronization. Failed validation prevents publication.

The daily staging commits record the scraper SHA, per-platform scrape and guard results, and platform counts, including successful no-change days. After a weekly reset, individual staging diffs are no longer retained on that branch; the weekly commit message records the daily summaries for a changed week. The generated directory remains on both branches.

To test the publishing flow without contacting any production target, trigger a CircleCI pipeline with `run_sync_dry_run: true` (production is disabled for that pipeline). The dry-run job uses disposable local Git remotes and fixture scrape data, and does not require publishing or scraping credentials.
