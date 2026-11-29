from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = ROOT / "index.html"


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.fragments = []
        self.external_blank_links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        href = attrs.get("href", "")
        if href.startswith("#") and len(href) > 1:
            self.fragments.append(href[1:])
        if attrs.get("target") == "_blank":
            self.external_blank_links.append((href, attrs.get("rel", "")))


class SiteContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HTML_FILE.read_text(encoding="utf-8")
        cls.parser = SiteParser()
        cls.parser.feed(cls.html)

    def test_required_workspace_sections_exist(self):
        required = {"top", "work", "library", "assurance", "api", "references", "projectGrid"}
        self.assertTrue(required.issubset(set(self.parser.ids)))

    def test_ids_are_unique(self):
        duplicates = sorted({item for item in self.parser.ids if self.parser.ids.count(item) > 1})
        self.assertEqual([], duplicates, f"Duplicate HTML IDs: {duplicates}")

    def test_internal_navigation_targets_exist(self):
        missing = sorted(set(self.parser.fragments) - set(self.parser.ids))
        self.assertEqual([], missing, f"Broken in-page links: {missing}")

    def test_external_new_tabs_have_safe_rel(self):
        unsafe = [
            href for href, rel in self.parser.external_blank_links
            if not ({"noopener", "noreferrer"} & set(rel.split()))
        ]
        self.assertEqual([], unsafe, f"External links missing noopener/noreferrer: {unsafe}")

    def test_digital_architecture_workspace_is_present(self):
        for marker in ("architecture-stage", "hero-image", "projectSearch", "api-layout", "project-row"):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.html)
        self.assertIn("Built with", self.html)
        self.assertNotIn("glass-stage", self.html)
        self.assertNotIn("float-card", self.html)

    def test_featured_projects_and_repositories_are_present(self):
        for marker in ("Adaptive Hashing Encryption", "Zero Trust Policy as Code",
                       "Quantum Launchpad", "DLLScope", "BetterYouTube",
                       "github.com/hak3du/AHE_SDK",
                       "github.com/hak3du/zero-trust-policy-as-code",
                       "github.com/hak3du/workspace"):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.html)

    def test_api_lab_is_explicitly_prototype_only(self):
        self.assertIn("trycloudflare.com", self.html)
        self.assertIn("temporary development tunnel", self.html.lower())
        self.assertIn("synthetic data", self.html.lower())
        self.assertIn('id="checkApiBtn"', self.html)
        self.assertIn('id="apiBaseUrl"', self.html)
        self.assertIn('fetch(base+"/health"', self.html)
        self.assertIn('post("/encrypt"', self.html)
        self.assertIn('post("/decrypt"', self.html)

    def test_research_sources_are_present(self):
        for marker in ("FIPS 203", "FIPS 204", "FIPS 205", "SP 800-227", "SP 800-38D", "RFC 5869"):
            with self.subTest(reference=marker):
                self.assertIn(marker, self.html)

    def test_unsupported_security_marketing_claims_are_absent(self):
        for claim in ("military-grade", "100,000 ops/sec", "virtually unbreakable"):
            with self.subTest(claim=claim):
                self.assertNotIn(claim.lower(), self.html.lower())


if __name__ == "__main__":
    unittest.main()
