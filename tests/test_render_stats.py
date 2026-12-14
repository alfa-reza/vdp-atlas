import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))

from build_platforms import _chunk_key  # noqa: E402
from dataset import is_uninformative  # noqa: E402
from render import (  # noqa: E402
    alpha_anchor,
    alpha_nav,
    icon,
    legend,
    page_icons_hosted,
    page_icons_self,
    render_external_entry,
    render_hosted_entry,
    render_self_entry,
    self_entry_icons,
)
from stats import compute_stats  # noqa: E402


def self_prog(**over):
    base = {
        "name": "Example Co", "official_url": "https://example.com/security",
        "program_type": "active", "country_code": "XX", "category": "company",
        "safe_harbor": "unknown", "safe_harbor_evidence": "", "recognition": ["unknown"],
        "reward": "none", "reward_details": {"en": "", "id": ""},
        "languages": ["unknown"], "domains": [], "channels": [],
        "contact_email": "", "policy_url": "", "contact_url": "",
        "securitytxt_url": "", "pgp_key_url": "", "hall_of_fame_url": "",
        "restriction": None, "notes": {"en": "", "id": ""},
    }
    base.update(over)
    return base


class TestUninformative(unittest.TestCase):
    def test_placeholders(self):
        for v in (None, "", "  ", [], {}, "unknown", "None", "-", "N/A"):
            self.assertTrue(is_uninformative(v), v)

    def test_false_and_zero_are_information(self):
        self.assertFalse(is_uninformative(False))
        self.assertFalse(is_uninformative(0))


class TestSelfRender(unittest.TestCase):
    def test_empty_metadata_renders_bare_bullet_no_empty_details(self):
        out = render_self_entry(self_prog(), "Xland", False, "en")
        self.assertEqual(out, "- [Example Co](https://example.com/security)")
        self.assertNotIn("<details>", out)
        for bad in ("Unknown", "None", "N/A", ": -"):
            self.assertNotIn(bad, out)

    def test_icons_and_restriction_visible(self):
        p = self_prog(safe_harbor="explicit", reward="paid", recognition=["hall_of_fame"],
                      restriction={"type": "permission_first", "en": "Ask permission first.", "id": "x"})
        out = render_self_entry(p, "Xland", False, "en")
        self.assertIn("coins.svg", out.splitlines()[0])
        self.assertIn("shield-check.svg", out.splitlines()[0])
        self.assertIn("trophy.svg", out.splitlines()[0])
        self.assertIn("lock.svg", out.splitlines()[0])
        # Restriction moves to its own continuation line, still fully visible.
        self.assertEqual(out.splitlines()[1], "  - Ask permission first.")
        self.assertNotIn("<details>", out)
        self.assertNotIn("Additional information", out)

    def test_passive_marked(self):
        out = render_self_entry(self_prog(program_type="passive"), "Xland", False, "en")
        self.assertIn("inbox.svg", out.splitlines()[0])
        self.assertIn("(passive)", out.splitlines()[0])


class TestHostedRender(unittest.TestCase):
    def base(self, **over):
        e = {"name": "Hosted Co", "program_url": "https://hackerone.com/x",
             "offers_bounties": True, "reward_min": 10, "reward_max": 100, "reward_currency": "USD",
             "safe_harbor": "stated", "submission_state": "open", "scope_in_count": 3,
             "scope_out_count": 0, "country_code": "GLOBAL", "country_basis": "domain",
             "org_type": "unknown", "website": None, "policy_url": None,
             "disclosure_url": None, "contact_email": None, "managed": False}
        e.update(over)
        return e

    def test_stated_never_presented_as_explicit(self):
        out = render_hosted_entry(self.base())
        self.assertIn("shield.svg", out.splitlines()[0])
        self.assertNotIn("shield-check.svg", out)
        self.assertNotIn("explicit", out)
        self.assertNotIn("unknown", out.lower())

    def test_unknown_safe_harbor_shows_no_shield(self):
        out = render_hosted_entry(self.base(safe_harbor="unknown"))
        self.assertNotIn("shield", out)

    def test_closed_and_invite_visible_on_headline(self):
        self.assertIn("(closed)", render_hosted_entry(self.base(submission_state="closed")).splitlines()[0])
        out = render_hosted_entry(self.base(submission_state="invite_only"))
        self.assertIn("invite-only", out.splitlines()[0])
        self.assertIn("lock.svg", out.splitlines()[0])

    def test_scraper_metadata_not_shown_in_compact_list(self):
        out = render_hosted_entry(self.base())
        for gone in ("In-scope", "Out-of-scope", "reward_min", "USD", "Country:", "Organisation"):
            self.assertNotIn(gone, out)
        self.assertNotIn("<details>", out)


