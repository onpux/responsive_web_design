from html.parser import HTMLParser
from pathlib import Path
import unittest


class SecurityMarkupParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.unsafe_blank_links = []
        self.csp = None
        self.external_scripts = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "a" and attributes.get("target") == "_blank":
            rel = set(attributes.get("rel", "").lower().split())
            if not {"noopener", "noreferrer"}.issubset(rel):
                self.unsafe_blank_links.append(attributes.get("href", ""))
        if tag == "script" and attributes.get("src", "").startswith("https://"):
            self.external_scripts.append(attributes["src"])
        if (
            tag == "meta"
            and attributes.get("http-equiv", "").lower() == "content-security-policy"
        ):
            self.csp = attributes.get("content", "")


class StaticSecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = SecurityMarkupParser()
        cls.parser.feed((Path(__file__).parents[1] / "index.html").read_text())

    def test_blank_links_are_protected(self):
        self.assertEqual(self.parser.unsafe_blank_links, [])

    def test_no_external_scripts_are_loaded(self):
        self.assertEqual(self.parser.external_scripts, [])

    def test_csp_allows_only_required_embeds_and_blocks_objects(self):
        self.assertIsNotNone(self.parser.csp)
        self.assertIn("object-src 'none'", self.parser.csp)
        self.assertIn("script-src 'self'", self.parser.csp)
        self.assertIn("https://www.youtube.com", self.parser.csp)
        self.assertIn("https://docs.google.com", self.parser.csp)
        self.assertNotIn("'unsafe-inline'", self.parser.csp)


if __name__ == "__main__":
    unittest.main()
