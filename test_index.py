import unittest
from playwright.sync_api import sync_playwright
import os

class TestIndexHtml(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def setUp(self):
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

        # Block external resources to avoid timeouts in restricted network
        self.page.route("**/*", lambda route: route.abort() if route.request.resource_type in ["image", "stylesheet", "font"] else route.continue_())

    def tearDown(self):
        self.context.close()

    def test_main_header_visibility(self):
        # Get absolute path to index.html
        html_file_path = f"file://{os.path.abspath('index.html')}"

        # Load the page
        self.page.goto(html_file_path, wait_until="domcontentloaded")

        # Locate the h1 element inside the header
        header_h1 = self.page.locator("header h1")

        # Verify visibility
        self.assertTrue(header_h1.is_visible(), "Main header (h1) should be visible")

        # Verify text content
        self.assertEqual(header_h1.text_content().strip(), "שיעורים פרטיים", "Main header text should be 'שיעורים פרטיים'")

if __name__ == '__main__':
    unittest.main()
