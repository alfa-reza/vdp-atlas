#!/usr/bin/env python3
"""Tests for self-hosted URL field semantics in scripts/validate.py."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from validate import normalize_url_for_equality, validate_all  # noqa: E402


def _program(**overrides):
    program = {
        "id": "global-example",
        "name": "Example",
        "country_code": "GLOBAL",
        "category": "company",
        "program_type": "active",
        "official_url": "https://example.com/security",
        "policy_url": None,
        "organization_url": "https://example.com/",
        "contact_url": None,
        "contact_email": None,
        "securitytxt_url": None,
        "pgp_key_url": None,
        "hall_of_fame_url": None,
        "domains": ["example.com"],
        "channels": ["email"],
        "safe_harbor": "unknown",
        "safe_harbor_evidence": None,
        "recognition": ["unknown"],
        "reward": "unknown",
        "reward_details": None,
        "languages": ["EN"],
        "restriction": None,
        "source": "vdp-atlas",
        "featured_beginner": False,
        "notes": "",
    }
    program.update(overrides)
    return program


def _validate(program):
    with tempfile.TemporaryDirectory() as tmp:
        data = pathlib.Path(tmp) / "data"
        (data / "self-hosted").mkdir(parents=True)
        (data / "countries.json").write_text(json.dumps([
            {"country_code": "GLOBAL", "slug": "global", "name": "Global"}
        ]), encoding="utf-8")
        (data / "do-not-test.json").write_text("[]", encoding="utf-8")
        (data / "self-hosted" / "global.json").write_text(
            json.dumps([program]), encoding="utf-8")
        return validate_all(data)


class UrlFieldSemanticsTest(unittest.TestCase):
    def test_distinct_policy_and_organization_urls_are_valid(self):
        errors = _validate(_program(
            policy_url="https://example.com/security/policy.pdf"))
        self.assertEqual(errors, [])

    def test_null_policy_url_is_valid(self):
        self.assertEqual(_validate(_program(policy_url=None)), [])

    def test_identical_policy_url_is_rejected(self):
        errors = _validate(_program(
            policy_url="https://example.com/security"))
        self.assertTrue(any("policy_url duplicates official_url" in e for e in errors), errors)

    def test_equivalent_policy_url_is_rejected(self):
        errors = _validate(_program(
            official_url="http://www.example.com/security/",
            policy_url="https://example.com/security"))
        self.assertTrue(any("policy_url duplicates official_url" in e for e in errors), errors)

    def test_organization_url_may_equal_homepage_official_url(self):
        errors = _validate(_program(
            official_url="https://example.com/",
            organization_url="https://example.com/"))
        self.assertEqual(errors, [])

    def test_invalid_organization_url_is_rejected(self):
        errors = _validate(_program(organization_url="example.com"))
        self.assertTrue(any("invalid organization_url" in e for e in errors), errors)

    def test_platform_organization_url_is_rejected(self):
        errors = _validate(_program(
            organization_url="https://hackerone.com/example"))
        self.assertTrue(any("organization_url points at platform host" in e for e in errors), errors)

    def test_invalid_port_policy_url_is_rejected_without_crashing(self):
        errors = _validate(_program(policy_url="https://example.com:bad/policy"))
        self.assertTrue(any("invalid policy_url" in e for e in errors), errors)

    def test_normalize_url_for_equality_preserves_path_case(self):
        self.assertNotEqual(
            normalize_url_for_equality("https://example.com/Policy"),
            normalize_url_for_equality("https://example.com/policy"))


if __name__ == "__main__":
    unittest.main()
