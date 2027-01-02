"""Per-platform validator modules, mirroring ``schema/platforms/``.

Each module declares PLATFORM, REQUIRED keys, check_v2/check_v3 field
checks, scope-asset extras, and check_asset. Adding a platform means adding
one module here and registering it in _MODULES below (plus its schema).
"""
from . import bugbase, bugbop, bugbountych, bugcrowd, core, gobugfree, hackenproof
from . import hackerone_external, hackerone_platform, immunefi, intigriti, issuehunt
from . import redstorm, secuna, standoff365, whitehub, yeswehack

_MODULES = (
    hackerone_platform, hackerone_external, bugcrowd, intigriti, yeswehack, immunefi,
    hackenproof, standoff365, issuehunt, bugbase, bugbountych, gobugfree, bugbop,
    whitehub, redstorm, secuna,
)

core.REGISTRY = {m.PLATFORM: m for m in _MODULES}
core.PLATFORMS = set(core.REGISTRY)
core.PER_PLATFORM_PLATFORMS = {m.PLATFORM for m in _MODULES if hasattr(m, "check_v2")}
core.RECONCILED_PLATFORMS = {m.PLATFORM for m in _MODULES if hasattr(m, "RECONCILED_REQUIRED")}
core.PLATFORM_DATA_REQUIRED = {m.PLATFORM: m.REQUIRED for m in _MODULES}
core.PLATFORM_DATA_RECONCILED_REQUIRED = {
    m.PLATFORM: m.RECONCILED_REQUIRED for m in _MODULES if hasattr(m, "RECONCILED_REQUIRED")
}
core.SCOPE_ASSET_EXTRA_FIELDS = {
    m.PLATFORM: m.ASSET_EXTRA for m in _MODULES if hasattr(m, "ASSET_EXTRA")
}
core.SCOPE_ASSET_REQUIRED_EXTRA_FIELDS = {
    m.PLATFORM: m.ASSET_REQUIRED_EXTRA for m in _MODULES if hasattr(m, "ASSET_REQUIRED_EXTRA")
}
core.SCOPE_ASSET_RECONCILED_EXTRA_FIELDS = {
    m.PLATFORM: m.ASSET_EXTRA_V3 for m in _MODULES if hasattr(m, "ASSET_EXTRA_V3")
}
core.SCOPE_ASSET_RECONCILED_REQUIRED_EXTRA_FIELDS = {
    k: set(v) for k, v in core.SCOPE_ASSET_RECONCILED_EXTRA_FIELDS.items()
}
YESWEHACK_ASSET_VALUES = yeswehack.YESWEHACK_ASSET_VALUES
