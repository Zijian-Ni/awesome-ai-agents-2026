"""Tests for the Agent Almanac site generator.

    python -m unittest discover -s site -p "test_*.py"
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from build import LANGS, Site  # noqa: E402
from parse import ROOT, build_catalogue, github_anchor, inline, parse_entry, slugify  # noqa: E402


class ParserTests(unittest.TestCase):
    def test_changelog_translations_align(self):
        """A translated changelog keeps the English release dates in the same order (it may lag behind)."""
        from parse import parse_changelog
        en = [r.date for r in parse_changelog()]
        for fn in ("CHANGELOG.zh-CN.md", "CHANGELOG.ja.md"):
            path = ROOT / fn
            if not path.exists():
                continue
            tr = [r.date for r in parse_changelog(path)]
            it = iter(en)   # an ordered subset: a lagging translation falls back to English per release
            self.assertTrue(all(d in it for d in tr), f"{fn}: release dates out of order or not in CHANGELOG.md")

    def test_languages_align(self):
        cat = build_catalogue()
        self.assertEqual(cat.problems, [])
        en = [(e.id, e.url) for e in cat.entries["en"]]
        for lang in LANGS:
            self.assertEqual([(e.id, e.url) for e in cat.entries[lang]], en, lang)
        self.assertGreaterEqual(len(cat.chapters), 25)

    def test_ids_are_unique_and_insertion_stable(self):
        cat = build_catalogue()
        ids = [e.id for e in cat.entries["en"]]
        self.assertEqual(len(ids), len(set(ids)))
        # ids come from the English label, never from position
        for e in cat.entries["en"][:50]:
            self.assertTrue(e.id.startswith(slugify(e.label)[:20]) or e.id.startswith("notable-"), e.id)

    def test_entry_parsing(self):
        e = parse_entry("[Foo](https://github.com/a/b) - 🆕 ⚡ **May 5, 2026**. Does *things* `x`.")
        self.assertEqual((e.label, e.repo, e.tags, e.date_label), ("Foo", "a/b", ["new", "updated"], "May 5, 2026"))
        self.assertEqual(e.rest, "Does *things* `x`.")

    def test_inline_escapes_and_links(self):
        h = inline('<script>x</script> [a](https://x.y/?a=1&b=2) **b** ![s](https://img.shields.io/x)')
        self.assertNotIn("<script>", h)
        self.assertIn('href="https://x.y/?a=1&amp;b=2"', h)
        self.assertIn("<strong>b</strong>", h)
        self.assertNotIn("shields", h)

    def test_unsafe_urls_are_neutralised(self):
        e = parse_entry("[Bad](javascript:alert(1)) - x")
        self.assertEqual(e.url, "#")
        h = inline('[x](javascript:alert(1)) [y](data:text/html,1) see https://a.b/"onmouseover=1')
        self.assertNotIn("javascript:", h)
        self.assertNotIn("data:", h)
        self.assertIn('href="https://a.b/&quot;onmouseover=1"', h)  # quote cannot end the attribute

    def test_repeated_labels_are_chapter_scoped(self):
        cat = build_catalogue()
        counts = {}
        for e in cat.entries["en"]:
            if e.num:  # catalogue listings only; Notable entries carry their own prefix
                counts[slugify(e.label)] = counts.get(slugify(e.label), 0) + 1
        for e in cat.entries["en"]:
            if e.num and counts[slugify(e.label)] > 1:
                self.assertIn("--", e.id, e.id)

    def test_release_anchors_do_not_depend_on_position(self):
        from parse import parse_changelog
        for r in parse_changelog():
            self.assertTrue(r.anchor.startswith(f"r-{r.date}-"), r.anchor)
            self.assertFalse(re.fullmatch(r"r-\d{4}-\d\d-\d\d-\d+", r.anchor), r.anchor)

    def test_github_anchor(self):
        self.assertEqual(github_anchor("🏗️ Agent Frameworks"), "️-agent-frameworks")
        self.assertEqual(github_anchor("🧠 Foundation Models 2026"), "-foundation-models-2026")


class BuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / "site"
        cls.site = Site(cls.out, "/awesome-ai-agents/", "https://example.test", {})
        cls.site.run()  # run() also verifies every entry is rendered exactly once

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_core_files(self):
        for rel in ["index.html", "404.html", "sitemap.xml", "robots.txt", "llms.txt", "edition.json",
                    "feed.xml", "manifest.webmanifest", "api/v1/index.json", "assets/app.css", "assets/app.js"]:
            self.assertTrue((self.out / rel).exists(), rel)
        for lang in LANGS:
            for route in ["", "decide/", "compare/", "timeline/", "changelog/", "about/"]:
                self.assertTrue((self.out / lang / route / "index.html").exists(), f"{lang}/{route}")
            self.assertEqual(len(list((self.out / lang / "c").iterdir())), len(build_catalogue().chapters))

    def test_links_stay_under_base(self):
        html = (self.out / "zh" / "index.html").read_text(encoding="utf-8")
        for m in re.finditer(r'(?:href|src)="(/[^"]*)"', html):
            self.assertTrue(m.group(1).startswith("/awesome-ai-agents/"), m.group(1))
        for rel in ["index.html", "404.html", "feed.xml", "llms.txt", "manifest.webmanifest", "api/v1/index.json",
                    "sitemap.xml", "robots.txt"]:
            txt = (self.out / rel).read_text(encoding="utf-8")
            self.assertNotIn("/awesome-ai-agents-2026/", txt, rel)
            self.assertNotIn("github.com/Zijian-Ni/awesome-ai-agents-2026/", txt, rel)
            self.assertNotIn("Awesome AI Agents 2026", txt, rel)
            self.assertNotIn("Agent Almanac 2026", txt, rel)

    def test_refuses_foreign_output_directory(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "keep.txt").write_text("user data")
            with self.assertRaises(SystemExit):
                Site(Path(d), "/", "https://example.test", {}).run()
            self.assertTrue((Path(d) / "keep.txt").exists())

    def test_search_data(self):
        for lang in LANGS:
            d = json.loads((self.out / "data" / f"search.{lang}.json").read_text(encoding="utf-8"))
            self.assertEqual(len(d["entries"]), len(self.site.cat.entries["en"]))
            self.assertEqual(len(d["scenarios"]), len(self.site.scen["en"]))


if __name__ == "__main__":
    unittest.main()
