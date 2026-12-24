# Tests of the list. They don't use the internet.
# Run them with python3 -m unittest

import json
import unittest

from build import FOLDER, make_readme
from check import only_words


class ListTest(unittest.TestCase):

    def setUp(self):
        self.data = json.loads((FOLDER / "devices.json").read_text())

    # Fails if someone changed devices.json and forgot to run build.py
    def test_readme_is_up_to_date(self):
        readme = (FOLDER / "README.md").read_text()
        self.assertEqual(readme, make_readme(self.data))

    # If a category is split in two places, the README repeats its title
    def test_each_category_appears_once(self):
        readme = make_readme(self.data)
        for device in self.data["devices"]:
            title = f"\n## {device['category']}\n"
            self.assertEqual(readme.count(title), 1, title)

    # An empty sentence would always be found, so the check would be useless
    def test_every_source_has_a_sentence(self):
        for device in self.data["devices"]:
            self.assertGreater(len(device["vendor"]["quote"]), 20, device["device"])
            self.assertGreater(len(device["project_source"]["quote"]), 20, device["device"])
        for device in self.data["no_ready_replacement"]:
            self.assertGreater(len(device["vendor"]["quote"]), 20, device["device"])

    def test_only_words_removes_html(self):
        self.assertEqual(only_words("<p>You don’t&nbsp;<b>pay</b></p>"), "you don't pay")

    def test_only_words_removes_markdown(self):
        self.assertEqual(only_words("**Works** with [Ring 4](page.md)"), "works with ring 4")


if __name__ == "__main__":
    unittest.main()
