#!/usr/bin/env python3
"""62 tests over the 9 LinkedMind tools and the pack itself.

Standard library only. Run: python3 tests/test_tools.py
"""
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, load_tool, run_tool, temp_file

GOOD_POST = """I charged for the formatting, not the work. Four hours a week of it.

The clause was one line in a client contract: invoices paid on
receipt of a formatted summary. The summary took longer than the
bookkeeping some weeks.

I replaced it with a template and a fixed fee. Late payments
fell over the next quarter, and the template is now the first
thing I check in any new contract.

What line on your invoice would embarrass you if a client read
it closely?"""

class TestHookscore(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.m = load_tool("hookscore")
    def test_cost_classified(self):
        self.assertEqual(self.m.classify("I paid for the formatting."), "cost")
    def test_confession_classified(self):
        self.assertEqual(self.m.classify("I stopped posting daily."), "confession")
    def test_question_classified(self):
        self.assertEqual(self.m.classify("What would you cut first?"), "question")
    def test_greeting_scores_low(self):
        good = self.m.score_hook("I charged for the formatting, not the work.")
        bad = self.m.score_hook("Excited to share some thoughts on invoicing today everyone")
        self.assertGreater(good["score"], bad["score"])
    def test_weakest_named(self):
        r = self.m.score_hook("Some thoughts on leadership")
        self.assertIn(r["weakest"], r["parts"])
    def test_cli_single(self):
        r = run_tool("hookscore", ["--hook", "I stopped posting daily. Here is why."])
        self.assertEqual(r.returncode, 0)
        self.assertIn("weakest=", r.stdout)
    def test_cli_json(self):
        r = run_tool("hookscore", ["--json"], stdin="I paid for the formatting.\nHello everyone\n")
        data = json.loads(r.stdout)
        self.assertEqual(len(data), 2)
        self.assertGreaterEqual(data[0]["score"], data[1]["score"])

class TestCaptionLinter(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.m = load_tool("caption_linter")
    def test_good_post_ready(self):
        self.assertEqual(self.m.lint(GOOD_POST, "post")["verdict"], "READY")
    def test_placeholder_fails(self):
        r = self.m.lint("We grew revenue by {{your number}} last year.", "post")
        self.assertEqual(r["verdict"], "FAIL")
    def test_message_pitch_fails(self):
        r = self.m.lint("Hi, book a call with me this week.", "message")
        self.assertEqual(r["verdict"], "FAIL")
    def test_message_over_limit_fails(self):
        r = self.m.lint("x" * 301, "message")
        self.assertEqual(r["verdict"], "FAIL")
    def test_hashtag_wall_warns(self):
        r = self.m.lint("A lesson. #a #b #c #d #e #f #g", "post")
        self.assertTrue(any("hashtags" in i["message"] for i in r["issues"]))
    def test_bait_warns(self):
        r = self.m.lint("Daily posting is dead. Agree?", "post")
        self.assertTrue(any("bait" in i["message"] for i in r["issues"]))
    def test_comment_nod_warns(self):
        r = self.m.lint("Great post! Thanks for sharing.", "comment")
        self.assertTrue(any("nod" in i["message"] for i in r["issues"]))
    def test_wall_of_text_warns(self):
        r = self.m.lint(" ".join(["word"] * 120), "post")
        self.assertTrue(any("wall of text" in i["message"] for i in r["issues"]))
    def test_cli_exit_code_on_fail(self):
        path = temp_file("Book a call now please.")
        r = run_tool("caption_linter", [path, "--type", "message"])
        self.assertEqual(r.returncode, 1)

class TestDetectorHumanizer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.det = load_tool("detector")
        cls.hum = load_tool("humanizer")
        cls.lex = cls.det.load_lexicon()
    def test_fog_detected(self):
        r = self.det.detect("Excited to share our holistic synergy leverage.", self.lex)
        self.assertGreater(r["score"], 20)
        self.assertTrue(r["stock_phrases"] or r["slop_words"])
    def test_clean_text(self):
        r = self.det.detect(GOOD_POST, self.lex)
        self.assertEqual(r["verdict"], "clean")
    def test_humanizer_drops_opener(self):
        r = self.hum.humanize("Excited to share that we changed one clause.", self.lex)
        self.assertTrue(r["text"].startswith("We changed"))
        self.assertTrue(r["changes"])
    def test_humanizer_replaces_fog(self):
        r = self.hum.humanize("We utilize templates to facilitate close.", self.lex)
        self.assertIn("use", r["text"])
        self.assertNotIn("utilize", r["text"].lower())
    def test_detector_cli_compare(self):
        a = temp_file(GOOD_POST)
        b = temp_file("Excited to share holistic synergy leverage.")
        r = run_tool("detector", [a, b, "--json"])
        data = json.loads(r.stdout)
        self.assertIn("first", data)
        self.assertIn("second", data)

class TestBeats(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.m = load_tool("beats")
    def test_carousel_split(self):
        text = "\n---\n".join(["Cover promise here"] + ["One idea on this slide, stated plainly."] * 6 + ["Summary worth saving"])
        r = self.m.analyze(text, "carousel")
        self.assertEqual(r["beats"], 8)
        self.assertEqual(r["verdict"], "READY")
    def test_long_slide_flagged(self):
        text = "\n---\n".join(["Cover"] + [" ".join(["word"] * 80)] * 6)
        r = self.m.analyze(text, "carousel")
        self.assertEqual(r["verdict"], "FIX")
    def test_article_headings(self):
        text = "# Title\n\nIntro.\n\n## First conclusion\n\nBody.\n\n## Second conclusion\n\nBody."
        r = self.m.analyze(text, "article")
        self.assertGreaterEqual(r["beats"], 3)
    def test_cli(self):
        path = temp_file("Cover\n---\nSlide one idea.\n---\nSlide two idea.\n---\nSlide three.\n---\nSlide four.\n---\nSummary.")
        r = run_tool("beats", [path])
        self.assertEqual(r.returncode, 0)
        self.assertIn("beats", r.stdout)

class TestContentScorer(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.m = load_tool("content_scorer")
    def test_good_post_solid_or_better(self):
        r = self.m.score(GOOD_POST, "post", keywords=["invoice"])
        self.assertIn(r["verdict"], ("SOLID", "STRONG"))
        self.assertEqual(r["fail_overrides"], [])
    def test_seven_dimensions(self):
        r = self.m.score(GOOD_POST, "post")
        self.assertEqual(len(r["dimensions"]), 7)
    def test_weakest_has_fix(self):
        r = self.m.score("Some thoughts on leadership and growth.", "post")
        self.assertTrue(r["weakest"]["fix"])
        self.assertIn(r["weakest"]["dimension"], r["dimensions"])
    def test_placeholder_fails(self):
        r = self.m.score("Revenue grew {{your number}} last year.", "post")
        self.assertEqual(r["verdict"], "FAIL")
    def test_bait_fails(self):
        r = self.m.score("Daily posting is dead. Agree? Like and share.", "post")
        self.assertEqual(r["verdict"], "FAIL")
    def test_prohibited_claim_fails(self):
        r = self.m.score("We are the best in class for invoicing.", "post",
                         prohibited=["best in class"])
        self.assertEqual(r["verdict"], "FAIL")
    def test_message_pitch_fails(self):
        r = self.m.score("Hi, book a call this week to discuss.", "message")
        self.assertEqual(r["verdict"], "FAIL")
    def test_promised_result_fails(self):
        r = self.m.score("Guaranteed leads in 30 days with this post.", "post")
        self.assertEqual(r["verdict"], "FAIL")
    def test_cli_exit_nonzero_on_fail(self):
        path = temp_file("Growth of {{your number}} guaranteed.")
        r = run_tool("content_scorer", [path, "--type", "post"])
        self.assertEqual(r.returncode, 1)
        self.assertIn("FAIL", r.stdout)
    def test_cli_json(self):
        path = temp_file(GOOD_POST)
        r = run_tool("content_scorer", [path, "--type", "post", "--json"])
        data = json.loads(r.stdout)
        self.assertIn("weakest", data)

class TestSwipeAnalyticsTrend(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.swipe = load_tool("swipe")
        cls.analytics = load_tool("analytics")
        cls.trend = load_tool("trend_analyzer")
    def test_swipe_weights_comments(self):
        rows = [
            {"author": "A", "format": "post", "topic": "x", "impressions": "10000",
             "reactions": "500", "comments": "5", "reposts": "1"},
            {"author": "B", "format": "carousel", "topic": "y", "impressions": "2000",
             "reactions": "40", "comments": "30", "reposts": "6"}]
        ranked = self.swipe.rank(rows)
        self.assertEqual(ranked[0]["author"], "B")
    def test_analytics_format_worth(self):
        rows = []
        for i in range(6):
            rows.append({"date": "2026-12-0%d" % (i + 1), "format": "carousel",
                         "impressions": "2000", "reactions": "40", "comments": "30",
                         "reposts": "6", "profile_views": "50", "hook_score": "80"})
            rows.append({"date": "2026-12-0%d" % (i + 1), "format": "post",
                         "impressions": "5000", "reactions": "200", "comments": "10",
                         "reposts": "2", "profile_views": "20", "hook_score": "50"})
        r = self.analytics.analyze(rows)
        self.assertEqual(r["formats"][0]["format"], "carousel")
        self.assertIn("recommendation", r)
    def test_analytics_small_sample_note(self):
        rows = [{"date": "2026-12-01", "format": "post", "impressions": "1000",
                 "reactions": "10", "comments": "2", "reposts": "0",
                 "profile_views": "5"}]
        r = self.analytics.analyze(rows)
        self.assertIn("small sample", r["sample_note"])
    def test_analytics_empty(self):
        r = self.analytics.analyze([])
        self.assertEqual(r["posts"], 0)
    def test_trend_pillar_fit_wins(self):
        rows = [
            {"topic": "loud generic topic", "freshness": "5", "momentum": "5",
             "crowding": "5", "pillar": "other"},
            {"topic": "invoice clause changes", "freshness": "4", "momentum": "4",
             "crowding": "2", "pillar": "invoicing"}]
        ranked = self.trend.rank(rows, ["invoicing"])
        self.assertEqual(ranked[0]["topic"], "invoice clause changes")
    def test_trend_cli(self):
        path = temp_file("topic\tfreshness\tmomentum\tcrowding\tpillar\n"
                         "invoice terms\t4\t4\t2\tinvoicing\n", suffix=".tsv")
        r = run_tool("trend_analyzer", [path, "--pillars", "invoicing"])
        self.assertEqual(r.returncode, 0)
        self.assertIn("worth joining", r.stdout)
    def test_swipe_cli(self):
        path = temp_file("author\tformat\ttopic\timpressions\treactions\tcomments\treposts\n"
                         "B\tcarousel\ty\t2000\t40\t30\t6\n", suffix=".tsv")
        r = run_tool("swipe", [path])
        self.assertEqual(r.returncode, 0)
        self.assertIn("B", r.stdout)
    def test_analytics_cli(self):
        path = temp_file("date\tformat\timpressions\treactions\tcomments\treposts\tprofile_views\n"
                         "2026-12-01\tpost\t1000\t10\t2\t0\t5\n", suffix=".tsv")
        r = run_tool("analytics", [path, "--json"])
        data = json.loads(r.stdout)
        self.assertEqual(data["posts"], 1)

class TestPack(unittest.TestCase):
    def skill_dirs(self):
        base = os.path.join(REPO, "skills")
        return sorted(d for d in os.listdir(base)
                      if os.path.isfile(os.path.join(base, d, "SKILL.md")))
    def test_24_skills(self):
        self.assertEqual(len(self.skill_dirs()), 24)
    def test_orchestrator_exists(self):
        self.assertIn("li-core", self.skill_dirs())
    def test_frontmatter_parses(self):
        for d in self.skill_dirs():
            text = open(os.path.join(REPO, "skills", d, "SKILL.md"),
                        encoding="utf-8").read()
            m = re.match(r"^---\nname: (.+)\ndescription: (.+)\n---", text)
            self.assertIsNotNone(m, d)
            self.assertEqual(m.group(1).strip(), d)
            self.assertGreater(len(m.group(2)), 60, d)
    def test_skill_tool_paths_exist(self):
        for d in self.skill_dirs():
            text = open(os.path.join(REPO, "skills", d, "SKILL.md"),
                        encoding="utf-8").read()
            for path in set(re.findall(r"tools/[a-z_]+\.py", text)):
                self.assertTrue(os.path.isfile(os.path.join(REPO, path)),
                                "%s names missing %s" % (d, path))
    def test_brand_memory_11_files(self):
        base = os.path.join(REPO, "shared", "brand-memory")
        count = sum(len(files) for _, _, files in os.walk(base))
        self.assertEqual(count, 11)
    def test_intelligence_layers(self):
        for layer in ("scoring", "hooks", "retention", "seo",
                      "trends", "performance"):
            folder = os.path.join(REPO, "intelligence", layer)
            specs = [f for f in os.listdir(folder) if f.endswith(".json")]
            self.assertTrue(specs, layer)
            for f in specs:
                json.load(open(os.path.join(folder, f), encoding="utf-8"))
    def test_dimension_weights_sum(self):
        spec = json.load(open(os.path.join(
            REPO, "intelligence", "scoring", "dimensions.json"),
            encoding="utf-8"))
        self.assertAlmostEqual(
            sum(d["weight"] for d in spec["scores"].values()), 1.0)
        for d in spec["scores"].values():
            self.assertAlmostEqual(
                sum(c["weight"] for c in d["components"].values()), 1.0)
    def test_profile_rubric_sums_100(self):
        rubric = json.load(open(os.path.join(
            REPO, "shared", "knowledge", "profile_rubric.json"),
            encoding="utf-8"))
        self.assertEqual(sum(i["weight"] for i in rubric["items"]), 100)
    def test_plugin_files(self):
        plugin = json.load(open(os.path.join(
            REPO, ".claude-plugin", "plugin.json"), encoding="utf-8"))
        market = json.load(open(os.path.join(
            REPO, ".claude-plugin", "marketplace.json"), encoding="utf-8"))
        self.assertEqual(plugin["name"], "linkedmind")
        self.assertEqual(market["plugins"][0]["name"], "linkedmind")
        self.assertEqual(market["name"], "serayu-mind")
    def test_readme_contract(self):
        readme = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
        for needle in ("assets/linkedmind.png", "ko-fi.com/serayudigital",
                       "/plugin marketplace add serayudigital/linkedmind",
                       "/plugin install linkedmind@serayu-mind",
                       "What makes it different", "What this will not do",
                       "Developed by Serayu Digital",
                       "Smarter Agents. Better Social Media."):
            self.assertIn(needle, readme)
    def test_no_em_dash_in_public_text(self):
        for root, _, files in os.walk(REPO):
            if "assets" in root:
                continue
            for f in files:
                if f.endswith((".md", ".json", ".py")):
                    text = open(os.path.join(root, f),
                                encoding="utf-8").read()
                    self.assertNotIn("\u2014", text, f)
                    self.assertNotIn("\u2013", text, f)
    def test_no_other_platform_leftovers(self):
        banned = ("instamind", "tubemind", "facemind", "threadmind",
                  "xmind", "ig-core", "yt-core", "fb-core", "th-core",
                  "x-core", "TikTok", "Instagram", "YouTube")
        for root, _, files in os.walk(REPO):
            if "assets" in root or "tests" in root:
                continue
            for f in files:
                if f.endswith((".md", ".json", ".py")):
                    text = open(os.path.join(root, f),
                                encoding="utf-8").read()
                    for word in banned:
                        self.assertNotIn(word, text, "%s in %s" % (word, f))
    def test_nine_tools(self):
        tools = [f for f in os.listdir(os.path.join(REPO, "tools"))
                 if f.endswith(".py")]
        self.assertEqual(len(tools), 9)
    def test_license_mit(self):
        text = open(os.path.join(REPO, "LICENSE"), encoding="utf-8").read()
        self.assertIn("MIT License", text)
        self.assertIn("Serayu Digital", text)


class TestExtraSurfaces(unittest.TestCase):
    def test_scorer_all_types(self):
        m = load_tool("content_scorer")
        for kind in m.TYPES:
            r = m.score(GOOD_POST, kind)
            self.assertEqual(len(r["dimensions"]), 7, kind)
    def test_hookscore_checklist_type(self):
        m = load_tool("hookscore")
        self.assertEqual(m.classify("The 6-point check I run before signing."), "checklist")
    def test_beats_cli_json(self):
        path = temp_file("Cover\n---\nOne idea.\n---\nTwo.\n---\nThree.\n---\nFour.\n---\nSummary.")
        r = run_tool("beats", [path, "--json"])
        self.assertEqual(json.loads(r.stdout)["beats"], 6)
    def test_analytics_hook_finding(self):
        m = load_tool("analytics")
        rows = []
        for i in range(4):
            rows.append({"date": "d", "format": "post", "impressions": "1000",
                         "reactions": "10", "comments": "20", "reposts": "1",
                         "profile_views": "10", "hook_score": "85"})
            rows.append({"date": "d", "format": "post", "impressions": "1000",
                         "reactions": "10", "comments": "4", "reposts": "1",
                         "profile_views": "10", "hook_score": "40"})
        self.assertIn("higher hook scores", m.analyze(rows)["hook_finding"])
    def test_linter_profile_type(self):
        m = load_tool("caption_linter")
        r = m.lint("Accountant for small firms. I fix invoice terms.", "profile")
        self.assertEqual(r["verdict"], "READY")

if __name__ == "__main__":
    unittest.main(verbosity=2)
