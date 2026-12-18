import json, os, sys, threading, unittest, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from pasta_notebook.core import plan, DEMO
from pasta_notebook.grafico import grafico_svg
from pasta_notebook.web import PAGE
from pasta_notebook.server import make_server


class CoreTest(unittest.TestCase):
    def test_demo(self):
        r = plan(DEMO)
        self.assertEqual(r["eggs"], 4)
        self.assertEqual(r["water_ml"], 70.0)   # 220 target - 150 egg water
        self.assertEqual(r["salt_g"], 4.0)
        self.assertEqual(r["portions"], 7)      # 674 g / 90
        self.assertEqual(r["drying_status"], "nest drying ok")
        self.assertEqual(r["warnings"], [])

    def test_shapes(self):
        self.assertEqual(plan({**DEMO, "shape": "ravioli"})["thickness_mm"], 0.6)
        self.assertEqual(plan({**DEMO, "shape": "spaghetti"})["cook_dried_min"], 9)

    def test_warnings(self):
        self.assertIn("stiff", plan({**DEMO, "hydration_pct": 45})["warnings"])
        self.assertIn("sticky", plan({**DEMO, "hydration_pct": 70})["warnings"])
        self.assertIn("long_drying", plan({**DEMO, "drying_hours": 48})["warnings"])
        self.assertIn("ravioli_drying",
                      plan({**DEMO, "shape": "ravioli", "drying_hours": 6})["warnings"])

    def test_validation(self):
        for bad in ({**DEMO, "flour_g": 0}, {**DEMO, "shape": "penne"},
                    {**DEMO, "hydration_pct": 20}, {**DEMO, "drying_hours": 99}):
            with self.assertRaises(ValueError):
                plan(bad)


class PageTest(unittest.TestCase):
    def test_i18n_parity_and_selector(self):
        raw = PAGE.split("var I18N=", 1)[1].split(";\nvar FIELDS", 1)[0]
        i18n = json.loads(raw)
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = set(i18n["en"])
        self.assertEqual(keys, set(i18n["pt"]))
        self.assertEqual(keys, set(i18n["es"]))
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class ServerTest(unittest.TestCase):
    def test_health_demo_and_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1910", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r), plan(DEMO))
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/dough",
                data=json.dumps(DEMO).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r), plan(DEMO))
        finally:
            httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
