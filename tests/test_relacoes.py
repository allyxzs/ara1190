import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from relacoes_saudaveis.core import DEMO, analyze, chart_svg
from relacoes_saudaveis.web import PAGE

class Core(unittest.TestCase):
    def test_demo(self):
        s = analyze(DEMO)
        self.assertEqual((s["total"], s["done"]), (9, 4))
        self.assertEqual(s["total_minutes"], 300)
        self.assertEqual(len(s["overdue"]), 1)
        self.assertEqual(s["overdue"][0]["kind"], "repair")
        self.assertEqual(s["suggestion"], "repair")
        self.assertEqual(s["next_up"]["relationship"], "Neighbor")
    def test_validation(self):
        with self.assertRaises(ValueError):
            analyze({"routines": []})
        bad = json.loads(json.dumps(DEMO)); bad["routines"][0]["kind"] = "party"
        with self.assertRaises(ValueError):
            analyze(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("ARA 1190", chart_svg())

class Trilingual(unittest.TestCase):
    def keys(self, lang):
        start = PAGE.index(f'"{lang}":')
        rest = PAGE[start:]
        end = rest.find('\n "')
        block = rest[:end] if end >= 0 else rest
        return {m for m in re.findall(r'^\s*"([a-z_]+)":', block, re.M) if m != lang}
    def test_page(self):
        self.assertIn("localStorage", PAGE)
        self.assertIn("ara1190-lang", PAGE)
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGE)
        self.assertEqual(self.keys("en"), self.keys("pt"))
        self.assertEqual(self.keys("en"), self.keys("es"))
        self.assertIn("limits", self.keys("en"))
    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(f, encoding="utf-8") as fh:
                text = fh.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)

if __name__ == "__main__":
    unittest.main()
