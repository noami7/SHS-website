import unittest
from playwright.sync_api import sync_playwright
import pathlib

class TestIndexPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(headless=True)
        cls.page = cls.browser.new_page()

        # Block external resource requests to avoid timeouts
        cls.page.route("**/*", lambda route: route.abort() if route.request.url.startswith("http") else route.continue_())

        file_path = pathlib.Path('index.html').absolute().as_uri()
        cls.page.goto(file_path, wait_until="domcontentloaded")

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def test_page_title(self):
        title = self.page.title()
        self.assertEqual(title, "שיעורים פרטיים - נועם")

if __name__ == "__main__":
    unittest.main()
