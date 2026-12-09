#!/usr/bin/env python3
"""Tests for the text side of scripts/make_audio.py (no TTS): python3 scripts/test/make_audio_test.py"""
import importlib.util, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("make_audio", ROOT / "scripts" / "make_audio.py")
ma = importlib.util.module_from_spec(spec); spec.loader.exec_module(ma)

POST = '''---
layout: post
title: "A Test Post"
date: 2026-12-09 12:00:00 +0100
slug: a-test-post
---
Intro paragraph about the thing and what it does for people.

![Alt text of the hero](/assets/img/x.jpg)
*Photo: Someone, CC BY 4.0, via Wikimedia Commons*

## First topic
The first topic explains turbines and generators in simple words. It is long enough.

- [Reuters: a headline](https://example.com/a)
- Plain list item with real words.

[Link only line](https://example.com/b) · [Another](https://example.com/c)

*Image: a caption without the usual words*

**Unverified or single-source:**

- Stays in the audio.

Original articles: [A](https://a.example), [B](https://b.example)

## Second topic
Second topic text about batteries and storage for the grid at night time.

## Sources
- [Source one](https://one.example)
- Source two: [x](https://two.example)
'''


class Extract(unittest.TestCase):
    def test_post_text_is_clean(self):
        t = ma.extract_text(POST)
        self.assertIn("A Test Post.", t)
        self.assertIn("Plain list item with real words.", t)
        self.assertIn("Stays in the audio.", t)
        self.assertIn("Unverified or single-source", t)
        for bad in ("Photo", "Wikimedia", "Reuters", "Link only", "Another", "caption without", "Original articles",
                    "Source one", "Source two", "Sources"):
            self.assertNotIn(bad, t)
        self.assertTrue(t.rstrip().endswith("This brings us to the end of the article."))

    def test_closing_off(self):
        self.assertNotIn("end of the article", ma.extract_text(POST, closing=False))

    def test_sections(self):
        names = [n for n, _ in ma.extract_text(POST, sections=True)]
        self.assertEqual(names, ["Intro", "First topic", "Second topic"])

    def test_label_then_list_is_skipped(self):
        t = ma.extract_text(POST.replace("## Sources", "**Sources**\n\n- Name: [t](https://q.example)\n- Other: [u](https://r.example)\n\n## End\nLast words here.\n\n## Sources"))
        self.assertNotIn("Name", t); self.assertNotIn("Other", t); self.assertIn("Last words here.", t)

    def test_is_link_only(self):
        self.assertTrue(ma.is_link_only("[a](https://x.y)"))
        self.assertTrue(ma.is_link_only("[a](https://x.y) · [b](https://x.z)"))
        self.assertTrue(ma.is_link_only("https://x.y"))
        self.assertFalse(ma.is_link_only("Reuters: [a](https://x.y)"))
        self.assertFalse(ma.is_link_only("plain words"))