class TestExternalRender(unittest.TestCase):
    def test_bare_entry_has_no_details_block(self):
        e = {"name": "Ext Co", "program_url": "https://hackerone.com/ext", "website": None,
             "policy_url": None, "disclosure_url": None, "contact_email": None, "country_code": "GLOBAL"}
        out = render_external_entry(e)
        self.assertEqual(out, "- [Ext Co](https://hackerone.com/ext)")


class TestStats(unittest.TestCase):
    def test_main_entries_exclude_external(self):
        docs = [
            {"kind": "hosted", "stem": "hackerone-hosted", "synced_at": "2026-01-02",
             "entries": [{"submission_state": "open", "offers_bounties": True, "safe_harbor": "stated"}]},
            {"kind": "external", "stem": "hackerone-external", "synced_at": "2026-01-03",
             "entries": [{"submission_state": None}, {"submission_state": None}]},
        ]
        stats = compute_stats([self_prog(), self_prog(program_type="passive")], docs,
                              [{"country_code": "XX"}, {"country_code": "GLOBAL"}])
        self.assertEqual(stats["main_entries"], 3)
        self.assertEqual(stats["total_raw_records"], 5)
        self.assertEqual(stats["external_total"], 2)
        self.assertEqual(stats["latest_platform_sync"], "2026-01-03")
        self.assertEqual(stats["num_countries"], 1)


class TestChunkKey(unittest.TestCase):
    def test_keys(self):
        self.assertEqual(_chunk_key("Apple"), "a")
        self.assertEqual(_chunk_key("9lives"), "other")
        self.assertEqual(_chunk_key("Ångström"), "other")
        self.assertEqual(_chunk_key("  Apple"), "a")


class TestIconsAndLegend(unittest.TestCase):
    def test_icon_has_meaningful_alt_and_title_both_languages(self):
        en = icon("shield-check", "en")
        self.assertIn('alt="Safe harbor: explicit (verified)"', en)
        self.assertIn('title="Safe harbor: explicit (verified)"', en)
        id_ = icon("inbox", "id")
        self.assertIn('alt="Pelaporan pasif saja, tanpa izin pengujian"', id_)
        self.assertIn('title="Pelaporan pasif saja, tanpa izin pengujian"', id_)

    def test_legend_only_lists_requested_icons_and_can_be_empty(self):
        self.assertEqual(legend("en", "", icons=set()), "")
        out = legend("en", "", icons={"coins", "lock"})
        self.assertIn("coins.svg", out)
        self.assertIn("lock.svg", out)
        self.assertNotIn("trophy.svg", out)
        self.assertNotIn("inbox.svg", out)

    def test_full_legend_includes_shield_check_badge_and_chart(self):
        out = legend("en", "")
        for name in ("shield-check.svg", "badge-check.svg", "chart-column.svg", "award.svg"):
            self.assertIn(name, out)

    def test_gift_icon_not_duplicated_for_swag_plus_token_reward(self):
        p = self_prog(reward="token", recognition=["swag"])
        self.assertEqual(self_entry_icons(p).count("gift"), 1)
        out = render_self_entry(p, "Xland", False, "en")
        self.assertEqual(out.splitlines()[0].count("gift.svg"), 1)

    def test_page_icon_sets_match_entry_kinds(self):
        self.assertEqual(page_icons_self([self_prog()]), set())
        hosted = page_icons_hosted([{"offers_bounties": False, "safe_harbor": "unknown",
                                      "submission_state": "open"}])
        self.assertEqual(hosted, set())

    def test_no_per_entry_detail_metadata_in_compact_list(self):
        p = self_prog(policy_url="https://example.com/a/very/long/policy/url/path",
                      contact_email="sec@example.com", languages=["EN"], domains=["example.com"])
        out = render_self_entry(p, "Xland", False, "en")
        self.assertNotIn("very/long/policy", out)
        self.assertNotIn("sec@example.com", out)
        self.assertNotIn("<details>", out)
        self.assertEqual(out, "- [Example Co](https://example.com/security)")


