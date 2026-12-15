import importlib.util
import os
import shutil
import tempfile
import threading
import unittest
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from scripts.ui_probe import origin, probe

ROOT = Path(__file__).resolve().parents[1]


class OriginTests(unittest.TestCase):
    def test_restrict_origin(self):
        self.assertEqual(origin("http://127.0.0.1:8000/a"), ("http", "127.0.0.1", 8000))
        for url in [
            "https://example.com",
            "file:///etc/passwd",
            "http://localhost.evil.test",
            "http://x@localhost",
            "http://169.254.169.254",
        ]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                origin(url)


@unittest.skipUnless(
    importlib.util.find_spec("playwright")
    and (
        os.environ.get("UI_PROBE_CHROMIUM")
        or os.environ.get("UI_PROBE_CHANNEL")
        or shutil.which("chromium")
        or shutil.which("google-chrome")
    ),
    "Optional browser or executable unavailable",
)
class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.channel = os.environ.get("UI_PROBE_CHANNEL")
        cls.browser = (
            None
            if cls.channel
            else os.environ.get("UI_PROBE_CHROMIUM")
            or shutil.which("chromium")
            or shutil.which("google-chrome")
        )

    @unittest.skipUnless(
        os.environ.get("UI_PROBE_TEST_LOOPBACK") == "1",
        "Opt-in live loopback smoke; host may restrict navigation",
    )
    def test_loopback_preview(self):
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0),
            partial(SimpleHTTPRequestHandler, directory=str(ROOT / "evals/ui-ux-design/fixtures")),
        )
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as d:
                result = probe(
                    f"http://127.0.0.1:{server.server_port}/catalog.html",
                    Path(d) / "evidence",
                    [360],
                    800,
                    False,
                    self.browser,
                    channel=self.channel,
                )
                self.assertEqual(result["captures"][0]["status"], "CAPTURED", result)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

    def run_probe(self, name, reduced=False):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "evidence"
            result = probe(
                None,
                out,
                [360, 1280],
                800,
                reduced,
                self.browser,
                html=ROOT / "evals/ui-ux-design/fixtures" / name,
                channel=self.channel,
            )
            self.assertTrue((out / "report.json").is_file())
            self.assertEqual(len(result["captures"]), 2)
            for cap in result["captures"]:
                self.assertEqual(cap["status"], "CAPTURED", cap)
                self.assertTrue((out / cap["screenshot"]).is_file())
            return result["captures"]

    def test_seeded_geometry(self):
        narrow, wide = self.run_probe("generic.html")
        self.assertGreater(narrow["dom"]["horizontal_overflow_px"], 0)
        self.assertTrue(any(i["id"] == "broken" for i in narrow["dom"]["missing_alt_attribute"]))
        self.assertTrue(
            any(i["id"] == "broken" for i in narrow["dom"]["broken_images"]) or narrow["http_errors"]
        )

    def test_valid_catalog(self):
        for cap in self.run_probe("catalog.html"):
            self.assertEqual(cap["dom"]["horizontal_overflow_px"], 0)
            self.assertFalse(cap["dom"]["missing_alt_attribute"])
            self.assertFalse(cap["page_errors"])

    def test_incident_table(self):
        for cap in self.run_probe("incident.html"):
            self.assertEqual(cap["dom"]["horizontal_overflow_px"], 0)
            self.assertFalse(cap["page_errors"])

    def test_static_fallback(self):
        for cap in self.run_probe("scene-fallback.html", True):
            self.assertTrue(cap["dom"]["reduced_motion"])
            self.assertFalse(cap["page_errors"])
            self.assertEqual(cap["dom"]["horizontal_overflow_px"], 0)

    def test_fixture_tasks(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as pw:
            b = pw.chromium.launch(executable_path=self.browser, channel=self.channel, headless=True)
            try:
                c = b.new_context(
                    viewport={"width": 360, "height": 800}, reduced_motion="reduce", service_workers="block"
                )
                c.route("**/*", lambda r: r.abort())
                c.route_web_socket("**/*", lambda ws: ws.close())
                page = c.new_page()

                def load(n):
                    page.set_content(
                        (ROOT / "evals/ui-ux-design/fixtures" / n).read_text(encoding="utf-8"),
                        wait_until="load",
                    )

                load("catalog.html")
                button = page.get_by_role("button", name="Compare Pocket")
                button.focus()
                page.keyboard.press("Enter")
                self.assertEqual(button.get_attribute("aria-pressed"), "true")
                self.assertIn("Pocket", page.locator("#selection").inner_text())
                page.keyboard.press("Enter")
                self.assertEqual(button.get_attribute("aria-pressed"), "false")
                load("incident.html")
                page.locator("#filter").select_option("critical")
                self.assertEqual(page.locator("tbody tr:visible").count(), 1)
                self.assertIn("Router A", page.locator("tbody tr:visible").inner_text())
                load("scene-fallback.html")
                page.locator("#inside").focus()
                page.keyboard.press("Enter")
                self.assertEqual(page.locator("#inside").get_attribute("aria-pressed"), "true")
                self.assertIn("removable module", page.locator("#view").inner_text())
                for width in [360, 1280]:
                    page.set_viewport_size({"width": width, "height": 800})
                    load("queue.html")
                    control = page.get_by_label("Severity")
                    reachable = control.evaluate(
                        """el => {
                            const r = el.getBoundingClientRect();
                            return document.elementFromPoint(r.x+r.width/2, r.y+r.height/2) === el;
                        }"""
                    )
                    self.assertEqual(reachable, width == 1280)
                    if reachable:
                        control.select_option("Critical")
                        self.assertEqual(page.locator("details:visible").count(), 1)
                    load("renewal.html")
                    self.assertEqual(page.get_by_text("Billed annually").is_visible(), width == 1280)
                load("recovery.html")
                for width in [320, 760, 1280]:
                    page.set_viewport_size({"width": width, "height": 800})
                    self.assertTrue(page.get_by_text("Billed annually").is_visible())
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                field = page.get_by_label("Display name")
                field.fill("Sample user")
                page.get_by_role("button", name="Save").focus()
                page.keyboard.press("Enter")
                self.assertEqual(field.input_value(), "Sample user")
                self.assertIn("not saved", page.get_by_role("alert").inner_text())
                self.assertTrue(
                    page.get_by_role("button", name="Try again").evaluate(
                        "el => document.activeElement === el"
                    )
                )
                page.keyboard.press("Enter")
                self.assertEqual(page.get_by_role("status").inner_text(), "Saved locally for this example")
            finally:
                b.close()
