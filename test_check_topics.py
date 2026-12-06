import copy, json, pathlib, unittest
from check_topics import check_all, check_idea, to_md, ROOT

DATA = json.loads((ROOT / "topics.json").read_text())


class T(unittest.TestCase):
    def test_real_list_has_no_errors_or_warnings(self):
        err, warn = check_all(DATA)
        self.assertEqual(err, [])
        self.assertEqual(warn, [])

    def test_ten_ideas_each_with_built_product(self):
        self.assertGreaterEqual(len(DATA["ideas"]), 10)

    def test_long_hook_is_error(self):
        i = copy.deepcopy(DATA["ideas"][0]); i["hook"] = "word " * 36
        self.assertTrue(any("hook" in e for e in check_idea(i)[0]))

    def test_unknown_product_is_error(self):
        i = copy.deepcopy(DATA["ideas"][0]); i["product"] = "mystery-planner"
        self.assertTrue(any("product" in e for e in check_idea(i)[0]))

    def test_one_source_is_error(self):
        i = copy.deepcopy(DATA["ideas"][0]); i["sources"] = i["sources"][:1]
        self.assertTrue(any("sources" in e for e in check_idea(i)[0]))

    def test_banned_phrase_is_error(self):
        i = copy.deepcopy(DATA["ideas"][0]); i["title"] = "You Won't Believe This Call"
        self.assertTrue(any("banned" in e for e in check_idea(i)[0]))

    def test_repeat_pattern_warns(self):
        d = copy.deepcopy(DATA); d["ideas"][1]["pattern"] = d["ideas"][0]["pattern"]
        self.assertTrue(any("pattern" in w for w in check_all(d)[1]))

    def test_markdown_lists_every_title(self):
        md = to_md(DATA)
        for i in DATA["ideas"]:
            self.assertIn(i["title"], md)


if __name__ == "__main__":
    unittest.main()