class TestAlphaNav(unittest.TestCase):
    def test_nav_links_only_present_letters(self):
        nav = alpha_nav(["Apple", "banana", "9lives"])
        self.assertIn("[A](#letter-a)", nav)
        self.assertIn("[B](#letter-b)", nav)
        self.assertIn("[#](#letter-other)", nav)
        self.assertNotIn("[Z]", nav)

    def test_anchor_ids_match_nav(self):
        self.assertEqual(alpha_anchor("Apple"), '<a id="letter-a"></a>')
        self.assertEqual(alpha_anchor("9lives"), '<a id="letter-other"></a>')


class TestReadmeStructure(unittest.TestCase):
    def test_short_landing_page_and_dataset_anchor_first(self):
        import tempfile
        import build as build_mod
        countries = [
            {"country_code": "AA", "name_en": "Zululand", "name_id": "Aardvarkia", "slug": "Zululand"},
            {"country_code": "BB", "name_en": "Passivia", "name_id": "Passivia", "slug": "Passivia"},
            {"country_code": "GLOBAL", "name_en": "Global", "name_id": "Global", "slug": "global"},
        ]
        progs = [
            self_prog(country_code="AA", program_type="active"),
            self_prog(country_code="BB", program_type="passive", name="Passive Only Co"),
            self_prog(country_code="GLOBAL", program_type="active"),
        ]
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            build_mod.build_readmes(root, progs, countries, [], [])
            en = (root / "README.md").read_text()
            id_ = (root / "README-id.md").read_text()
        # Badge shows total raw records (3 synthetic records, no platform docs).
        self.assertIn("records-3-", en)
        # Country/platform lists moved to index pages; no recommendations.
        self.assertIn("](directory/self-hosted/en/README.md)", en)
        self.assertIn("](directory/self-hosted/id/README.md)", id_)
        self.assertIn("](directory/platforms/README.md)", en)
        for gone in ("Top hubs", "Beginner-friendly", "Program Ramah Pemula", "Icon legend", "Legenda ikon",
                     "Countries with active programs ("):
            self.assertNotIn(gone, en)
            self.assertNotIn(gone, id_)
        # #dataset anchor precedes its heading (lands at section start).
        self.assertLess(en.index('<a id="dataset">'), en.index("## Dataset"))
        self.assertLess(id_.index('<a id="dataset">'), id_.index("## Dataset"))
        # Left-aligned natural Markdown: no centered HTML wrapper, single alert.
        self.assertNotIn('<div align="center">', en)
        self.assertNotIn('<div align="center">', id_)
        self.assertEqual(en.count("[!CAUTION]") + en.count("[!WARNING]"), 1)
        # Landing page carries no program-list icons.
        self.assertNotIn("assets/icons", en)
        self.assertNotIn("<details>", en.split("## Directory")[1].split('<a id="dataset">')[0])

    def test_country_pages_and_indexes(self):
        import tempfile
        import build as build_mod
        countries = [
            {"country_code": "AA", "name_en": "Zululand", "name_id": "Aardvarkia", "slug": "Zululand"},
            {"country_code": "BB", "name_en": "Passivia", "name_id": "Passivia", "slug": "Passivia"},
        ]
        progs = [
            self_prog(country_code="AA", safe_harbor="explicit", reward="paid"),
            self_prog(country_code="BB", program_type="passive", name="Passive Only Co"),
        ]
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            build_mod.build_directory(root, progs, countries, [])
            en = (root / "directory" / "self-hosted" / "en" / "Zululand.md").read_text()
            id_ = (root / "directory" / "self-hosted" / "id" / "Zululand.md").read_text()
            en_idx = (root / "directory" / "self-hosted" / "en" / "README.md").read_text()
            id_idx = (root / "directory" / "self-hosted" / "id" / "README.md").read_text()
        self.assertIn("[Bahasa Indonesia](../id/Zululand.md)", en)
        self.assertIn("[English](../en/Zululand.md)", id_)
        self.assertIn("shield-check.svg", en)  # used on this page
        self.assertNotIn("trophy.svg", en.split("## Companies")[0])  # not used here
        # Compact pages: no per-entry detail folds anywhere.
        self.assertNotIn("Additional information", en)
        self.assertNotIn("Informasi tambahan", id_)
        # Country indexes split active vs passive-only, localized names.
        self.assertIn("Countries with active programs (1)", en_idx)
        self.assertIn("Passive-only countries (1): reporting contacts only", en_idx)
        self.assertIn("[Zululand](Zululand.md) | 1 | 0 |", en_idx)
        self.assertIn("[Passivia](Passivia.md) | 1 |", en_idx)
        self.assertIn("Negara dengan program aktif (1)", id_idx)
        self.assertIn("[Aardvarkia](Zululand.md) | 1 | 0 |", id_idx)


