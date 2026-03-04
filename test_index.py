import unittest
from playwright.sync_api import sync_playwright
import os

class TestAboutMeSection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(headless=True)
        cls.page = cls.browser.new_page()

        # Block external resources to avoid timeouts
        def route_handler(route):
            if route.request.resource_type in ["image", "stylesheet", "font"]:
                route.abort()
            else:
                route.continue_()

        cls.page.route("**/*", route_handler)

        file_path = f"file://{os.path.abspath('index.html')}"
        cls.page.goto(file_path, wait_until="domcontentloaded")

    @classmethod
    def tearDownClass(cls):
        cls.page.close()
        cls.browser.close()
        cls.playwright.stop()

    def test_about_me_section_exists(self):
        # Verify the section header "קצת עליי" exists
        about_me_header = self.page.locator("h2", has_text="קצת עליי")
        self.assertTrue(about_me_header.is_visible(), "The 'About Me' header should be visible")

    def test_about_me_content_exists(self):
        # Verify the content paragraph exists and contains key text
        about_me_section = self.page.locator("section").filter(has=self.page.locator("h2", has_text="קצת עליי"))
        paragraph = about_me_section.locator("p")
        self.assertTrue(paragraph.is_visible(), "The 'About Me' paragraph should be visible")

        text_content = paragraph.text_content()
        self.assertIn("היי, איזה כיף שאתם כאן!", text_content, "The paragraph should contain the greeting")
        self.assertIn("אני נועם, בת 26", text_content, "The paragraph should contain the name and age")

if __name__ == "__main__":
    unittest.main()
