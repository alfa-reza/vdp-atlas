# Third-Party Data Notices and Licenses

This repository (`vdp-atlas`) is licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** - see [LICENSE](../LICENSE).

The following third-party datasets have been incorporated (in whole or in filtered part) with compatible licenses:

## 1. disclose.io / diodb
- **Source Repository:** <https://github.com/disclose/diodb>
- **Source File:** `program-list.json`
- **Original License:** Creative Commons Zero v1.0 Universal (**CC0 1.0**) - Public Domain Dedication
- **License Compatibility:** CC0 1.0 waives copyright and database rights worldwide to the public domain, making it fully compatible with incorporation into this CC BY-SA 4.0 directory.
- **Full License Copy:** [CC0-1.0.txt](./CC0-1.0.txt)
- **Usage Notes:** Entries imported from `diodb` are marked with `"source": "diodb"`, filtered to exclude dead links, third-party bug bounty platforms, duplicates, and non-VDP pages, and retain `"safe_harbor": "unknown"` until verified against primary policy text.

## 2. ProjectDiscovery public-bugbounty-programs
- **Source Repository:** <https://github.com/projectdiscovery/public-bugbounty-programs>
- **Source File:** `src/data.yaml` (distributed as `dist/data.json`)
- **Original License:** MIT License (**MIT**) - Copyright (c) 2020 ProjectDiscovery, Inc.
- **License Compatibility:** The MIT License is permissive and permits use, modification, and redistribution provided the copyright and permission notice are retained, making it compatible with incorporation into this CC BY-SA 4.0 directory. The full notice is preserved in [public-bugbounty-programs-MIT.txt](./public-bugbounty-programs-MIT.txt).
- **Full License Copy:** [public-bugbounty-programs-MIT.txt](./public-bugbounty-programs-MIT.txt)
- **Usage Notes:** Entries imported from `public-bugbounty-programs` are marked with `"source": "public-bugbounty-programs"`, filtered to exclude third-party bug bounty platforms, duplicates already present in this directory, and pages that are not official vulnerability disclosure or security reporting pages. Every imported entry is checked against its live official page.

## 3. thesvg UI Icons
- **Source Repository:** <https://github.com/glincker/thesvg> ([thesvg.org/ui](https://thesvg.org/ui))
- **Files Used:** [`assets/icons/`](../assets/icons/) (SVG icons referenced from generated directory pages)
- **Original License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **License Compatibility:** CC BY 4.0 permits use, modification, and redistribution with attribution, making it compatible with inclusion in this CC BY-SA 4.0 directory.
- **Full License Copy:** [thesvg-ui-icons-CC-BY-4.0.md](./thesvg-ui-icons-CC-BY-4.0.md)
- **Usage Notes:** Icons by thesvg (https://thesvg.org), CC BY 4.0. The `fill` look is used with `currentColor` replaced by a fixed color per icon (modified); each SVG file retains its credit comment.
