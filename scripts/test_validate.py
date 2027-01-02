#!/usr/bin/env python3
"""Tests for independent URL field semantics and primary-link rendering."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from render import primary_independent_link  # noqa: E402
from validate import normalize_url_for_equality, validate_all  # noqa: E402


def _program(**overrides):
    program = {
        "id": "global-example",
        "name": "Example",
        "country_code": "GLOBAL",
        "category": "company",
        "program_type": "active",
        "organization_url": "https://example.com/",
        "policy_url": "https://example.com/security/policy",
        "program_url": None,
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
        "notes": "",
    }
    program.update(overrides)
    return program


def _validate(programs, dnt=None):
    if isinstance(programs, dict):
        programs = [programs]
    with tempfile.TemporaryDirectory() as tmp:
        data = pathlib.Path(tmp) / "data"
        (data / "independent").mkdir(parents=True)
        (data / "countries.json").write_text(json.dumps([
            {"country_code": "GLOBAL", "slug": "global", "name": "Global"}
        ]), encoding="utf-8")
        (data / "do-not-test.json").write_text(json.dumps(dnt or []), encoding="utf-8")
        (data / "independent" / "global.json").write_text(
            json.dumps(programs), encoding="utf-8")
        return validate_all(data)


class UrlFieldSemanticsTest(unittest.TestCase):
    def test_policy_program_and_organization_urls_are_valid(self):
        errors = _validate(_program(
            program_url="https://example.com/security"))
        self.assertEqual(errors, [])

    def test_null_policy_and_program_urls_are_valid_with_contact(self):
        errors = _validate(_program(
            policy_url=None,
            contact_url="https://example.com/contact"))
        self.assertEqual(errors, [])

    def test_program_url_duplicating_policy_is_rejected(self):
        errors = _validate(_program(
            program_url="https://example.com/security/policy"))
        self.assertTrue(
            any("program_url duplicates policy_url" in e for e in errors), errors)

    def test_equivalent_program_url_duplicate_is_rejected(self):
        errors = _validate(_program(
            policy_url="https://example.com/security",
            program_url="http://www.example.com/security/"))
        self.assertTrue(
            any("program_url duplicates policy_url" in e for e in errors), errors)

    def test_policy_and_contact_may_be_the_same_page(self):
        errors = _validate(_program(
            contact_url="https://example.com/security/policy"))
        self.assertEqual(errors, [])

    def test_shared_organization_homepage_is_not_a_duplicate(self):
        first = _program(id="global-example-one")
        second = _program(
            id="global-example-two",
            policy_url="https://example.com/security/other-policy")
        self.assertEqual(_validate([first, second]), [])

    def test_duplicate_full_link_set_is_rejected(self):
        first = _program(id="global-example-one")
        second = _program(id="global-example-two")
        errors = _validate([first, second])
        self.assertTrue(
            any("duplicate program link set" in e for e in errors), errors)

    def test_entry_without_any_direct_link_is_rejected(self):
        errors = _validate(_program(
            organization_url=None, policy_url=None))
        self.assertTrue(any("must provide" in e for e in errors), errors)

    def test_invalid_organization_url_is_rejected(self):
        errors = _validate(_program(organization_url="example.com"))
        self.assertTrue(any("invalid organization_url" in e for e in errors), errors)

    def test_platform_program_url_is_rejected(self):
        errors = _validate(_program(
            program_url="https://hackerone.com/example"))
        self.assertTrue(
            any("program_url points at platform host" in e for e in errors), errors)

    def test_invalid_port_policy_url_is_rejected_without_crashing(self):
        errors = _validate(_program(policy_url="https://example.com:bad/policy"))
        self.assertTrue(any("invalid policy_url" in e for e in errors), errors)

    def test_normalize_url_for_equality_preserves_path_case_and_fragment(self):
        self.assertNotEqual(
            normalize_url_for_equality("https://example.com/Policy"),
            normalize_url_for_equality("https://example.com/policy"))
        self.assertNotEqual(
            normalize_url_for_equality("https://example.com/cert#contact"),
            normalize_url_for_equality("https://example.com/cert#policy"))


class DoNotTestDomainsTest(unittest.TestCase):
    def warning(self, **overrides):
        record = {
            "id": "global-example-warning",
            "entity": "Example",
            "country_code": "GLOBAL",
            "category": "no_safe_harbor",
            "summary": "No public testing authorization.",
            "source_url": "https://hackerone.com/example",
            "domains": ["example.com"],
            "last_checked": "2026-12-08",
        }
        record.update(overrides)
        return record

    def test_domain_and_evidence_host_may_differ(self):
        self.assertEqual(_validate([], [self.warning()]), [])

    def test_empty_array_is_valid_for_unknown_coverage(self):
        self.assertEqual(_validate([], [self.warning(domains=[])]), [])

    def test_missing_array_is_rejected(self):
        record = self.warning()
        del record["domains"]
        errors = _validate([], [record])
        self.assertTrue(any("domains must be an explicit array" in e for e in errors), errors)

    def test_invalid_domain_values_are_rejected(self):
        for domains in [None, "example.com", ["https://example.com"], ["*.example.com"],
                        ["Example.com"], ["example.com", "example.com"], [123]]:
            with self.subTest(domains=domains):
                errors = _validate([], [self.warning(domains=domains)])
                self.assertTrue(any("domains must be an explicit array" in e for e in errors), errors)


class PrimaryIndependentLinkTest(unittest.TestCase):
    def test_policy_is_preferred(self):
        program = _program(
            program_url="https://example.com/security",
            contact_url="https://example.com/contact")
        self.assertEqual(
            primary_independent_link(program), "https://example.com/security/policy")

    def test_program_then_contact_then_securitytxt(self):
        self.assertEqual(
            primary_independent_link(_program(
                policy_url=None,
                program_url="https://example.com/security",
                contact_url="https://example.com/contact")),
            "https://example.com/security")
        self.assertEqual(
            primary_independent_link(_program(
                policy_url=None,
                contact_url="https://example.com/contact",
                securitytxt_url="https://example.com/.well-known/security.txt")),
            "https://example.com/contact")
        self.assertEqual(
            primary_independent_link(_program(
                policy_url=None,
                securitytxt_url="https://example.com/.well-known/security.txt")),
            "https://example.com/.well-known/security.txt")

    def test_email_only_and_organization_fallback(self):
        self.assertEqual(
            primary_independent_link(_program(
                policy_url=None, contact_email="security@example.com")),
            "mailto:security@example.com")
        self.assertEqual(
            primary_independent_link(_program(policy_url=None)),
            "https://example.com/")


if __name__ == "__main__":
    unittest.main()
