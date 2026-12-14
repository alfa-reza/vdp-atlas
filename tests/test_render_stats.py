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
        self.assertIn("Ask permission first.", out.splitlines()[0])

    def test_passive_marked(self):
        out = render_self_entry(self_prog(program_type="passive"), "Xland", False, "en")
        self.assertIn("inbox.svg", out.splitlines()[0])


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
        self.assertIn("stated by platform", out)
        self.assertNotIn("Safe harbor: explicit", out)
        self.assertNotIn("unknown", out.lower().split("additional information")[0])

    def test_closed_and_invite_visible_on_headline(self):
        self.assertIn("(closed)", render_hosted_entry(self.base(submission_state="closed")).splitlines()[0])
        out = render_hosted_entry(self.base(submission_state="invite_only"))
        self.assertIn("invite-only", out.splitlines()[0])
        self.assertIn("lock.svg", out.splitlines()[0])

    def test_zero_scope_is_shown(self):
        self.assertIn("Out-of-scope assets: 0", render_hosted_entry(self.base()))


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

    def test_detail_urls_are_descriptive_links_not_bare_long_urls(self):
        p = self_prog(policy_url="https://example.com/a/very/long/policy/url/path")
        out = render_self_entry(p, "Xland", False, "en")
        self.assertIn("- [Policy](https://example.com/a/very/long/policy/url/path)", out)
        self.assertNotIn("- Policy: https://", out)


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
    def test_active_and_passive_only_countries_split_and_dataset_anchor_first(self):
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
        # Split lists with dynamic counts.
        self.assertIn("Countries with active programs (1)", en)
        self.assertIn("Passive-only countries (1): reporting contacts only", en)
        self.assertIn("Negara hanya kontak pasif (1)", id_)
        # #dataset anchor precedes its heading (lands at section start).
        self.assertLess(en.index('<a id="dataset">'), en.index("## Dataset & Statistics"))
        self.assertLess(id_.index('<a id="dataset">'), id_.index("## Dataset & Statistik"))
        # No details-inside-details nesting between Browse and Dataset sections.
        browse = en.split("## Browse Directory")[1].split('<a id="dataset">')[0]
        self.assertNotIn("<details>\n<summary><strong>Self-hosted", browse)

    def test_country_page_language_switch_and_filtered_legend(self):
        import tempfile
        import build as build_mod
        countries = [
            {"country_code": "AA", "name_en": "Zululand", "name_id": "Aardvarkia", "slug": "Zululand"},
        ]
        progs = [self_prog(country_code="AA", safe_harbor="explicit", reward="paid")]
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            build_mod.build_directory(root, progs, countries, [])
            en = (root / "directory" / "self-hosted" / "en" / "Zululand.md").read_text()
            id_ = (root / "directory" / "self-hosted" / "id" / "Zululand.md").read_text()
        self.assertIn("[Bahasa Indonesia](../id/Zululand.md)", en)
        self.assertIn("[English](../en/Zululand.md)", id_)
        self.assertIn("shield-check.svg", en)  # used on this page
        self.assertNotIn("trophy.svg", en.split("## Companies")[0])  # not used here


if __name__ == "__main__":
    unittest.main()
