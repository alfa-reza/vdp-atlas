#!/usr/bin/env python3
"""Regression tests for collapsible-panel Markdown rendering and directory indexes."""
from __future__ import annotations

import pathlib
import re
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import build  # noqa: E402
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

    def test_self_entry_en_id_field_parity_and_separate_urls(self) -> None:
        prog = {
            "id": "id-example",
            "name": "Example Corp <Lab> & Co",
            "country_code": "ID",
            "category": "company",
            "program_type": "active",
            "organization_url": "https://example.id/",
            "policy_url": "https://example.id/security/",
            "program_url": "https://example.id/security",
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
            "source": "vdp-atlas",
            "notes": {"en": "Response in 5 days.", "id": "Respons dalam 5 hari."},
        }
        en = render.render_self_entry(prog, "Indonesia", False, "en")
        id_ = render.render_self_entry(prog, "Indonesia", False, "id")

        self._assert_panel_structure(en)
        self._assert_panel_structure(id_)
        self.assertEqual(_body_bullet_count(en), _body_bullet_count(id_))

        # All explicit URL roles are preserved, including policy/contact overlap.
        self.assertIn("- Organization homepage: https://example.id/\n", en)
        self.assertIn("- Program: https://example.id/security\n", en)
        self.assertIn("- Policy: https://example.id/security/\n", en)
        self.assertIn("- Situs organisasi: https://example.id/\n", id_)
        self.assertIn("- Program: https://example.id/security\n", id_)
        self.assertIn("- Kebijakan: https://example.id/security/\n", id_)
        self.assertLess(en.index("- Policy:"), en.index("- Program:"))
        self.assertNotIn("Official URL", en)

        # Summary carries provenance + escaped HTML + localized text labels.
        en_summary = en.splitlines()[1]
        id_summary = id_.splitlines()[1]
        self.assertIn("Example Corp &lt;Lab&gt; &amp; Co", en_summary)
        self.assertIn("self-hosted", en_summary)
        self.assertIn("active", en_summary)
        self.assertIn("aktif", id_summary)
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
            "policy_url": "https://csirt.example.id",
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
        self.assertIn(" · self-hosted · passive</summary>", en)
        self.assertIn(" · self-hosted · pasif</summary>", id_)

    def test_hosted_entry_tables_scope_humanize_and_omit_noise(self) -> None:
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
                "is_paused": False,
                "brief_url": "/engagements/airbnb",
                "bounty_table": [{"low": 250, "medium": 5000, "high": 17999, "critical": 25000}],
                "reward_ranges": [
                    {
                        "group_name": "In Scope",
                        "tiers": {"1": {"min": 1000, "max": 2000}, "2": {"min": 500, "max": 500}},
                    }
                ],
                "rewards": [
                    {
                        "asset_type": "smart_contract",
                        "severity": "critical",
                        "min_reward": 10000,
                        "max_reward": 50000,
                    }
                ],
                "eligibility_criteria": ["no_ofac_sdn"],
                "poc_per_type_and_severity": ["websites_and_applications - critical"],
                "responsible_publication_category": "category_2",
                "kyc": True,
                "team_state": "public_mode",
                "launch_date": "2024-07-30T16:00:00Z",
                "known_issues": [{"id": 1530, "description": "Known bug"}],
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
        self.assertIn("open", summary)
        self.assertIn("bounty 250-25,000 USD", summary)
        self.assertIn("scope 2 in", summary)
        self.assertNotIn("? out", summary)

        # Compact HTML reward tables rendered cleanly.
        self.assertIn("<table><thead><tr><th>Severity</th><th>Reward</th></tr></thead>", out)
        self.assertIn("<td>Low</td><td>250 USD</td>", out)
        self.assertIn("<td>Critical</td><td>25,000 USD</td>", out)
        self.assertIn("<table><thead><tr><th>Group</th><th>Tier</th><th>Reward</th></tr></thead>", out)
        self.assertIn("<td>In Scope</td><td>P1</td><td>1,000-2,000 USD</td>", out)
        self.assertIn("<table><thead><tr><th>Asset type</th><th>Severity</th><th>Reward</th></tr></thead>", out)
        self.assertIn("<td>smart contract</td><td>Critical</td><td>10,000-50,000 USD</td>", out)

        # Humanized labels, comma-free IDs, trimmed dates, exact lookup key.
        self.assertIn("no OFAC SDN", out)
        self.assertIn("websites and applications - critical", out)
        self.assertIn("category 2", out)
        self.assertIn("- KYC: yes", out)
        self.assertIn("- Team state: Public", out)
        self.assertNotIn("public_mode", out)
        self.assertIn("- Launch date: 2024-07-30", out)
        self.assertIn("id: 1530", out)
        self.assertNotIn("id: 1,530", out)
        self.assertIn('key `scopes["h1-hosted-1080"]`', out)
        self.assertIn("[platform-wide JSON snapshot](../../data/platforms/scopes/hackerone-hosted.json)", out)

        # Unknown safe harbor and omitted/volatile/dead keys are not printed.
        for omitted in (
            "Safe harbor: unknown",
            "Base bounty",
            "Is paused",
            "Brief url",
            "Logo url",
            "Statistics",
            "Updated at",
            "Participants count",
        ):
            self.assertNotIn(omitted, out)

    def test_hosted_entry_missing_and_mismatched_sidecar(self) -> None:
        base = {
            "id": "bb-test",
            "name": "TestProg",
            "program_url": "https://example.com/prog",
            "scope_in_count": 3,
            "scope_out_count": 1,
            "submission_state": "open",
        }
        missing = render.render_hosted_entry(
            base,
            scope_data=None,
            scope_sidecar_link="../../data/platforms/scopes/bb.json",
        )
        self.assertIn('no snapshot record for key `scopes["bb-test"]`', missing)

        mismatched = render.render_hosted_entry(
            base,
            scope_data={"in_scope": [{"target": "a", "type": "url"}], "out_of_scope": []},
            scope_sidecar_link="../../data/platforms/scopes/bb.json",
        )
        self.assertIn("snapshot count differs (1 in / 0 out)", mismatched)

    def test_external_entry_provenance_dedup_and_distinct_ids(self) -> None:
        entry = {
            "name": "ABB",
            "program_url": "https://hackerone.com/abbgroupnews",
            "website": "https://www.abb.com",
            "country_code": "US",
            "country_basis": "domain",
            "policy_url": "https://example.org/policy",
            "disclosure_url": "https://example.org/policy/",
            "contact_email": "sec@example.org",
            "platform_data": {
                "external_program_handle": "abbgroupnews",
                "external_program_id": "2192",
                "external_program_name": "ABB",
                "team_handle": "abbgroupnews",
                "team_id": "5094",
                "team_name": "ABB",
            },
        }
        out = render.render_external_entry(entry)
        self._assert_panel_structure(out)
        summary = out.splitlines()[1]
        for token in ("ABB", "unverified external ref", "US", "policy", "contact"):
            self.assertIn(token, summary)
        self.assertNotIn("disclosure", summary)
        self.assertIn("- Program (external ref): https://hackerone.com/abbgroupnews", out)
        self.assertIn("- Policy: https://example.org/policy\n", out)
        self.assertIn("- Disclosure: https://example.org/policy/\n", out)
        self.assertNotIn("Policy / Disclosure", out)
        self.assertIn("- External program ID: 2192", out)
        self.assertIn("- Team ID: 5094", out)
        self.assertNotIn("- External program name:", out)
        self.assertNotIn("- Team name:", out)
        self.assertNotIn("- Team handle:", out)
        self.assertIsNone(re.search(r"<img\b", out))


