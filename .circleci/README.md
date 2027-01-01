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

Daily platform data and generated pages land together on `sync/platforms`. On Sundays (UTC), the validated snapshot lands on `main` in one commit. Both mirrors use the same selected `main` revision and skip unchanged snapshots.

Contributor PRs include generated output and run the same validation checks as scheduled synchronization. Failed validation prevents publication.
