#!/usr/bin/env python3
"""Regression tests for collapsible-panel Markdown rendering (scripts/render.py)."""
from __future__ import annotations

import pathlib
import re
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import render  # noqa: E402


def _body_bullet_count(panel: str) -> int:
    return sum(1 for line in panel.splitlines() if line.startswith("- "))


class TestRenderPanels(unittest.TestCase):
    def _assert_panel_structure(self, out: str) -> None:
        self.assertTrue(out.startswith("<details>\n<summary>"))
        self.assertTrue(out.endswith("\n</details>"))
        self.assertIn("</summary>\n\n- ", out)
        self.assertIn("\n\n</details>", out)
        self.assertNotIn("assets/icons/", out)
        self.assertEqual(out.count("<details>"), 1)
        self.assertEqual(out.count("</details>"), 1)

    def test_self_entry_en_id_field_parity(self) -> None:
        prog = {
            "id": "id-example",
            "name": "Example Corp <Lab> & Co",
            "country_code": "ID",
            "category": "company",
            "program_type": "active",
            "official_url": "https://example.id/security",
            "policy_url": "https://example.id/policy",
            "contact_url": "https://example.id/contact",
            "contact_email": "security@example.id",
            "securitytxt_url": "https://example.id/.well-known/security.txt",
            "pgp_key_url": "https://example.id/pgp.asc",
            "hall_of_fame_url": "https://example.id/hof",
            "domains": ["example.id"],
            "channels": ["email", "form"],
            "languages": ["ID", "EN"],
            "safe_harbor": "partial",
            "safe_harbor_evidence": "Good-faith testing is protected.",
            "reward": "paid",
            "reward_details": {"en": "Up to $500", "id": "Hingga $500"},
            "recognition": ["hall_of_fame", "certificate"],
            "restriction": {"type": "other", "en": "NDA required", "id": "Wajib NDA"},
            "featured_beginner": False,
            "source": "vdp-atlas",
            "notes": {"en": "Response in 5 days.", "id": "Respons dalam 5 hari."},
        }
        en = render.render_self_entry(prog, "Indonesia", False, "en")
        id_ = render.render_self_entry(prog, "Indonesia", False, "id")

        self._assert_panel_structure(en)
        self._assert_panel_structure(id_)
        self.assertEqual(_body_bullet_count(en), _body_bullet_count(id_))

        # Summary escapes HTML and carries text labels (no icon-only info).
        en_summary = en.splitlines()[1]
        id_summary = id_.splitlines()[1]
        self.assertIn("Example Corp &lt;Lab&gt; &amp; Co", en_summary)
        self.assertIn("Paid bounty", en_summary)
        self.assertIn("Bounty berbayar", id_summary)
        self.assertIn("restricted", en_summary)
        self.assertIn("terbatas", id_summary)
        self.assertIn("Up to $500", en)
        self.assertIn("Hingga $500", id_)
        self.assertIn("Wajib NDA", id_)
        self.assertIn("Respons dalam 5 hari.", id_)

    def test_self_entry_passive_tag(self) -> None:
        prog = {
            "id": "id-csirt",
            "name": "Example CSIRT",
            "category": "national_government",
            "program_type": "passive",
            "official_url": "https://csirt.example.id",
            "channels": ["email"],
            "languages": ["ID"],
            "safe_harbor": "none",
            "recognition": ["none"],
            "reward": "none",
            "source": "vdp-atlas",
            "notes": "",
        }
        en = render.render_self_entry(prog, "Indonesia", False, "en")
        id_ = render.render_self_entry(prog, "Indonesia", False, "id")
        self.assertIn(" · passive</summary>", en)
        self.assertIn(" · pasif</summary>", id_)

    def test_hosted_entry_formats_tables_scope_and_omits_volatile_keys(self) -> None:
        entry = {
            "id": "h1-hosted-1080",
            "name": "Airbnb & Hosts",
            "program_url": "https://hackerone.com/airbnb",
            "website": "https://www.airbnb.com",
            "country_code": "GLOBAL",
            "country_basis": "domain",
            "org_type": "unknown",
            "offers_bounties": True,
            "reward_min": 250,
            "reward_max": 25000,
            "reward_currency": "USD",
            "safe_harbor": "unknown",
            "scope_in_count": 2,
            "scope_out_count": None,
            "submission_state": "open",
            "managed": False,
            "platform_data": {
                "handle": "airbnb",
                "base_bounty": 0,
                "bounty_table": [{"low": 250, "medium": 5000, "high": 17999, "critical": 25000}],
                "reward_ranges": [
                    {
                        "group_name": "In Scope",
                        "tiers": {"1": {"min": 1000, "max": 2000}, "2": {"min": 500, "max": 500}},
                    }
                ],
                "logo_url": "https://example.com/logo.png",
                "statistics": {"reports_total": 99},
                "updated_at": "2026-12-30T00:00:00Z",
                "participants_count": 42,
            },
        }
        scope = {
            "in_scope": [
                {"target": "a.example.com", "type": "url"},
                {"target": "api.example.com", "type": "api"},
            ],
            "out_of_scope": [],
        }
        out = render.render_hosted_entry(
            entry,
            scope_data=scope,
            scope_sidecar_link="../../data/platforms/scopes/hackerone-hosted.json",
        )
        self._assert_panel_structure(out)
        summary = out.splitlines()[1]
        self.assertIn("Airbnb &amp; Hosts", summary)
        self.assertIn("bounty 250-25,000 USD", summary)
        self.assertIn("scope 2 in", summary)
        self.assertNotIn("? out", summary)
        self.assertIn("open", summary)

        self.assertIn("- Safe harbor: unknown (verify on the platform)", out)
        self.assertIn("- Managed: no", out)
        self.assertIn("- Base bounty: 0", out)
        self.assertIn("- Bounty table: low 250, medium 5,000, high 17,999, critical 25,000 USD", out)
        self.assertIn("- Reward ranges: In Scope: P1 1,000-2,000, P2 500 USD", out)
        self.assertIn("api: 1, url: 1", out)
        self.assertIn("[scope sidecar](../../data/platforms/scopes/hackerone-hosted.json)", out)
        # Volatile/UI-only keys are omitted.
        for omitted in ("Logo url", "Statistics", "Updated at", "Participants count"):
            self.assertNotIn(omitted, out)

    def test_external_entry_panel(self) -> None:
        entry = {
            "name": "Openclass",
            "program_url": "https://hackerone.com/openclass",
            "website": "https://example.org",
            "country_code": "US",
            "country_basis": "domain",
            "policy_url": "https://example.org/policy",
            "disclosure_url": "https://example.org/disclosure",
            "contact_email": "sec@example.org",
            "platform_data": {"team_handle": "openclass"},
        }
        out = render.render_external_entry(entry)
        self._assert_panel_structure(out)
        summary = out.splitlines()[1]
        for token in ("Openclass", "US", "policy", "disclosure", "contact"):
            self.assertIn(token, summary)
        self.assertIn("- Policy: https://example.org/policy", out)
        self.assertIn("- Disclosure: https://example.org/disclosure", out)
        self.assertIn("- Email: sec@example.org", out)
        self.assertIn("- Team handle: openclass", out)
        self.assertIsNone(re.search(r"<img\b", out))


if __name__ == "__main__":
    unittest.main()
