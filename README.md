<div align="center">

# VDP Atlas

**Curated directory of Vulnerability Disclosure Programs (VDPs), public bug bounties, and official security contacts across 173 countries and global platforms.**

**English** · [Bahasa Indonesia](README-id.md)

![Records](https://img.shields.io/badge/records-10671-2563eb) ![Countries](https://img.shields.io/badge/countries-173-2563eb) ![Platforms](https://img.shields.io/badge/platforms-15-7c3aed) [![CircleCI](https://dl.circleci.com/status-badge/img/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main.svg?style=svg)](https://dl.circleci.com/status-badge/redirect/circleci/Vudu9MpoarwXHDeg4LDXw7/FFbjtPzXd3m2tACKMordgH/tree/main)

</div>

> [!WARNING]
> **Always read the live official policy before touching any target.**

[Researcher Guide](GUIDE.md) · [Do-Not-Test](directory/do-not-test.md) · [Contributing](CONTRIBUTING.md) · [Dataset](#dataset)

<a id="browse-directory"></a>

## Browse Directory

### Self-hosted Programs (3,077)

- [Global & Multi-Country Programs](directory/self-hosted/en/global.md) · 641 active · 26 passive
- [Browse by Country Index](directory/self-hosted/en/README.md) · 111 countries with active programs · 62 passive-only countries (reporting only)

Passive reporting channels (1,169 of the self-hosted total) are reporting-only contacts: **no testing authorization**.

### Platform-hosted Programs (2,011)

> Automated scraper listings from third-party platforms, unverified by VDP Atlas, and **not** counted as hand-verified self-hosted programs. Counts are records, not unique organisations.

**Submission state**: open 1,669 · paused 189 · closed 144 · invite-only 9

- [Platform Index](directory/platforms/README.md) · 15 platforms

### External Directories (5,583)

> [!WARNING]
> External references are **not hosted programs**, have **not been verified by VDP Atlas**, and are **not counted as active VDPs**. They may duplicate self-hosted records.

- [External References Index](directory/platforms/README.md#external-directories-unverified-references) · 5,583 references

<a id="dataset"></a>

## Dataset & Statistics

| Dataset | Records |
|---|---:|
| Self-hosted active VDPs & bounties | 1,908 |
| Self-hosted passive reporting channels | 1,169 |
| Platform-hosted listings (unverified) | 2,011 |
| External directory references (unverified, counted separately) | 5,583 |
| **Main directory entries (self-hosted + platform-hosted)** | 5,088 |
| Total raw records (main + external) | 10,671 |
| Self-hosted with explicit safe harbor | 500 |
| Do-Not-Test entries | 79 |

Counts are records, not deduplicated unique organisations. Platform-hosted and external records may overlap self-hosted ones.

*Platform data last synced `2026-12-12`.*

Structured JSON in [`data/`](data/) is the single source of truth; all `directory/` pages and READMEs are auto-generated (`python3 scripts/build.py .`).

```bash
python3 scripts/export.py                                 # self-hosted (default, unchanged)
python3 scripts/export.py --source hosted               # platform-hosted listings only
python3 scripts/export.py --source external             # external references only
python3 scripts/export.py --source all                  # self-hosted + hosted + external (dataset field distinguishes them)
```

`domains.txt` is only produced from self-hosted active programs; platform domains and external references are never exported as active targets.

## Researcher Resources

- [Researcher Guide & Safety Rules](GUIDE.md)
- [Do-Not-Test (79)](directory/do-not-test.md)
- [Contributing: add or verify a program](CONTRIBUTING.md)

## Safety Notice

> [!CAUTION]
> Listed here does not mean authorized to test. Read the live official policy, stay in scope, and stop if in doubt. Passive channels and external references are reporting/discovery aids only.

## License

[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](LICENSE) [![CC BY-SA 4.0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
