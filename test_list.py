"""Tests for the list, without internet. Run with: python3 -m unittest"""
import json
import unittest

from build import ROOT, render
from check import plain


class ListTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "devices.json").read_text())

    def test_readme_matches_data(self):
        self.assertEqual((ROOT / "README.md").read_text(), render(self.data))

    def test_categories_are_grouped(self):
        order = [d["category"] for d in self.data["devices"]]
        self.assertEqual(order, sorted(order, key=order.index))

    def test_every_source_has_link_and_quote(self):
        for d in self.data["devices"] + self.data["no_ready_replacement"]:
            for source in filter(None, (d["vendor"], d.get("proof"))):
                self.assertTrue(source["url"].startswith("https://"), d["device"])
                self.assertGreater(len(source["quote"]), 20, d["device"])

    def test_plain_reads_html_and_markdown(self):
        self.assertEqual(plain("<p>You don’t&nbsp;<b>pay</b></p>"), "you don't pay")
        self.assertEqual(plain("**Supported:** [Ring 4](x.md)"), "supported: ring 4")


if __name__ == "__main__":
    unittest.main()