class TestAlphaIndexAndBuilder(unittest.TestCase):
    def test_alpha_nav_places_hash_last(self) -> None:
        nav = render.alpha_nav(["1win", "Zeta", "Alpha", "#foo"])
        self.assertEqual(nav, "[A](#letter-a) · [Z](#letter-z) · [#](#letter-other)")

    def test_shared_alpha_index_variants(self) -> None:
        idx = render.render_alpha_index(
            "Test Index",
            "[Home](../../README.md)",
            "**10 items** split alphabetically.",
            "test",
            [("a", 8), ("other", 2)],
            ("Bucket", "Entries"),
        )
        text = "\n".join(idx)
        self.assertIn("# Test Index", text)
        self.assertIn("> [!NOTE]\n> **10 items** split alphabetically.", text)
        self.assertIn("| Bucket | Entries |", text)
        self.assertIn("| [A](test-a.md) | 8 |", text)
        self.assertIn("| [#](test-other.md) | 2 |", text)

    def test_country_and_split_global_titles_and_jumps(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            countries = [
                {"country_code": "ID", "slug": "Indonesia", "name_en": "Indonesia", "name_id": "Indonesia"},
                {
                    "country_code": "GLOBAL",
                    "slug": "global",
                    "name_en": "Global & Multi-Country Programs",
                    "name_id": "Program Global & Lintas Negara",
                },
            ]
            dnt = [
                {
                    "id": "dnt-1",
                    "entity": "Do Not Test Example",
                    "country_code": "ID",
                    "category": "testing_prohibited",
                    "source_url": "https://example.invalid",
                    "summary_en": "Testing prohibited.",
                    "summary_id": "Pengujian dilarang.",
                    "last_checked": "2026-12-31",
                }
            ]
            programs = [
                {
                    "id": "id-active",
                    "name": "Acme ID",
                    "country_code": "ID",
                    "category": "company",
                    "program_type": "active",
                    "policy_url": "https://acme.id/security",
                    "channels": ["email"],
                    "languages": ["ID"],
                    "safe_harbor": "none",
                    "recognition": ["none"],
                    "reward": "none",
                    "source": "vdp-atlas",
                    "notes": {"en": "", "id": ""},
                },
                {
                    "id": "global-a1",
                    "name": "Alpha Global",
                    "country_code": "GLOBAL",
                    "category": "company",
                    "program_type": "active",
                    "policy_url": "https://alpha.example/security",
                    "channels": ["email"],
                    "languages": ["EN"],
                    "safe_harbor": "none",
                    "recognition": ["none"],
                    "reward": "none",
                    "source": "vdp-atlas",
                    "notes": {"en": "", "id": ""},
                },
                {
                    "id": "global-a2",
                    "name": "Apache Test",
                    "country_code": "GLOBAL",
                    "category": "open_source",
                    "program_type": "passive",
                    "policy_url": "https://apache.example/security",
                    "channels": ["email"],
                    "languages": ["EN"],
                    "safe_harbor": "none",
                    "recognition": ["none"],
                    "reward": "none",
                    "source": "vdp-atlas",
                    "notes": {"en": "", "id": ""},
                },
                {
                    "id": "global-other",
                    "name": "1Password Test",
                    "country_code": "GLOBAL",
                    "category": "company",
                    "program_type": "active",
                    "policy_url": "https://1p.example/security",
                    "channels": ["email"],
                    "languages": ["EN"],
                    "safe_harbor": "none",
                    "recognition": ["none"],
                    "reward": "none",
                    "source": "vdp-atlas",
                    "notes": {"en": "", "id": ""},
                },
            ]
            for lang in ("en", "id"):
                loc = root / "locales" / lang
                loc.mkdir(parents=True, exist_ok=True)
                src_ui = pathlib.Path(__file__).resolve().parent.parent / "locales" / lang / "ui.json"
                (loc / "ui.json").write_text(src_ui.read_text(encoding="utf-8"), encoding="utf-8")

            orig_threshold = build.SELF_SPLIT_THRESHOLD
            try:
                build.SELF_SPLIT_THRESHOLD = 1
                build.build_directory(root, programs, countries, dnt)
            finally:
                build.SELF_SPLIT_THRESHOLD = orig_threshold

            en_id_md = (root / "directory/self-hosted/en/Indonesia.md").read_text(encoding="utf-8")
            id_id_md = (root / "directory/self-hosted/id/Indonesia.md").read_text(encoding="utf-8")
            self.assertEqual(en_id_md.splitlines()[0], "# Indonesia")
            self.assertEqual(id_id_md.splitlines()[0], "# Indonesia")

            en_glob = (root / "directory/self-hosted/en/global.md").read_text(encoding="utf-8")
            id_glob = (root / "directory/self-hosted/id/global.md").read_text(encoding="utf-8")
            self.assertEqual(en_glob.splitlines()[0], "# Global & Multi-Country Programs")
            self.assertEqual(id_glob.splitlines()[0], "# Program Global & Lintas Negara")
            self.assertIn("| Bucket | Total | Active | Passive |", en_glob)
            self.assertIn("| Kelompok | Total | Aktif | Pasif |", id_glob)
            self.assertIn("| [A](global-a.md) | 2 | 1 | 1 |", en_glob)
            self.assertIn("| [#](global-other.md) | 1 | 1 | 0 |", en_glob)

            en_glob_a = (root / "directory/self-hosted/en/global-a.md").read_text(encoding="utf-8")
            id_glob_a = (root / "directory/self-hosted/id/global-a.md").read_text(encoding="utf-8")
            self.assertEqual(en_glob_a.splitlines()[0], "# Global & Multi-Country Programs: A (2)")
            self.assertEqual(id_glob_a.splitlines()[0], "# Program Global & Lintas Negara: A (2)")
            # Category shortcuts restored on multi-category letter page.
            self.assertIn("[Companies & platforms (1)](#companies--platforms-1)", en_glob_a)
            self.assertIn("[Open-source & infrastructure (1)](#open-source--infrastructure-1)", en_glob_a)

            en_glob_other = (root / "directory/self-hosted/en/global-other.md").read_text(encoding="utf-8")
            self.assertEqual(en_glob_other.splitlines()[0], "# Global & Multi-Country Programs: # (1)")


if __name__ == "__main__":
    unittest.main()