class Scripts(unittest.TestCase):
    def test_script_chapters_from_headings(self):
        sec, guessed = ma.extract_script("Welcome. Short intro.\n\n## One\nText one.\n\n## Two\nText two.\n", "en", POST)
        self.assertFalse(guessed)
        self.assertEqual([n for n, _ in sec], ["Intro", "One", "Two"])
        self.assertNotIn("A Test Post", sec[0][1])           # the title is not added to a script
        self.assertTrue(sec[-1][1].strip().endswith("This brings us to the end of the article."))

    def test_script_without_intro(self):
        sec, _ = ma.extract_script("## One\nText one.\n\n## Two\nText two.\n", "en")
        self.assertEqual([n for n, _ in sec], ["One", "Two"])

    def test_closing_not_duplicated(self):
        sec, _ = ma.extract_script("Hello there.\n\nThis brings us to the end of the article.\n", "en")
        self.assertEqual(sec[-1][1].count("end of the article"), 1)

    def test_german(self):
        sec, _ = ma.extract_script("Hallo zusammen.\n\n## Teil Eins\nMehr als 5 km² Fläche & Wind.\n", "de")
        self.assertEqual(sec[0][0], "Einleitung")
        self.assertIn("Quadratkilometer", sec[1][1]); self.assertIn("und Wind", sec[1][1])
        self.assertTrue(sec[-1][1].strip().endswith("Damit sind wir am Ende des Artikels angekommen."))

    def test_script_strips_sources_and_links(self):
        sec, _ = ma.extract_script("Words.\n\n[x](https://y.z)\n\n## Sources\n- a\n", "en")
        txt = "".join(t for _, t in sec)
        self.assertNotIn("Sources", txt); self.assertNotIn("x.", txt.replace("Words.", ""))

    def test_guess_chapters_en(self):
        script = ("Let us start with the thing and what it does for people today.\n\n"
                  "Now to the first topic. Turbines and generators explained in simple words, long enough to hear.\n\n"
                  "More about turbines here.\n\n"
                  "Second topic: batteries and storage for the grid at night time, in short.\n\n"
                  "Closing thought about the grid.\n")
        sec, guessed = ma.extract_script(script, "en", POST)
        self.assertTrue(guessed)
        self.assertEqual([n for n, _ in sec], ["Intro", "First topic", "Second topic"])
        self.assertTrue(sec[1][1].startswith("Now to the first topic"))
        self.assertTrue(sec[2][1].startswith("Second topic: batteries"))

    def test_guess_chapters_de_proportional(self):
        script = "\n\n".join(f"Absatz Nummer {i} mit einigen deutschen Wörtern." for i in range(10))
        sec, guessed = ma.extract_script(script, "de", POST)
        self.assertTrue(guessed)
        self.assertEqual([n for n, _ in sec], ["Einleitung", "Teil 2", "Teil 3"])

    def test_find_script(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td); (td / "voice").mkdir(); f = td / "voice" / "a-test-post.voice-de.txt"; f.write_text("x")
            old = ma.SCRIPT_DIRS; ma.SCRIPT_DIRS = [td, td / "voice"]
            try:
                post = Path("_posts/2026-12-09-a-test-post.md")
                self.assertEqual(ma.find_script("a-test-post", post, "de"), f)
                self.assertIsNone(ma.find_script("a-test-post", post, "en"))
            finally:
                ma.SCRIPT_DIRS = old


class FrontMatter(unittest.TestCase):
    def test_de_keys_do_not_touch_en_keys(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "2026-12-09-a-test-post.md"; p.write_text(POST)
            chs = [{"t": 0, "title": "Intro"}, {"t": 70, "title": "Eins"}]
            ma.set_audio_front_matter(p, "a-test-post", "Andrew", "3:00", chs, "en")
            ma.set_audio_front_matter(p, "a-test-post", "Conrad", "3:10", [{"t": 0, "title": "Einleitung"}], "de")
            fm, _ = ma.split_front_matter(p.read_text())
            for k, v in (("audio", "/assets/audio/a-test-post.mp3"), ("audio_voice", "Andrew"), ("audio_duration", "3:00"),
                         ("audio_de", "/assets/audio/a-test-post-de.mp3"), ("audio_de_voice", "Conrad"), ("audio_de_duration", "3:10")):
                self.assertEqual(ma.fm_get(fm, k), v, k)
            self.assertIn("audio_chapters:\n  - {t: 0, title: \"Intro\"}\n  - {t: 70, title: \"Eins\"}", fm)
            self.assertIn("audio_de_chapters:\n  - {t: 0, title: \"Einleitung\"}", fm)
            # regenerate EN: German keys stay, EN keys are replaced (not duplicated)
            ma.set_audio_front_matter(p, "a-test-post", "Guy", "4:00", None, "en")
            fm, _ = ma.split_front_matter(p.read_text())
            self.assertEqual(fm.count("audio_voice:"), 1); self.assertEqual(ma.fm_get(fm, "audio_voice"), "Guy")
            self.assertEqual(ma.fm_get(fm, "audio_de_voice"), "Conrad"); self.assertIn("audio_de_chapters:", fm)
            self.assertNotIn("\naudio_chapters:", fm)


if __name__ == "__main__":
    unittest.main()
