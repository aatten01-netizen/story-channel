import copy, json, pathlib, unittest
from check_script import check

ROOT = pathlib.Path(__file__).parent

GOOD = {
    "meta": {"title": "He Answered One Call From His Bank. It Cost Him $41,000",
             "thumb_text": "$41,000 phone call",
             "description": "Get the Scam-Proof Household Binder: STORE-LINK\nA true story.",
             "tags": ["scam story", "bank scam", "true story", "phone scam", "printable"],
             "product": {"name": "Scam-Proof Household Binder", "url": "STORE-LINK"}},
    "sources": ["FTC - https://consumer.ftc.gov/x", "News - https://example.com/y"],
    "scenes": [{"type": "title", "text": "One phone call", "say": "He answered one call. " * 3},
               {"type": "number", "value": 41000, "label": "lost", "say": "word " * 30},
               {"type": "text", "text": "Hang up and call back",
                "say": "I made a Scam-Proof Household Binder, linked below."}]
}


class T(unittest.TestCase):
    def test_good_script_has_no_errors(self):
        err, warn = check(GOOD)
        self.assertEqual(err, [])
        self.assertTrue(any("narration words" in w for w in warn))  # too short for a long video

    def test_missing_product_is_error(self):
        s = copy.deepcopy(GOOD); del s["meta"]["product"]
        self.assertTrue(any("meta.product" in e for e in check(s)[0]))

    def test_product_link_must_be_line_one(self):
        s = copy.deepcopy(GOOD); s["meta"]["description"] = "Story first.\nSTORE-LINK"
        self.assertTrue(any("line 1" in e for e in check(s)[0]))

    def test_long_hook_and_scene(self):
        s = copy.deepcopy(GOOD); s["scenes"][0]["say"] = "word " * 40
        s["scenes"][1]["say"] = "word " * 50
        err = check(s)[0]
        self.assertTrue(any("hook" in e for e in err))
        self.assertTrue(any("scene 2: 50 words" in e for e in err))

    def test_banned_phrase_and_one_source(self):
        s = copy.deepcopy(GOOD); s["meta"]["title"] = "You Won't Believe This"
        s["sources"] = s["sources"][:1]
        err = check(s)[0]
        self.assertTrue(any("banned" in e for e in err))
        self.assertTrue(any("linked sources" in e for e in err))

    def test_thumb_and_screen_text_limits(self):
        s = copy.deepcopy(GOOD); s["meta"]["thumb_text"] = "one two three four five six seven"
        s["scenes"][2]["text"] = "w " * 15
        err = check(s)[0]
        self.assertTrue(any("thumb_text" in e for e in err))
        self.assertTrue(any("on-screen text" in e for e in err))

    def test_sample_script_passes(self):
        spec = json.loads((ROOT / "scripts" / "molasses-flood.json").read_text())
        self.assertEqual(check(spec)[0], [])


if __name__ == "__main__":
    unittest.main()
