import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from posture_companion.core import analyze, chart_svg, demo_records
from posture_companion.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def record(date, neck=True, shoulders=True, back=True, hips=True,
           done=6, goal=6, sitting=420, discomfort=3):
    return {"date": date,
            "checks": {"neck": neck, "shoulders": shoulders,
                       "back": back, "hips": hips},
            "breaks_done": done, "breaks_goal": goal,
            "sitting_minutes": sitting, "discomfort": discomfort}


class TestPosture(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_records())
        self.assertEqual(s["days"], 14)
        self.assertEqual(s["adherence_pct"], 87.2)
        self.assertEqual(s["check_adherence_pct"], 83.9)
        self.assertEqual(s["break_adherence_pct"], 90.5)
        self.assertEqual(s["streak_days"], 12)
        self.assertEqual(s["weakest_region"], "hips")
        self.assertEqual(s["regions"]["hips"]["status"], "watch")
        self.assertEqual(s["discomfort"]["trend"], "improving")
        self.assertEqual(s["suggestion"]["reminder_every_minutes"], 40)
        self.assertIn("focus_region_hips", s["recommendations"])
        self.assertIn("keep_streak", s["recommendations"])

    def test_streak_breaks_on_gap_and_weak_day(self):
        records = [record("2026-12-01"), record("2026-12-02"),
                   record("2026-12-04"),  # gap breaks the run
                   record("2026-12-05", neck=False, shoulders=False)]  # 2/4
        s = analyze(records)
        self.assertEqual(s["longest_streak_days"], 2)
        self.assertEqual(s["streak_days"], 0)

    def test_region_status_and_weakest(self):
        records = [record(f"2026-12-0{i}", hips=False) for i in range(1, 5)]
        s = analyze(records)
        self.assertEqual(s["regions"]["hips"]["pct"], 0.0)
        self.assertEqual(s["regions"]["hips"]["status"], "needs_attention")
        self.assertEqual(s["regions"]["neck"]["status"], "good")
        self.assertIn("focus_region_hips", s["recommendations"])

    def test_discomfort_worsening_and_professional(self):
        records = [record("2026-12-01", discomfort=2),
                   record("2026-12-02", discomfort=4),
                   record("2026-12-03", discomfort=7),
                   record("2026-12-04", discomfort=9)]
        s = analyze(records)
        self.assertEqual(s["discomfort"]["trend"], "worsening")
        self.assertIn("discomfort_rising", s["recommendations"])
        self.assertIn("seek_professional", s["recommendations"])

    def test_suggested_interval_tiers(self):
        hard = analyze([record("2026-12-01", sitting=600, discomfort=8)])
        self.assertEqual(hard["suggestion"]["reminder_every_minutes"], 25)
        self.assertEqual(hard["suggestion"]["break_minutes"], 5)
        easy = analyze([record("2026-12-01", sitting=300, discomfort=1)])
        self.assertEqual(easy["suggestion"]["reminder_every_minutes"], 50)
        self.assertEqual(easy["suggestion"]["reason"], "steady_routine")

    def test_break_adherence_capped_in_score(self):
        s = analyze([record("2026-12-01", done=12, goal=6, discomfort=0)])
        self.assertEqual(s["break_adherence_pct"], 200.0)
        self.assertEqual(s["adherence_pct"], 100.0)
        self.assertEqual(s["care_score"], 100.0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        with self.assertRaises(ValueError):
            analyze([record("2026-12-01", discomfort=11)])
        with self.assertRaises(ValueError):
            analyze([record("2026-12-01"), record("2026-12-01")])
        bad = record("2026-12-01")
        bad["checks"]["neck"] = "yes"
        with self.assertRaises(ValueError):
            analyze([bad])
        with self.assertRaises(ValueError):
            analyze([record("17/12/2026")])
        with self.assertRaises(ValueError):
            analyze([record("2026-12-01", goal=0)])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_records()), chart_svg(demo_records()))
        self.assertIn("ARA 1130", chart_svg(demo_records()))
        self.assertIn("12-17", chart_svg(demo_records()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1130-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        # same key set in the three dictionaries
        dicts = {}
        for lang in ("en", "pt", "es"):
            match = re.search(lang + r":\{(.*?)\}(?:,|\};)", PAGE, re.S)
            self.assertIsNotNone(match, lang)
            dicts[lang] = set(re.findall(r'(?<![A-Za-z_])([A-Za-z_]+):"', match.group(1)))
        self.assertEqual(dicts["en"], dicts["pt"])
        self.assertEqual(dicts["en"], dicts["es"])
        self.assertGreater(len(dicts["en"]), 40)
        # health limits present in all three languages
        for needle in ["not medical advice", "não é aconselhamento médico",
                       "no es consejo médico", "formigamento", "hormigueo"]:
            self.assertIn(needle, PAGE)

    def test_readmes(self):
        for name in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "assets/logo.svg", "11300"]:
                self.assertIn(link, txt, f"{name} missing {link}")

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/registros.json"),
                  encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(analyze(data["records"])["days"], 14)


if __name__ == "__main__":
    unittest.main()
