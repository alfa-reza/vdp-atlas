"""Shared helpers for recognising third-party bug-bounty / VDP platform hosts.

The host list below is the authoritative denylist originally used by the one-off
platform purge on 2026-12-10. Its current consumers are
``scripts/validate.py`` and ``scripts/export.py`` (plus any later wave that
needs to tell a platform program apart from an organisation's own
website).

``raw.githubusercontent.com`` is part of the list because it is a shared hosting
platform, not an organisation site, but callers may treat it as a reporting
exception (RAW_EXCEPTION) when an entry legitimately points at a raw security
policy file. That exception is decided by the caller, not by this module.
"""

from urllib.parse import urlparse

PLATFORM_DOMAINS = [
    "hackerone.com",
    "bugcrowd.com",
    "intigriti.com",
    "yeswehack.com",
    "hackenproof.com",
    "synack.com",
    "immunefi.com",
    "huntr.dev",
    "huntr.com",
    "cobalt.io",
    "yogosha.com",
    "zerocopter.com",
    "federacy.com",
    "openbugbounty.org",
    "bugbase.in",
    "bugbase.ai",
    "gobugfree.com",
    "signalfisher.com",
    "secuna.io",
    "whitehub.net",
    "hackaflag.com.br",
    "bugbountyhq.com",
    "safehats.com",
    "bountyfactory.io",
    "vulnerability-lab.com",
    "inspectiv.com",
    "bugv.io",
    "bugbounty.ch",
    "compass-security.com",
    "encryptsec.com",
    "iraqbugbounty.com",
    "bugbounty.fyi",
    "hackzar.com",
    "raw.githubusercontent.com",
]


def host_of_url(url):
    """Return the lowercase hostname of ``url`` (None when empty/unparsable)."""
    if not url:
        return None
    try:
        host = urlparse(url).hostname
    except ValueError:
        return None
    return host.lower() if host else None


def is_platform_host(host):
    """True when ``host`` is one of PLATFORM_DOMAINS (or a subdomain of one).

    Matching is case-insensitive and a leading ``www.`` is stripped first.
    """
    if not host:
        return False
    host = host.lower()
    if host.startswith("www."):
        host = host[4:]
    return any(host == domain or host.endswith("." + domain) for domain in PLATFORM_DOMAINS)
