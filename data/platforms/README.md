# Platform Dataset (`data/platforms/`)

This directory holds automated platform listings synced daily from [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper) via CircleCI (`sync/platforms`).

> [!IMPORTANT]
> **Do not edit files in `data/platforms/` manually.** Contributor pull requests touching this directory are rejected by CI and overwritten by automated syncs.
> - To fix a platform scraper or parser, open an issue or PR in [`vdp-atlas-scraper`](https://github.com/alfa-reza/vdp-atlas-scraper).
> - To submit or update a hand-verified self-hosted program, edit `data/self-hosted/<country_code>.json` (see [CONTRIBUTING.md](../../CONTRIBUTING.md)).

## Schema Notes

Each `<platform>.json` file is validated against [`schema/platforms.schema.json`](../../schema/platforms.schema.json) and stores compact discovery metadata only (`country_code`, `org_type`, reward summary, `scope_in_count`, `scope_out_count`, `submission_state`, and optional external reference links when available) so researchers can inspect full details directly on the official source. Hosted platform datasets (`hackerone-hosted.json`, etc.) and external directory references (`hackerone-external.json`) are kept in separate files and displayed separately under [`directory/platforms/`](../../directory/platforms/README.md).