class TestHostedSplit(unittest.TestCase):
    def test_large_hosted_dataset_splits_and_small_one_does_not(self):
        import json
        import tempfile
        import build_platforms as bp_mod
        letters = "ABC"
        big = [{"name": f"{letters[i % 3]} Proj {i:04d}", "program_url": "https://h.example/x",
                "offers_bounties": False, "safe_harbor": "unknown", "submission_state": "open"} for i in range(1005)]
        small = [{"name": "Tiny Co", "program_url": "https://h.example/t", "offers_bounties": True,
                  "safe_harbor": "stated", "submission_state": "paused"}]
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            plat = root / "data" / "platforms"
            plat.mkdir(parents=True)
            (plat / "bugcrowd.json").write_text(json.dumps({"synced_at": "2026-01-01", "programs": big}))
            (plat / "tinyplatform.json").write_text(json.dumps({"synced_at": "2026-01-01", "programs": small}))
            bp_mod.build_platforms(root)
            out = root / "directory" / "platforms"
            index = (out / "bugcrowd.md").read_text()
            chunk_files = sorted(out.glob("bugcrowd-*.md"))
            total_bullets = sum(
                sum(1 for ln in f.read_text().splitlines() if ln.startswith("- ["))
                for f in chunk_files
            )
            tiny_text = (out / "tinyplatform.md").read_text()
            tiny_chunks = list(out.glob("tinyplatform-*.md"))
        # Legacy URL is now an index; every record survives in chunks.
        self.assertIn("bugcrowd-a.md", index)
        self.assertEqual([f.name for f in chunk_files], ["bugcrowd-a.md", "bugcrowd-b.md", "bugcrowd-c.md"])
        self.assertEqual(total_bullets, 1005)
        # Small dataset: single page, no split files, compact entry.
        self.assertEqual(tiny_chunks, [])
        self.assertIn("(paused)", tiny_text)
        self.assertNotIn("Additional information", tiny_text)


if __name__ == "__main__":
    unittest.main()
