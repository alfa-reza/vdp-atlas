import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))

from build_platforms import _chunk_key  # noqa: E402
from dataset import is_uninformative  # noqa: E402
from render import render_external_entry, render_hosted_entry, render_self_entry  # noqa: E402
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
        self.assertIn("banknote.svg", out.splitlines()[0])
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


if __name__ == "__main__":
    unittest.main()
