"""Offline unit tests: mocked transport, no live calls."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from gate.core import (Claim, Hit, apply_classifications, matched_terms,
                       prior_art_axis, run_checker, run_gate, value_variants,
                       SourceResult)


def claim(**kw):
    base = dict(id="t", title="T", statement="S", claim_date="2026-12-16",
                identifiers=["A263107"], values=["4451211"],
                terms=["A263107 counterexample"])
    base.update(kw)
    return Claim(**base)


def transport_ok(url, accept="application/json"):
    if "search/repositories" in url:
        return 200, json.dumps({"total_count": 0, "incomplete_results": False, "items": []})
    if "search/commits" in url:
        return 200, json.dumps({"total_count": 0, "incomplete_results": False, "items": []})
    if "gitlab" in url:
        return 200, "[]"
    if "oeis" in url:
        return 200, "[]"
    if "arxiv" in url:
        return 200, ('<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"></feed>')
    if "zenodo" in url:
        return 200, json.dumps({"hits": {"hits": []}})
    if "crossref" in url:
        return 200, json.dumps({"message": {"items": []}})
    if "/readme" in url:
        return 200, "# readme\nrough notes, presented as is, without warranty\n"
    return 404, "not found"


class TestVariants(unittest.TestCase):
    def test_value_variants(self):
        v = value_variants("4451211")
        self.assertIn("4,451,211", v)
        self.assertIn("4 451 211", v)

    def test_unicode_minus_matches(self):
        c = claim(values=["23u-1"], identifiers=[])
        self.assertIn("value:23u-1", matched_terms(c, "S=23u−1 for u>=8"))

    def test_comma_value_matches(self):
        self.assertIn("value:4451211", matched_terms(claim(), "n = 4,451,211"))


class TestVerdict(unittest.TestCase):
    def ok_sources(self):
        return [SourceResult("github_repositories", status="ok")]

    def test_clean_when_complete_and_no_hits(self):
        axis = prior_art_axis(claim(), self.ok_sources(), [])
        self.assertEqual(axis["axis"], "NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN")

    def test_rate_limit_fails_closed(self):
        src = [SourceResult("github_commits", status="error", http_status=429)]
        axis = prior_art_axis(claim(), src, [])
        self.assertEqual(axis["axis"], "UNRESOLVED_INCOMPLETE_SEARCH")

    def test_incomplete_results_fails_closed(self):
        src = [SourceResult("github_commits", status="ok", incomplete=True)]
        axis = prior_art_axis(claim(), src, [])
        self.assertEqual(axis["axis"], "UNRESOLVED_INCOMPLETE_SEARCH")

    def test_unclassified_exact_hit_blocks_clean(self):
        h = Hit("github_repositories", "x/A263107", "https://github.com/x/y",
                "2026-07-27", "created", "A263107 zero 4451211")
        h.matched = matched_terms(claim(), h.title + h.snippet)
        axis = prior_art_axis(claim(), self.ok_sources(), [h])
        self.assertEqual(axis["axis"], "UNRESOLVED_INCOMPLETE_SEARCH")

    def test_human_confirmed_prior(self):
        h = Hit("github_repositories", "EgorcaA/sun", "https://github.com/EgorcaA/sun",
                "2026-07-27", "created", "A263107 4451211")
        h.matched = matched_terms(claim(), h.title + h.snippet)
        c = claim(classifications=[{
            "match_url_contains": "EgorcaA/sun", "relation": "EXACT_PRIOR",
            "rationale": "same zero, earlier"}])
        apply_classifications(c, [h])
        axis = prior_art_axis(c, self.ok_sources(), [h])
        self.assertEqual(axis["axis"], "PRIOR_CLAIM_FOUND")

    def test_same_value_different_problem_not_prior(self):
        c = claim(identifiers=["A999999"], values=["58"])
        h = Hit("crossref", "58 ways", "https://doi.org/x", "2020-01-01",
                "published", "58")
        h.matched = matched_terms(c, h.title)
        axis = prior_art_axis(c, self.ok_sources(), [h])
        self.assertEqual(axis["axis"], "NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN")

    def test_own_repo_excluded_but_listed(self):
        c = claim(own_repos=["me/a263107"])
        h = Hit("github_repositories", "me/a263107",
                "https://github.com/me/a263107", "2026-12-16", "created",
                "A263107 4451211")
        h.matched = matched_terms(c, h.title + h.snippet)
        apply_classifications(c, [h])
        self.assertEqual(h.relation, "OWN_WORK")
        self.assertTrue(h.excluded)
        axis = prior_art_axis(c, self.ok_sources(), [h])
        self.assertEqual(axis["axis"], "NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN")

    def test_later_hit_does_not_block(self):
        h = Hit("github_repositories", "copy/A263107",
                "https://github.com/copy/a", "2026-12-20", "created",
                "A263107 4451211")
        h.matched = matched_terms(claim(), h.title + h.snippet)
        apply_classifications(claim(), [h])
        self.assertEqual(h.suggested_relation, "LATER_THAN_CLAIM")


class TestChecker(unittest.TestCase):
    def test_exit0_wrong_output_fails(self):
        c = claim(checker={"command": ["python3", "-c", "print('nope')"],
                           "expected_substrings": ["a(4451211)=0"]})
        self.assertEqual(run_checker(c)["axis"], "CHECKER_FAILED")

    def test_pass_unattested_alignment(self):
        c = claim(checker={"command": ["python3", "-c", "print('a(4451211)=0')"],
                           "expected_substrings": ["a(4451211)=0"]})
        self.assertEqual(run_checker(c)["axis"],
                         "CHECKER_PASSED_BUT_ALIGNMENT_UNCONFIRMED")

    def test_pass_attested(self):
        c = claim(checker={"command": ["python3", "-c", "print('a(4451211)=0')"],
                           "expected_substrings": ["a(4451211)=0"],
                           "alignment_attested": True})
        self.assertEqual(run_checker(c)["axis"], "CHECKER_PASSED_EXACT_OUTPUT")

    def test_timeout_fails(self):
        c = claim(checker={"command": ["python3", "-c", "import time; time.sleep(5)"],
                           "timeout_seconds": 1})
        self.assertEqual(run_checker(c)["axis"], "CHECKER_FAILED")


class TestEndToEndMocked(unittest.TestCase):
    def test_no_hits_clean_priority_uncertain(self):
        report = run_gate(claim(), transport=transport_ok, pause=0,
                          run_checker_cmd=False)
        self.assertEqual(report["axes"]["prior_art"]["axis"],
                         "NO_PRIOR_CLAIM_FOUND_PRIORITY_UNCERTAIN")
        self.assertTrue(any("code search" in s for s in report["not_checked"]))

    def test_headline_overstated(self):
        c = claim(headline="Claude proves a conjecture",
                  source_repo="anthropics/crypto-notes",
                  headline_confirmed_overstated=True)
        report = run_gate(c, transport=transport_ok, pause=0,
                          run_checker_cmd=False)
        self.assertEqual(report["axes"]["headline"]["axis"],
                         "HEADLINE_OVERSTATED_VS_SOURCE")

    def test_provider_429_unresolved(self):
        def t(url, accept="application/json"):
            if "search/commits" in url:
                return 429, "rate limited"
            return transport_ok(url, accept)
        report = run_gate(claim(), transport=t, pause=0, run_checker_cmd=False)
        self.assertEqual(report["axes"]["prior_art"]["axis"],
                         "UNRESOLVED_INCOMPLETE_SEARCH")


if __name__ == "__main__":
    unittest.main()
